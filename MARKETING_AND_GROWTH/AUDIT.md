# Repository audit (29 November 2026)

Scope: the `strands-lancedb-memory` 0.1.0 source tree at `4ca3127755485943fdc7bcbc2df6cea22d838371`, its committed evaluation artifacts, and the local changes in this work. This is an engineering review, not a security certification or a production deployment approval.

## What is verified

| Area | Evidence | Assessment |
| --- | --- | --- |
| Architecture | `src/strands_lancedb_memory/store.py`, `docs/LIFECYCLE.md` | A single local LanceDB table implements Strands' `MemoryStore`, with explicit FTS/vector/hybrid modes and tenant predicates on read paths. Optional raw or fact ingestion is caller-selected. |
| Tests | `uv run pytest tests --cov=strands_lancedb_memory --cov-fail-under=90 -q` on Windows/Python 3.13.14: **62 passed, 94.04% coverage** before these changes. | Good offline contract, cross-process, concurrency, replay, tenant, and Agent integration coverage. The new example and benchmark need their own verification below. |
| Release controls | `.github/workflows/ci.yml`, `.github/workflows/release.yml` | CI checks lint, typing, artifact integrity, and a 3-OS/3-Python matrix. Release uses OIDC publishing and environment gates. No new package version is part of this work. |
| Benchmark provenance | `scripts/check_artifact_integrity.py`, `scripts/check_reported_numbers.py`, `docs/EXPERIMENTS.md` | LongMemEval-S has a sealed 400-question split, per-question reports, hash checks, and explicit statistical caveats. The 201/400 versus 186/400 difference has exact McNemar p = 0.063. |
| Offline security checks | `tests/test_store.py`, `scripts/check_no_secrets.py` | Tenant filters, adversarial tenant IDs, replay conflicts, and credential-pattern scans are tested. These are useful controls, not an authentication system. |

## Findings and actions

| Priority | Finding | Action/status |
| --- | --- | --- |
| P1 deployment boundary | `tenant_id` is supplied by application code. The store cannot authenticate callers, and local LanceDB files are not encrypted by this package. Untrusted users must never choose tenant IDs or receive filesystem access to the database. | Added the boundary to the README. Before serving real users, enforce identity-to-tenant mapping, filesystem permissions, encryption/backup policy, and a deletion/retention design in the host application. No public multi-tenant service claim. |
| P1 evidence boundary | The headline LongMemEval run indexes whole sessions. It does not validate Strands' production `ModelExtractor`, and the 3.75-point held-out lead over FileMemoryStore is not significant at 5%. | Keep both caveats adjacent to the headline and in outreach. Do not compare this result with a leaderboard submission or market it as general superiority. |
| P2 search/ingest capacity | The store reopens the table and checks the FTS index on operations; writable operations take a 60-second local file lock. Existing 100k scale tests bulk-seed, not public `add`. | Added an offline public-API benchmark for exact-token retrieval, search latency, persistence, tenant isolation, and write rate at modest row counts. Treat its single-host timings as diagnostic, not an SLA. |
| P2 deployment scope | Local cross-process locking has a bounded probe (20/20 rows after the lock), but network filesystems, S3, multi-host writers, and crash recovery under load remain unvalidated. | Keep remote URIs rejected. Add workload-specific stress and recovery tests before expanding deployment claims. |
| P2 usability | The previous Agent example used a temporary database, so it could not show memory across restarts. The install section still said “After publication.” | Added a persistent two-process Agent demo, corrected installation language, and added an architecture diagram. |
| P3 discoverability | The GitHub repo had no topics and a generic description when inspected. | Updated the description and seven accurate topics under `Shreyas652`; verified the returned metadata. See `GITHUB_OPTIMIZATION.md`. |

## Production readiness judgment

**Ready for a local, trusted application pilot** when its operator controls the database directory, maps authenticated users to tenant IDs, owns backups and retention, and monitors Strands manager errors. **Not demonstrated as a hosted, adversarial multi-tenant memory service.** The benchmark measures a specific reader, judge, retrieval representation, and dataset; it does not establish live-user quality.

## Next engineering experiments

1. Measure public `add` throughput and p95 search latency under concurrent writes and reads on the intended deployment machine. The new benchmark is sequential and synthetic.
2. Test disk-full, interrupted writes, and restore-from-backup using production-like data and process lifecycles.
3. Evaluate real Strands fact extraction with consented, labeled traces and a judge from a different model family; keep the held-out LongMemEval set frozen.
4. Test a server-mediated identity-to-tenant boundary and deletion semantics before taking customer data.

No release, remote-posting, or maintainer contact is authorized by this audit.
