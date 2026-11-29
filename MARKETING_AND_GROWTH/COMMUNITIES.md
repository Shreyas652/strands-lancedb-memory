# Communities and participation plan

Checked 29 November 2026. These are places to learn and ask for feedback, not a blast list. Read each venue's current rules and existing discussions before posting. Nothing has been posted or sent.

| Venue | Verified entry point | Useful contribution before any announcement |
| --- | --- | --- |
| Strands Agents GitHub | [Harness SDK Discussions](https://github.com/strands-agents/harness-sdk/discussions), especially Show and tell; [memory-store guide](https://strandsagents.com/docs/user-guide/sdk/memory/managing-memory/) | Answer a memory integration question, then share the two-process demo and ask whether the community catalog entry is useful. Use Issues for reproducible bugs, not promotion. |
| Strands Discord | [Official community announcement and invite](https://strandsagents.com/blog/strands-agents-discord-community/) | Ask for pilot feedback on local memory use cases, after reading channel rules. Keep one concise message and follow up on questions. |
| LanceDB GitHub | [Discussions](https://github.com/lancedb/lancedb/discussions), including Show and tell | Share a technical recipe: FTS, tenant filter, and a candid public-`add` performance result. Ask for feedback on indexing/ingest patterns. |
| LanceDB Discord | [LanceDB article with community link](https://www.lancedb.com/blog/keep-your-data-fresh-with-cocoindex-and-lancedb) | Join the LanceDB-specific community, review channel guidance, and seek technical feedback on the 500-row write slowdown. Do not confuse it with the separate Lance format Discord. |
| Reddit | [r/LangChain](https://www.reddit.com/r/LangChain/), [r/LocalLLaMA](https://www.reddit.com/r/LocalLLaMA/), [r/dataengineering](https://www.reddit.com/r/dataengineering/) | Participate in relevant technical threads first. For r/dataengineering, [moderator guidance](https://www.reddit.com/r/dataengineering/comments/1tip2yj/meta_post_promotion_and_ai_generated_text/) says self-promotion is limited; verify the latest subreddit rules before posting. A result-focused discussion is more useful than a package advertisement. |
| Hacker News | [Show HN guidelines](https://news.ycombinator.com/showhn.html) | Only after the two-command demo is easy to run from a clean clone and the author can stay to answer questions. HN says Show HN is for things people can try, not articles; write the final submission in your own voice and do not ask for votes. |
| PyPI/GitHub users | [PyPI package](https://pypi.org/project/strands-lancedb-memory/), [repository Issues](https://github.com/Shreyas652/strands-lancedb-memory/issues) | Invite specific bug reports with Python/Strands/LanceDB versions and a redacted reproducer. Do not request private traces in public. |

## Outreach sequence

1. Publish the technical documentation and demo code in this repository after review, then verify that `pip install` and both demo commands work on a clean environment.
2. Contribute useful answers in one Strands and one LanceDB discussion before introducing the package.
3. Ask a concrete question: “Which single-host memory workload would you want validated next?” Offer the benchmark script, raw timings, and limitations.
4. Log only genuine replies, issues, external forks/integrations, and reproducible problems. A star or download alone is not adoption evidence.

Any public post, direct message, maintainer outreach, or external PR remains a draft until the owner approves the exact text and venue.
