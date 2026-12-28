# Plan: Instagram Home Feed Follows

Ordered by Git-FED on 2026-12-28. Clarified twice the same day: the likes wording in the original order was gibberish and is excluded. This job is follows only.

## The order

- Follow people from the @git_fed Instagram home feed.
- 100 new follows today (2026-12-28).
- Checkpoint/report every 50 followed.
- 25 batches of 5.
- Rate: 5 people followed per 5 minutes.
- Once a day going forward.
- No likes, no messages, no posts, no comments. Follows only.

## The math, reconciled

Every number Git-FED gave is preserved. None is silently dropped or rounded into another.

- 25 batches of 5 = **125 candidates checked**. That is not 100, and this plan does not claim it is.
- **Follow at most 100 new people today.** The cap is the hard number.
- The extra 25 candidates are duplicates, already-followed skips, or held for tomorrow. They are **not** followed today, even if they are clean and new.
- Checkpoint and report every 50 followed: at **50** and at **100**.
- Pacing: 5 follows per 5 minutes = **100 minutes of follow pacing** for 100 follows.

The batches are the unit of checking; the cap is the unit of following. If a day's candidate list runs dry before 100 (too many duplicates or already-followed authors), the run ends short and the receipt says so. The cap is never exceeded to use up a batch, and batches are never added to reach the cap faster.

All of these numbers are configuration. Changing any of them is a configuration change ordered by Git-FED, and the day's receipt records the values actually used.

## Baseline (2026-12-28)

- Account: @git_fed.
- Already following: **160 accounts**.
- Followers: **25**.
- The 160 already-followed accounts are the dedupe baseline for the first run. Later runs dedupe against the then-current following list, read fresh that day.

## Collection: how candidates are found

Plainly stated: **the Instagram tool cannot read the ranked home feed.** No tool available to this project returns the @git_fed home feed, so collection happens in the browser:

1. Open the @git_fed home feed in the browser, signed in as @git_fed.
2. Scroll the feed and collect post authors who still show a **Follow** button. Still showing Follow means not yet followed.
3. Dedupe collected authors against each other (the same author can appear more than once in a feed).
4. Dedupe against the already-following baseline (160 accounts on 2026-12-28, fresh count on later days). Anyone already followed is a skip.
5. The surviving list is the candidate list, worked in batches of 5 until 125 candidates have been checked or 100 new follows are complete, whichever comes first.

Collection is read-only. Scrolling and reading author names follows nobody; following starts only in the batch step, at the ordered rate.

## Workflow for one day

1. **Read the baseline.** Open the @git_fed profile, record the following count and follower count, with the time (EST).
2. **Print the plan.** Run `python3 planner.py`, confirm the printed configuration matches the day's order (cap, batches, batch size, checkpoint interval, rate).
3. **Collect candidates** from the browser home feed as above. Count them.
4. **Dedupe** against the baseline and within the list. Count skips.
5. **Follow in batches of 5**, at 5 follows per 5 minutes, spread across each 5-minute window. Tally every follow. Never burst.
6. **Checkpoint at 50 followed:** pause, report the count, the time, and any warnings seen. Then continue.
7. **Stop at 100 followed**, or when 125 candidates have been checked, or when a stop rule fires, whichever comes first. Remaining clean candidates are held for tomorrow, not followed.
8. **Checkpoint at 100** (or at the final count if the run ended short): report count, time, and outcome.
9. **Read the ending baseline.** Record the following count again. It should equal the starting count plus the new follows completed; if it does not, the receipt says so and explains what is known.
10. **Write the receipt** the same day, in the format below, and report it.

## Safety and stop rules

Stop the day immediately, no retry that day, on any of:

- An Instagram limit or action-block message.
- Any account restriction notice.
- Any checkpoint or identity-verification challenge.
- Any CAPTCHA.
- A sign-out or dropped session mid-run.
- An HTTP 429 response from any Instagram endpoint touched during the run.

On a stop: stop following at once, write down the exact message shown, the time, and the count reached, put all three in the receipt, and report. Do not work around the limit, do not switch accounts or devices to continue, do not finish the current batch, and do not resume later the same day. The next attempt is the next scheduled day, and only with the account clear. If the same stop fires on consecutive days, that is reported as a pattern, not retried harder.

Pacing is a safety rule: 5 follows per 5 minutes, spread out. A run that finishes "early" by bursting has broken the plan even if the count is right.

## Receipt format

One receipt per day, written the same day, finished or not. Counts and outcomes only; no collected usernames (privacy rule below).

```markdown
# Receipt: YYYY-MM-DD

- Account: @git_fed
- Order: follow from home feed, cap 100, 25 batches of 5, 5 per 5 minutes, checkpoints every 50
- Baseline at start: following N, followers N (read HH:MM EST)
- Candidates collected from home feed: N
- Skipped, duplicates within list: N
- Skipped, already followed: N
- Candidates checked in batches: N
- Held for tomorrow: N
- New follows completed: N
- Checkpoint 50: reached HH:MM EST / not reached, reason
- Checkpoint 100: reached HH:MM EST / not reached, reason
- Pacing: first follow HH:MM EST, last follow HH:MM EST
- Stop rule fired: none / rule, exact message shown, time, count reached
- Following count at end: N (read HH:MM EST)
- Count check: start following + new follows = end following, yes/no, explanation if no
- Notes: anything unusual, plain words
```

Evidence rule: every number is read or tallied that day. No number is copied from a previous receipt, estimated, or rounded. If a count could not be read, the receipt says "not read" and why, instead of guessing.

## Privacy rule

- Collected usernames do not go in this public repository unless Git-FED explicitly orders it. Working lists stay out of the repo; receipts carry counts.
- No credentials, passwords, tokens, cookies, session data, or private data ever, in any file, commit, issue, or pull request.
- The only account names in this repository are @git_fed and MuseAiBot.

## Configuration reference

| Setting | Default (2026-12-28) |
|---|---|
| Daily follow cap | 100 |
| Batches per day | 25 |
| Batch size | 5 |
| Candidates checked per day | 125 |
| Checkpoint interval | Every 50 followed |
| Rate | 5 follows per 5 minutes |
| Follow pacing total | 100 minutes |
| Frequency | Once a day |

`planner.py` holds these as configuration and prints the day's schedule from them. It makes no network calls and follows nobody.
