# Technical validation and claim ledger

## Published benchmark evidence (unchanged)

- **Held-out answer accuracy:** LanceDB FTS 201/400, FileMemoryStore 186/400, no memory 27/400 under this repository's pinned reader and official-style GPT-4o judge. Exact paired McNemar p = 0.063, so the FTS/File difference is not significant at 5%. Source: [`results/frozen_answers.json`](../results/frozen_answers.json), [`results/paired_significance.json`](../results/paired_significance.json), and [`docs/EXPERIMENTS.md`](../docs/EXPERIMENTS.md).
- **Held-out retrieval:** evidence hit@3 of 95.25% for FTS, 88.00% for FileMemoryStore, and 84.00% for TestMemoryStore. The AWS p50 search measurements were 491.4 ms, 59.2 ms, and 20.8 ms respectively. These are search-path timings for that run, not API end-to-end latency or a general speed ranking. Source: [`results/frozen_retrieval.json`](../results/frozen_retrieval.json).
- **Existing synthetic scale:** 1k/10k/100k rows were bulk-seeded, then exact and IVF_FLAT searches used the public store API. At 100k, the indexed p50 was 62.9 ms versus exact 66.9 ms, with 78.0% recall@10; the index is not the default. This does **not** measure public `add` throughput. Source: [`results/scale_100k.json`](../results/scale_100k.json).

## New offline validation

Run from the repository root after `uv sync --locked`:

```sh
uv run python MARKETING_AND_GROWTH/benchmarks/run_validation.py --sizes 100 500 --queries 20 --output MARKETING_AND_GROWTH/benchmarks/validation_results.json
```

The runner creates a fresh temporary local database per size and calls the package's public `add` and `search` methods. A seeded exact token identifies each synthetic record. It measures exact-token hit@1, raw per-query latency, p50 and nearest-rank p95, and sequential public `add` rate. It also verifies that two tenants see only their own same-token records and that a separate Python process can reopen one tenant's data while the other tenant remains unable to retrieve it through the store API. A failed correctness check terminates the run. The JSON records raw timings, environment, dependency versions, seed, source commit, and runner hash.

This is **not** natural-language retrieval accuracy, embedding quality, encryption validation, authorization testing, an SLA, or a multi-host throughput result. A local tenant filter does not stop a caller with direct filesystem access. The measured result and limitations belong next to any claim made from it.

### Measured Windows run, 29 November 2026

Source: [`benchmarks/validation_results.json`](benchmarks/validation_results.json). Windows 11, Python 3.13.14, Strands 1.65.0, LanceDB 0.41.0, one process writing sequentially, 20 warmed-path searches per size. The exact-token hit rate is a synthetic correctness check; it is not semantic recall.

| Tenant rows before isolation probe | Exact-token hit@1 | Search p50 | Search p95 | Sequential public `add` rate | New-process reopen / tenant filter |
| ---: | ---: | ---: | ---: | ---: | --- |
| 100 | 20/20 | 77.4 ms | 188.8 ms | 4.82 rows/s | Passed / passed |
| 500 | 20/20 | 327.9 ms | 456.0 ms | 2.74 rows/s | Passed / passed |

The 500-row search was slower than the 100-row search in this run; the small sample and shared host cannot establish a scaling curve or production capacity. The previously published 100k-row experiment used direct bulk seeding and a different retrieval setup, so its timings are not comparable to this public-`add` run. No concurrent ingestion, tail-latency SLA, or real-user query distribution was measured.

## Reproduction and integrity

```sh
uv run python scripts/check_reported_numbers.py
uv run python scripts/check_artifact_integrity.py
uv run pytest tests --cov=strands_lancedb_memory --cov-fail-under=90
uv run ruff check src tests evals experiments scripts examples MARKETING_AND_GROWTH
uv run ruff format --check src tests evals experiments scripts examples MARKETING_AND_GROWTH
uv run mypy --strict src/strands_lancedb_memory
uv run python scripts/check_no_secrets.py
```

Do not rerun the 400 held-out questions to tune the configuration, overwrite the frozen reports, or blend this synthetic result with LongMemEval numbers.
