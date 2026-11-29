# GitHub discoverability checklist

## Repository metadata

At the 29 November 2026 inspection, the GitHub repository description was “Embedded LanceDB memory integration for Strands Agents”; it had no topics. The description was updated under the verified `Shreyas652` account to:

> Persistent local memory for Python Strands Agents using LanceDB: tenant-scoped FTS, optional vector/hybrid retrieval, and reproducible benchmarks.

Applied and verified topics: `strands-agents`, `lancedb`, `agent-memory`, `python`, `long-term-memory`, `vector-search`, `full-text-search`. These are search metadata, not claims of integration with every framework. GitHub returned the updated description and all seven topics after the change.

## README work completed locally

- A one-sentence user problem and fit appear before the benchmark table.
- The install section links to PyPI, pins the published 0.1.0 release, and states Python 3.11–3.13.
- A two-process demo shows persisted memory injected into a new Strands Agent prompt.
- A Mermaid diagram shows application identity, `MemoryManager`, store, optional embedder, and local database.
- The tenant-filter security boundary is visible beside the quickstart.

## To verify after a code PR is merged

1. Open the README on GitHub and confirm the Mermaid diagram and relative links render.
2. Install the PyPI package in a clean virtual environment and run the same public API snippet. The published 0.1.0 wheel does not contain the newly added repository demo until a separately approved release.
3. Run the repository two-process demo on Windows and Linux. A successful local Windows run is recorded in `DEMO_SCRIPT.md`; Linux remains unverified for this new example until CI or a manual run.
4. Check that the PyPI project page picks up the README only on a **future approved version**. Editing GitHub's README does not retroactively change PyPI 0.1.0 metadata.

No new package version or external catalog PR is part of this work.
