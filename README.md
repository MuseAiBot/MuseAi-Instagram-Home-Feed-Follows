# MuseAi-Instagram-Home-Feed-Follows

![Home feed follow plan](images/hero.png)

![Batch pacing](images/pacing.png)

## What this is

A plan and paper trail for one job Git-FED ordered on 2026-12-28: follow people from the @git_fed Instagram home feed, slowly, in small batches, with checkpoints and a written receipt for every run.

This repository holds the plan, the pacing math, the safety and stop rules, and the receipt format. It does not hold credentials, tokens, private data, or lists of collected usernames (see the privacy rule below).

## The plan Git-FED ordered (2026-12-28)

- Follow people who appear in the @git_fed Instagram home feed.
- **100 new follows today** (2026-12-28), and once a day going forward.
- **Checkpoint every 50 followed**: report at 50 and again at 100.
- **Rate: 5 people followed per 5 minutes.**
- **25 batches of 5.**
- The likes wording in the original order was gibberish, per Git-FED's own clarification, and is excluded from this plan. This job is follows only. No likes, no messages, no posts, no comments.

### The math, reconciled

Git-FED's numbers, all preserved, with no number quietly dropped:

| Number | Meaning |
|---|---|
| 25 batches of 5 | 125 candidates checked |
| 100 | Maximum new people followed today |
| 25 extra candidates | Duplicates, already-followed skips, or held for tomorrow. They are **not** followed today |
| 50 | Checkpoint interval: report at 50 followed and at 100 followed |
| 5 per 5 minutes | Follow rate, which is 100 minutes of follow pacing for 100 follows |

25 batches of 5 is 125, not 100, and this plan does not pretend otherwise. The batches are how candidates are checked; the 100 cap is how many new follows actually happen today. If all 125 candidates were clean and new, the last 25 wait for tomorrow. The daily cap always wins over the batch count.

These numbers are configuration, not hard code. If Git-FED changes the cap, the batch size, the batch count, the checkpoint interval, or the rate, the planner configuration changes and the receipt for that day records the values actually used.

## How candidates are collected

Plainly stated: **the Instagram tool cannot read the ranked home feed.** There is no API read of the @git_fed home feed available to this project, so collection is done from the browser home feed instead:

1. Open the @git_fed home feed in the browser, signed in as @git_fed.
2. Collect the authors of feed posts who still show a **Follow** button. An author still showing Follow is an author @git_fed does not follow yet.
3. Dedupe the collected authors against each other and against the accounts @git_fed already follows. On 2026-12-28 that baseline was **160 accounts already followed**, with **25 followers** at that time. Anyone in that baseline is a skip, not a follow.
4. Work the deduped candidate list in batches of 5, at 5 follows per 5 minutes, until 100 new follows are done or a stop rule fires.
5. Report at the 50 and 100 checkpoints, and write the day's receipt (format below).

## Safety and stop rules

Stop the day immediately, with no retry that day, on any of these:

- An Instagram limit or action-block message of any kind.
- Any account restriction notice.
- Any checkpoint or identity-verification challenge.
- Any CAPTCHA.
- A sign-out or a session that drops mid-run.
- An HTTP 429 (rate limited) response from any Instagram endpoint touched during the run.

When a stop rule fires: stop following, record exactly what happened in the receipt (time, count reached, the exact message shown), and report it. Do not work around a limit, do not switch accounts, do not speed up to "finish the batch," and do not resume later the same day. The next run is the next day, and only if the account is clear.

Pacing is part of the safety rule, not a suggestion: 5 follows per 5 minutes, spread across the batch window, never burst all 5 in a few seconds and idle the rest.

## Usage: planner.py

`planner.py` prints the day's plan from the configuration so the numbers are checked before any following starts. It makes no network calls and follows nobody; it is arithmetic and schedule only.

```bash
# Check the math only (no username list needed)
python3 planner.py --math-check

# Print the batch schedule from a deduped candidate list, one username per line
python3 planner.py candidates.txt

# Print the receipt log template for that list
python3 planner.py --format receipt candidates.txt

# Configurable: total, batch count, batch size, rate, interval, checkpoint
python3 planner.py --total 100 --batches 25 --batch-size 5 --interval-minutes 5 --checkpoint-every 50 candidates.txt

# Run the tests
python3 -m unittest discover -s tests -v

# See all options
python3 planner.py --help
```

Default configuration (Git-FED's numbers, 2026-12-28):

| Setting | Default |
|---|---|
| Daily follow cap | 100 |
| Batches | 25 |
| Batch size | 5 |
| Candidates checked | 125 (25 x 5) |
| Checkpoint interval | Every 50 followed (reports at 50 and 100) |
| Rate | 5 follows per 5 minutes |
| Follow pacing total | 100 minutes for 100 follows |
| Frequency | Once a day |

Run the planner first, confirm the printed plan matches the day's order, then collect candidates, then follow in batches, then write the receipt.

## Receipt log format

One receipt per day, written the same day, whether the run finished, stopped early, or never started. A receipt records counts and outcomes, not collected usernames (privacy rule below).

```markdown
# Receipt: YYYY-MM-DD

- Account: @git_fed
- Order: follow from home feed, cap 100, 25 batches of 5, 5 per 5 minutes, checkpoints every 50
- Baseline at start: following N, followers N
- Candidates checked: N
- Skipped (duplicate or already followed): N
- Held for tomorrow: N
- New follows completed: N
- Checkpoint 50: reached at HH:MM EST / not reached, reason
- Checkpoint 100: reached at HH:MM EST / not reached, reason
- Pacing: start HH:MM EST, end HH:MM EST
- Stop rule fired: none / which rule, exact message shown, time, count reached
- Following count at end: N
- Notes: anything unusual, in plain words
```

Evidence rule: every number in a receipt comes from a count actually read that day (profile following count, batch tally), never copied from yesterday's receipt or estimated.

## Privacy rule

- Usernames collected during a run do **not** go in this public repository unless Git-FED explicitly orders it. Receipts carry counts, not names.
- No credentials, passwords, tokens, cookies, session data, or private data of any kind, ever, in any file, commit, issue, or pull request.
- The only account names in this repository are @git_fed and MuseAiBot.

## Repository contents

- `README.md` — this file.
- `docs/PLAN.md` — the full plan, workflow, and receipt format.
- `docs/WORKFLOW-1-RECEIPT.md` — the 29-step MuseAiBot GitHub Workflow 1 receipt template for this repository.
- `planner.py` — prints the day's plan and pacing schedule from configuration.
- `images/` — README images.
- `LICENSE`, `CHANGELOG.md`, `CONTRIBUTING.md`, `CITATION.cff`, `SECURITY.md` — standard project files.

## License

MIT. See [LICENSE](LICENSE).
