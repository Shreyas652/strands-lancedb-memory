# Two-minute demo: memory across Agent sessions

**Preparation:** From the repository root, run `uv sync --locked` once. Use a disposable `demo-memory` folder. The demonstration calls no model provider and proves only the storage/retrieval/injection path.

| Time | Action and narration | What to show |
| --- | --- | --- |
| 0:00–0:20 | “A Strands Agent can start a new conversation and still retrieve a saved user fact from local LanceDB.” Show the README diagram and the `examples/persistent_sessions.py` command help. | One local folder, no database server or model key. |
| 0:20–0:50 | Run `uv run python examples/persistent_sessions.py seed --db ./demo-memory --tenant demo-user --fact "The user prefers green tea."` | A saved entry ID. The Python process exits. |
| 0:50–1:20 | In a fresh command, run `uv run python examples/persistent_sessions.py recall --db ./demo-memory --tenant demo-user --query "What does the user prefer to drink?"` | The reopened memory and `<memory>` block in the Agent model prompt. |
| 1:20–1:40 | Explain that changing the tenant ID does not return this fact through the store API; show `MARKETING_AND_GROWTH/benchmarks/validation_results.json` for measured isolation checks. | Clearly say the caller must authenticate and bind the tenant ID; direct disk access is outside this filter. |
| 1:40–2:00 | Show the held-out benchmark row: 201/400 FTS, 186/400 FileMemoryStore, exact McNemar p = 0.063. | “This is one transparent benchmark, not a general superiority claim or a live-model demo.” Invite a developer to try the package and report their workload. |

**Recording notes:** Keep terminal text large; show both process invocations and the README limitation line. Never show API keys, customer data, or private paths. If the second command has no relevant match, change the *query* to include `green tea`; do not edit output or call a failed run a success. The offline stub returns a fixed sentence, so do not present it as an AI-generated answer.
