# Market and cross-framework assessment

Research checked 29 November 2026. Comparisons describe documented product shapes; no head-to-head performance claim is made without the same workload and protocol.

## Who should try this package

1. Python Strands developers who want a **local, embedded** store instead of another running service.
2. Teams prototyping memory on one trusted host that need explicit tenant-scoped queries, FTS without an embedding model, and later vector or weighted hybrid retrieval.
3. Developers comparing retrieval representations and who value reproducible, per-question evaluation more than a single leaderboard number.

It is not a fit for an untrusted public multi-tenant API, network filesystem writers, a turnkey managed memory service, or automatic fact extraction quality guarantees. See [`AUDIT.md`](AUDIT.md).

## Alternatives and honest positioning

| Option | Documented approach | Where this project fits |
| --- | --- | --- |
| [Strands TestMemoryStore](https://strandsagents.com/docs/user-guide/sdk/memory/test-memory-store/) | JSON-file prototype store; persists by default. | Our embedded table offers FTS, optional vector/hybrid search, and an explicit tenant filter, at the cost of more dependencies and operational work. |
| [Strands FileMemoryStore](https://strandsagents.com/docs/user-guide/sdk/memory/file-memory-store/) | Markdown-file memory with storage-backend flexibility and keyword-style retrieval. | A direct baseline in our LongMemEval harness. Our 201/400 versus 186/400 held-out answer result is **not statistically significant** at 5%; the FileMemoryStore was faster in that AWS search run. |
| [Strands Bedrock Knowledge Base store](https://strandsagents.com/docs/user-guide/sdk/memory/overview/) | Managed semantic retrieval option. | Local/offline control and no managed service are our advantages; Bedrock is a stronger fit when managed deployment is required. |
| [Mem0](https://docs.mem0.ai/platform/quickstart) | Memory API with add/search operations and user-scoped filters; platform integrations extend this. | We are a narrow Strands `MemoryStore` adapter, not a full memory platform. |
| [Letta](https://docs.letta.com/v1-sdk/memory/memory-blocks) | Stateful agents with persistent in-context blocks and separate [archival memory](https://docs.letta.com/v1-sdk/memory/archival-memory). | Our design is retrieved external memory within Strands; it does not provide Letta-style agent state management. |
| [Graphiti/Zep](https://help.getzep.com/v4/graphiti/getting-started/overview) | Temporal knowledge graphs, entity/relationship extraction, and hybrid graph retrieval. | Our keyed fact history and `search_as_of` are much narrower and do not infer entities, contradictions, or graph relationships. |

## Differentiators we can support

- Direct integration with the Python Strands `MemoryStore`/`MemoryManager` contract, using [Strands' documented custom-store seam](https://strandsagents.com/docs/user-guide/sdk/memory/managing-memory/).
- Embedded local LanceDB folder, no required embedding model for FTS, and explicit failure when a configured backend or embedder fails.
- Caller-supplied tenant filter on reads and writes, replay IDs for raw turns, optional keyed fact history, and a local cross-process writer lock. These are implementation properties, **not** an authorization or distributed-concurrency guarantee.
- A 400-question sealed LongMemEval-S evaluation with raw per-question reports, a paired significance calculation, and integrity checks. It measures whole-session retrieval and one reader/judge setup.

## Integration opportunities

1. **Strands community memory-store catalog:** use the existing `catalog/strands-lancedb-memory.yaml` and offer a runnable two-session example plus limitations. Ask catalog maintainers whether the package meets their listing criteria before an external PR. No outreach has been sent in this work.
2. **LanceDB recipes or Show and tell:** contribute a technical recipe using the local store and benchmark protocol, emphasizing the public `add` cost and 100k-index recall tradeoff. The [LanceDB Discussions Show and tell category](https://github.com/lancedb/lancedb/discussions) already hosts project examples.
3. **Cross-framework protocol:** compare this Strands adapter with `Shreyas652/langgraph-lancedb-memory` on a shared synthetic fixture and a shared scoring contract. Keep separate reader models, embeddings, and data representations labeled; current result tables are **not directly comparable**.

## LangGraph repository relationship

The [LangGraph project](https://github.com/Shreyas652/langgraph-lancedb-memory) demonstrates a graph-based agent, persistent cross-thread memory, an optional authenticated API, and its own 500-question LongMemEval evaluation. It can strengthen the ecosystem as a **second adapter and research companion**, especially for readers choosing between Strands and LangGraph. Its reported 351/500 GPT-4o-judged result used Claude Haiku 4.5 as reader, while this Strands project used `gpt-4o-mini-2024-07-18` and a different retrieval representation. Do not frame 351/500 versus 255/500 as a framework comparison. Cross-link the repos only with that caveat, and avoid merging their production APIs or claiming shared persistence without a tested migration path.

## Proposed comparison experiment

Use one public synthetic corpus and the same tenant IDs, fact updates, query strings, fixed local embedder, machine, and scoring script. Record per-adapter exact-token hit@1, semantic hit@k, p50/p95 latency, public write rate, restart persistence, and cross-tenant leakage. Run each adapter in a fresh directory and compare the same API-level work. Keep model answer quality as a separate experiment with identical reader/judge configuration. This is proposed work, not a completed comparison.
