# Drafts for owner review — nothing sent

All copy below requires the owner's approval and venue-rule check before use. Keep links current after the code PR merges. Do not describe the offline stub as an AI answer, the held-out result as an official leaderboard score, or the FTS/File difference as statistically significant.

## LinkedIn: developer demo

> I built `strands-lancedb-memory`, a Python memory store for Strands Agents backed by local LanceDB. A new two-command demo saves a fact, exits Python, reopens the same database in a second process, and verifies that Strands injects the fact into the next Agent prompt.
>
> FTS works without an embedding model. Vector and weighted hybrid search are opt-in with a caller-supplied embedder. The application still owns authentication and the database files.
>
> I published the code, tests, and benchmark protocol so developers can try it on their own workload: https://github.com/Shreyas652/strands-lancedb-memory
>
> If you use Strands memory, what failure mode should I test next: recovery after interruption, concurrent ingestion, or fact updates?

## LinkedIn: benchmark lesson

> A benchmark result is more useful when it says what it *doesn't* prove.
>
> On 400 held-out LongMemEval-S questions in my Strands + LanceDB memory harness, FTS answered 201 correctly versus 186 for Strands' FileMemoryStore and 27 without memory. The paired FTS/File difference was 3.75 points, with exact McNemar p = 0.063 — not significant at 5%.
>
> The test stored whole conversations and used one pinned reader/judge setup. It does not establish general superiority or validate production fact extraction. I published per-question results and integrity checks so the protocol can be examined: https://github.com/Shreyas652/strands-lancedb-memory/blob/main/docs/EXPERIMENTS.md
>
> The next useful evidence is a consented user workload and a stronger independent judge, not a larger headline number.

## Strands GitHub Show and tell (draft)

**Title:** Persistent local LanceDB memory for Python Strands Agents, with a two-process demo

> I built a `MemoryStore` adapter for Python Strands Agents backed by embedded LanceDB. The example runs `seed` and `recall` in separate Python processes, then inspects the second Agent's model prompt to verify memory injection. FTS needs no embedding model; vector/hybrid modes take an explicit embedder.
>
> I also published a LongMemEval-S protocol and raw reports. In one held-out 400-question setup, FTS was 201/400 and FileMemoryStore 186/400; the paired difference was not significant at 5% (p = 0.063). The benchmark stores whole sessions, so it does not measure production fact extraction.
>
> Repo and runnable commands: https://github.com/Shreyas652/strands-lancedb-memory
>
> I'd value feedback on the `MemoryStore` contract, especially raw-ingestion replay identity and the local file-lock behavior. Is there a Strands memory scenario you'd like to see in the test matrix?

## LanceDB Show and tell (draft)

**Title:** A local Strands Agent memory adapter on LanceDB, with a candid ingestion benchmark

> This project uses one embedded LanceDB table for tenant-filtered Strands memory and offers FTS, vector, or weighted RRF retrieval. The repository includes a two-process Agent demo and an offline benchmark that records public `add` rate, exact-token hit@1, p50/p95 search timings, persistence, and tenant isolation at 100 and 500 rows.
>
> The public `add` path slowed as the table grew in my single-host run; the 100k synthetic experiment bulk-seeded and should not be used as an ingestion-throughput claim. Raw reports and the runner are in `MARKETING_AND_GROWTH/benchmarks/`.
>
> Which LanceDB write/index pattern would you suggest testing next for incremental agent memories? https://github.com/Shreyas652/strands-lancedb-memory

## Strands catalog maintainer note (draft; do not send)

> Hello — I maintain `strands-lancedb-memory`, an Apache-2.0 Python `MemoryStore` adapter for Strands Agents. It is published on PyPI, has a pinned install path, a two-process Agent demo, an offline test matrix, and explicit local-only limits. I prepared a catalog descriptor at `catalog/strands-lancedb-memory.yaml`. Would this fit the community memory-store catalog? If so, I can submit an external PR that follows your template and incorporates any required changes. I have not opened that PR yet.

## Reddit discussion outline (write for the specific subreddit)

Lead with the technical question, not a package link: “How do you test cross-session agent memory without confusing persistence, retrieval, and answer quality?” Explain the two-process check, the public `add` slowdown, and the paired p-value. Add the repo link only if the subreddit permits self-promotion and readers ask for the code. Do not cross-post the same text to multiple communities.

## Hacker News outline (author-written submission only)

HN's [Show HN rules](https://news.ycombinator.com/showhn.html) call for a non-trivial project people can try. The author should write the final post personally. Suggested factual points to cover: the two commands, why local Strands memory is useful, the benchmark caveat, one limitation that surprised you, and a request for technical criticism. Avoid asking anyone to upvote or comment.
