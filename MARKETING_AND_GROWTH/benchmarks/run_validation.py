"""Offline, public-API validation of local memory behavior and search latency.

This uses synthetic text, no embedding model, no paid API, and a fresh temporary
database at each size. The JSON report retains raw timings and environment data.
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import platform
import random
import statistics
import subprocess
import sys
import tempfile
import time
from datetime import UTC, datetime
from importlib.metadata import version
from pathlib import Path
from typing import Any

from strands_lancedb_memory import LanceDBMemoryStore


def _percentile(values: list[float], percentile: float) -> float:
    ordered = sorted(values)
    return ordered[
        max(0, min(len(ordered) - 1, int(percentile * len(ordered) + 0.999999) - 1))
    ]


def _marker(index: int) -> str:
    return f"projectcode{index:06d}"


async def _probe(db: Path, tenant: str, marker: str) -> list[str]:
    store = LanceDBMemoryStore(uri=db, tenant_id=tenant, writable=False)
    return [row.content for row in await store.search(marker)]


def _subprocess_probe(db: Path, tenant: str, marker: str) -> list[str]:
    completed = subprocess.run(
        [
            sys.executable,
            str(Path(__file__).resolve()),
            "--probe",
            str(db),
            tenant,
            marker,
        ],
        capture_output=True,
        text=True,
        timeout=45,
        check=True,
    )
    return json.loads(completed.stdout)


async def _measure(size: int, queries: int, seed: int) -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="strands-lmem-validation-") as tmp:
        db = Path(tmp) / "memory"
        alice = LanceDBMemoryStore(uri=db, tenant_id="benchmark-alice")
        bob = LanceDBMemoryStore(uri=db, tenant_id="benchmark-bob")
        started = time.perf_counter()
        for index in range(size):
            await alice.add(f"The deployment note for {_marker(index)} is approved.")
        write_seconds = time.perf_counter() - started

        # Both tenants use the same search term; the returned content must stay scoped.
        await alice.add("isolationmarker belongs to Alice only")
        await bob.add("isolationmarker belongs to Bob only")
        alice_isolation = [row.content for row in await alice.search("isolationmarker")]
        bob_isolation = [row.content for row in await bob.search("isolationmarker")]
        tenant_isolation = alice_isolation == [
            "isolationmarker belongs to Alice only"
        ] and bob_isolation == ["isolationmarker belongs to Bob only"]
        if not tenant_isolation:
            raise AssertionError("tenant-scoped search returned unexpected content")

        indices = random.Random(seed).sample(range(size), min(size, queries))
        await alice.search(_marker(indices[0]))  # Warm the search path once.
        timings_ms: list[float] = []
        hits = 0
        for index in indices:
            started_ns = time.perf_counter_ns()
            rows = await alice.search(_marker(index), {"max_search_results": 1})
            timings_ms.append((time.perf_counter_ns() - started_ns) / 1_000_000)
            hits += int(bool(rows) and _marker(index) in rows[0].content)

        marker = _marker(indices[0])
        reopened = _subprocess_probe(db, "benchmark-alice", marker)
        isolated_reopen = _subprocess_probe(db, "benchmark-bob", marker)
        persistence = len(reopened) == 1 and marker in reopened[0]
        if not persistence or isolated_reopen:
            raise AssertionError("cross-process persistence or tenant isolation failed")
        if hits != len(indices):
            raise AssertionError(
                f"retrieval missed {len(indices) - hits} synthetic exact-token queries"
            )
        return {
            "row_count_per_tenant_alice": size + 1,
            "row_count_per_tenant_bob": 1,
            "write_seconds_public_add": write_seconds,
            "public_add_rows_per_second": size / write_seconds,
            "query_count": len(indices),
            "query_indices": indices,
            "exact_token_hit_at_1": hits / len(indices),
            "search_ms_raw": timings_ms,
            "search_ms_p50": statistics.median(timings_ms),
            "search_ms_p95_nearest_rank": _percentile(timings_ms, 0.95),
            "cross_process_persistence": persistence,
            "tenant_isolation": tenant_isolation,
            "cross_tenant_reopen_empty": not isolated_reopen,
        }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", type=int, nargs="+", default=[100, 500])
    parser.add_argument("--queries", type=int, default=20)
    parser.add_argument("--seed", type=int, default=20261129)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--probe", nargs=3, metavar=("DB", "TENANT", "MARKER"))
    args = parser.parse_args()
    if args.probe:
        db, tenant, marker = args.probe
        print(json.dumps(asyncio.run(_probe(Path(db), tenant, marker))))
        return
    if not args.sizes or any(size < 1 for size in args.sizes) or args.queries < 1:
        parser.error("sizes and queries must be positive")

    script = Path(__file__).resolve()
    git = subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True
    ).stdout.strip()
    report = {
        "schema_version": 1,
        "generated_at_utc": datetime.now(UTC).isoformat(),
        "method": "synthetic exact-token FTS; public add/search API; isolated temporary local database at each size",
        "scope": "offline correctness and single-host latency; not natural-language quality or production throughput",
        "git_head": git,
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "seed": args.seed,
        "platform": platform.platform(),
        "python": platform.python_version(),
        "versions": {
            name: version(name)
            for name in (
                "strands-lancedb-memory",
                "strands-agents",
                "lancedb",
                "pyarrow",
            )
        },
        "runs": {},
    }
    for size in args.sizes:
        report["runs"][str(size)] = asyncio.run(_measure(size, args.queries, args.seed))
    payload = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    print(payload)


if __name__ == "__main__":
    main()
