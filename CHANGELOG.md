# Changelog

All notable changes to this project are documented here.

## [0.1.0] - 2026-12-28

### Added

- Initial repository: plan for following people from the @git_fed Instagram home feed, ordered by Git-FED on 2026-12-28.
- Documented numbers with reconciliation: 25 batches of 5 = 125 candidates checked, follow at most 100 new people per day, extra 25 candidates are duplicates, already-followed skips, or held for tomorrow; checkpoint/report every 50 followed (at 50 and 100); rate 5 follows per 5 minutes, 100 minutes of follow pacing; once a day.
- Collection method documented: the Instagram tool cannot read the ranked home feed, so candidates are browser home feed authors still showing Follow, deduped against the 160 accounts @git_fed already followed on 2026-12-28 (25 followers then).
- Safety and stop rules: stop the day on any Instagram limit, restriction, checkpoint, CAPTCHA, sign-out, or HTTP 429.
- Receipt log format for daily runs.
- Privacy rule: collected usernames stay out of the public repository unless Git-FED orders otherwise; no credentials, tokens, or private data ever.
- Standard project files: LICENSE (MIT), CONTRIBUTING.md, CITATION.cff, SECURITY.md, .github/FUNDING.yml, docs/PLAN.md, docs/WORKFLOW-1-RECEIPT.md.
