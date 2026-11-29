# Adoption and feedback tracking

Run `uv run python MARKETING_AND_GROWTH/tracking/snapshot.py --output MARKETING_AND_GROWTH/tracking/snapshots/YYYY-MM-DD.json` at most once per UTC day. Replace the date in the path. The script uses public GitHub repository metadata and [PyPI Stats' recent-download API](https://pypistats.org/api/) without credentials. PyPI Stats updates daily and excludes known mirrors from its default numbers; download events can still be bots, CI, or repeat installs. They are **not unique developers**.

The GitHub `open_issues_count` field includes pull requests, so the script names it `open_issues_and_prs`. For issue-only analysis, inspect the repository Issues page or add a separate GitHub search query with its own timestamp and rate-limit handling.

The first [dated snapshot](snapshots/2026-11-29.json), captured at 13:20 UTC on 29 November 2026, reported 0 stars, 0 forks, 0 open issues/PRs, and PyPI Stats recent download counts of 5 last day and 133 last week/month. These are a baseline for later comparison, **not** a count of developers or successful installs. The API's windows overlap and should not be added together.

Record external integrations in [`external_integrations.csv`](external_integrations.csv) only when there is a public repository, dependency file, documentation page, or explicit permission to record a private integration. Record direct developer feedback in [`feedback.csv`](feedback.csv) with consent and a redacted summary. A GitHub star, fork, or PyPI download is a reach indicator, not proof of a successful integration.

Weekly review questions:

1. How many independent developers ran the demo and reported the outcome?
2. What reproducible install, API, or data-quality failures appeared? Link the issue and time to first useful response.
3. Which external projects actually imported the package? Verify code or a developer statement.
4. Did a documentation or code change shorten time-to-first-success for a clean environment?

Do not collect user names, private traces, email addresses, API keys, or customer data in these committed CSV files. Use anonymized IDs and links to public evidence only.
