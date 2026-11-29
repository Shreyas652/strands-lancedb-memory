# Thirty days of organic developer adoption work

Start: 29 November 2026. This is a work plan, not a forecast of stars or downloads. Public posts, direct outreach, external PRs, and releases require the owner's approval of the exact content and destination. Mark an action complete only after saving evidence in the tracker or linking a merged change.

| Day | Date | Action | Evidence or deliverable |
| ---: | --- | --- | --- |
| 1 | Nov 29 | Audit source, docs, tests, and benchmark provenance. | `AUDIT.md` and baseline test output. |
| 2 | Nov 30 | Verify the two-process Agent demo on a clean Windows environment. | Terminal log, README commands, no key. |
| 3 | Dec 1 | Run the offline public-API validation at 100 and 500 rows. | Fingerprinted JSON, raw timings, caveats. |
| 4 | Dec 2 | Review code and docs diff; run the full local checks. | Passing test/lint/type/artifact commands. |
| 5 | Dec 3 | Open a reviewable PR in this repository for the technical improvements. | PR link and CI status; no new release. |
| 6 | Dec 4 | Fix any valid review or CI findings. | Linked commits and check results. |
| 7 | Dec 5 | Test the demo from a fresh clone on Linux and record time-to-first-success. | Clean-environment log and observed minutes. |
| 8 | Dec 6 | Add a minimal troubleshooting section for issues found during the clean run. | README or issue link. |
| 9 | Dec 7 | Verify GitHub description, topics, README rendering, and PyPI install instructions. | Metadata snapshot and clean `pip install` result. |
| 10 | Dec 8 | Ask one Strands user a narrow technical question in an approved venue. | Public thread or anonymized feedback entry. |
| 11 | Dec 9 | Reproduce and answer an existing Strands memory question without promoting the package. | Helpful public response link. |
| 12 | Dec 10 | Ask one LanceDB user for feedback on incremental-write performance. | Technical discussion link and response log. |
| 13 | Dec 11 | Re-run the 500-row benchmark on Linux with the same runner. | Comparable raw JSON with machine details. |
| 14 | Dec 12 | Analyze the Windows/Linux write-rate difference and one bottleneck hypothesis. | Short issue or design note; no unsupported conclusion. |
| 15 | Dec 13 | Review tracked downloads/stars/forks and separate reach from actual users. | Dated snapshot and weekly notes. |
| 16 | Dec 14 | Ask the owner to approve one customized LinkedIn post and its final wording. | Approved or revised draft; no automatic posting. |
| 17 | Dec 15 | Publish the approved post manually; answer technical questions. | Link and substantive replies, if approved. |
| 18 | Dec 16 | Ask one developer to run the two-command demo on their own machine. | Consent-based success/failure note. |
| 19 | Dec 17 | Turn that developer's first failure into a reproducible issue or docs fix. | Issue/commit link and verification. |
| 20 | Dec 18 | Review the Strands memory-store catalog requirements and descriptor. | Gap list; external PR text only. |
| 21 | Dec 19 | Request owner review of the exact external catalog PR draft. | Reviewed text and links; no submission yet. |
| 22 | Dec 20 | Share one approved technical article with a relevant community, following its rules. | Post link and discussion notes, if approved. |
| 23 | Dec 21 | Write a FAQ from real questions received so far. | Questions linked to evidence; no invented FAQ. |
| 24 | Dec 22 | Invite a second independent developer to test a different workflow. | Anonymized test notes and reproducible setup. |
| 25 | Dec 23 | Compare Strands and LangGraph adapters under a proposed common synthetic protocol. | Protocol PR or design doc; no cross-framework score claim yet. |
| 26 | Dec 24 | Run both adapters only after the protocol is fixed and dependencies are available. | Raw reports with identical inputs and machine. |
| 27 | Dec 25 | Assess top two usability failures and whether to fix or document them. | Prioritized issues with owner and evidence. |
| 28 | Dec 26 | Review contribution guide, issue templates, and a small first-contributor task. | Maintainer-ready contribution path. |
| 29 | Dec 27 | Prepare a monthly evidence summary: actual integrations, feedback, issues, and repeat users. | Linked source table with unknowns left blank. |
| 30 | Dec 28 | Decide next month's engineering focus from user evidence; archive ineffective channels. | Decision record and 30-day retrospective. |

On days without an approved public action, continue private testing, documentation, and answering existing technical questions where authorized. The goal is qualified feedback and reproducible integrations, not artificial engagement.
