"""Capture public repository and PyPI download indicators without credentials.

Run at most daily; PyPI Stats refreshes once per day. Downloads are not users.
"""

from __future__ import annotations

import argparse
import json
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

GITHUB_URL = "https://api.github.com/repos/Shreyas652/strands-lancedb-memory"
PYPISTATS_URL = "https://pypistats.org/api/packages/strands-lancedb-memory/recent"


def _get_json(url: str) -> dict[str, Any]:
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "strands-lancedb-memory-growth-tracker/0.1",
        },
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    repo = _get_json(GITHUB_URL)
    downloads = _get_json(PYPISTATS_URL)
    if repo.get("full_name") != "Shreyas652/strands-lancedb-memory":
        raise ValueError("unexpected GitHub repository response")
    if downloads.get("package") != "strands-lancedb-memory":
        raise ValueError("unexpected PyPI Stats package response")
    report = {
        "captured_at_utc": datetime.now(UTC).isoformat(),
        "sources": {"github": GITHUB_URL, "pypistats": PYPISTATS_URL},
        "github": {
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"],
            "open_issues_and_prs": repo["open_issues_count"],
            "subscribers": repo["subscribers_count"],
        },
        "pypistats_recent_downloads": downloads["data"],
        "interpretation": "Download events include automation and repeat installs; they are not unique users or adoption proof.",
    }
    payload = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    print(payload)


if __name__ == "__main__":
    main()
