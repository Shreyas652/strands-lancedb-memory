# Changelog

## 0.1.1 — 2026-12-02

- Allow `strands-agents` 1.68 and 1.69 and `lancedb` 0.42. Installing the package next to the current Strands and LanceDB releases no longer downgrades them.
- The CI compatibility job now tests the newest profile with Strands 1.69.0, LanceDB 0.42.1, PyArrow 26.0.1 and filelock 4.3.2. The minimum profile is unchanged.
- No code changes. The LongMemEval benchmark stays pinned to the exact versions in `uv.lock` and was not rerun.

## 0.1.0 — 2026-11-25

- Implement a tenant-scoped Strands `MemoryStore` on local LanceDB storage.
- Add idempotent writes, typed metadata filters, configurable FTS/vector/hybrid retrieval, and explicit fact history.
- Add an offline Strands Agent integration suite and reproducible benchmark harnesses.
- On the 400-question held-out LongMemEval-S set, FTS answered 201 correctly versus 186 for FileMemoryStore; the exact McNemar p-value is 0.063, so the difference is not statistically significant at the 5% level. This is not an official leaderboard score.
- Document local-storage, embedding, fact-extraction, concurrency, and benchmark limitations.
