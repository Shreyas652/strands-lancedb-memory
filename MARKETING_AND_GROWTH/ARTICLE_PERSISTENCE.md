# Draft article: Proving an agent remembers after the process exits

*Draft for technical review. Not published.*

An agent can appear to “remember” while its original chat history is still in the prompt. A useful memory test must cross a process boundary: save a fact, exit, create a new Agent, and check whether the new prompt contains the saved fact. That is the small test I wanted for a Strands `MemoryStore` backed by local LanceDB.

The package's default retrieval mode is full-text search. It needs no embedding model or cloud service. The application creates a `LanceDBMemoryStore` with a local directory and a tenant ID, then attaches it to `MemoryManager`. Strands handles recall and prompt injection; the store handles persistence and query filtering.

From the repository root, after `uv sync --locked`, run:

```sh
uv run python examples/persistent_sessions.py seed --db ./demo-memory --tenant demo-user --fact "The user prefers green tea."
uv run python examples/persistent_sessions.py recall --db ./demo-memory --tenant demo-user --query "What does the user prefer to drink?"
```

The first process exits before the second starts. The second reopens the same LanceDB directory in read-only mode and creates a new Strands Agent. An offline model stub captures its input. The script fails if direct search finds no result or if the `<memory>` block is absent from the model prompt. In the verified Windows run, it displayed the stored green-tea fact inside that block. That proves the retrieval/injection path; it does **not** prove that a language model would answer well.

This distinction matters for production evaluation. Persistence, search relevance, and answer accuracy are different properties. We also run an offline synthetic suite that checks exact-token hit@1, local tenant isolation through the store API, cross-process reopen, and search latency. The original 100k scale experiment used bulk seeding, so the new suite measures the public `add` path separately at smaller sizes. The raw JSON and runner hash make those statements inspectable.

For answer quality, the project uses LongMemEval-S with a sealed 400-question test split. Under its pinned reader and official-style GPT-4o judge, LanceDB FTS answered 201/400, Strands' FileMemoryStore 186/400, and no memory 27/400. The FTS/File difference was not significant at the 5% level (exact paired McNemar p = 0.063). The system stored entire sessions, not extracted facts, so this result does not validate Strands' production fact extractor. The raw reports and protocol are in [`docs/EXPERIMENTS.md`](../docs/EXPERIMENTS.md).

The boundary to keep in mind: `tenant_id` is not authentication. The host application must authenticate users, map them to stable tenant IDs, and protect the local database files. The package rejects remote URIs in this release, and its local lock is not evidence for multi-host writes. If your workload needs a managed service or adversarial multi-tenancy, evaluate a different deployment architecture.

The next measurement I want is a consented, labeled real-user workload that separates fact extraction errors from search errors. Until then, the most honest claim is narrower: the published code demonstrates a working local persistence and Strands injection path, with reproducible offline checks and explicit limits.
