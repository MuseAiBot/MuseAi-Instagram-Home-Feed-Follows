#!/usr/bin/env python3
"""MuseAi-Instagram-Home-Feed-Follows: batch planner (planning only).

This program only plans and prints a schedule / receipt template.
It does not follow, like, message, or post anywhere, and it makes
no network calls.

Git-FED's exact numbers, reconciled so every number is preserved
(the "muse math"):

    25 batches of 5   = 125 candidates checked
    follow cap        = at most 100 new people followed today
    extra 25          = duplicates, already-followed skips, or held
                        for tomorrow -- NOT followed today
    checkpoints       = report every 50 followed, at 50 and 100
    pacing            = 5 follows per 5 minutes
                        = 100 minutes of follow pacing for 100 follows

25 batches of 5 is 125 candidates checked. It is NOT 100 follows.
The follow cap (``--total``) always wins: this planner never
schedules more follows than the cap, no matter how long the
candidate list is.

Everything is configurable: ``--total`` (follow cap), ``--batches``
(batch count), ``--batch-size``, ``--interval-minutes``, and
``--rate`` (people per interval; an alias that sets the batch size).
Examples of other configurations:

    --batch-size 4            -> 25 batches of 4 = 100 candidates,
                                 100 followed, 0 held
    --total 125               -> 25 batches of 5 = 125 candidates,
                                 125 followed, 0 held

Usage:
    planner.py candidates.txt
    planner.py candidates.txt --start 2026-12-28T09:00:00
    cat candidates.txt | planner.py
    planner.py candidates.txt --format receipt
    planner.py candidates.txt --format receipt --receipt-format markdown
    planner.py --math-check

Input is one username per line (a leading "@" is stripped, blank
lines and "#" comment lines are ignored). The list is de-duplicated
preserving first-seen order before planning.
"""

from __future__ import annotations

import argparse
import csv
import io
import sys
from dataclasses import dataclass, field
from datetime import datetime, timedelta

# Git-FED's numbers (defaults).
DEFAULT_TOTAL = 100            # follow cap: new people followed today
DEFAULT_BATCHES = 25           # batches of candidates checked
DEFAULT_BATCH_SIZE = 5         # candidates per batch
DEFAULT_INTERVAL_MINUTES = 5   # pacing: one batch window per 5 minutes
DEFAULT_CHECKPOINT_EVERY = 50  # report every 50 followed

RESULT_OPTIONS = ("followed", "requested", "skipped", "blocked")


def dedupe_usernames(lines):
    """Clean and de-duplicate usernames, preserving first-seen order.

    Strips whitespace and one leading "@", skips blank lines and
    "#" comment lines, and drops later duplicates (case-insensitive,
    keeping the first spelling seen).
    """
    seen = set()
    result = []
    for line in lines:
        name = line.strip()
        if not name or name.startswith("#"):
            continue
        if name.startswith("@"):
            name = name[1:].strip()
        if not name:
            continue
        key = name.casefold()
        if key in seen:
            continue
        seen.add(key)
        result.append(name)
    return result


@dataclass
class Batch:
    number: int                      # 1-based batch number
    offset_minutes: int              # start offset from --start
    start_time: datetime             # scheduled window start
    window_end: datetime             # scheduled window end
    follow: list = field(default_factory=list)   # scheduled to follow
    held: list = field(default_factory=list)     # checked, not followed today
    cumulative_followed: int = 0     # follows scheduled up to & incl. this batch
    checkpoints: list = field(default_factory=list)  # e.g. [50] or [100]

    @property
    def usernames(self):
        return self.follow + self.held


@dataclass
class Plan:
    total: int
    batches_configured: int
    batch_size: int
    interval_minutes: int
    checkpoint_every: int
    start: datetime
    input_count: int                 # deduped usernames supplied
    candidate_capacity: int          # batches * batch_size
    candidates_checked: int          # min(input, capacity)
    followed_count: int              # scheduled follows (<= total, cap wins)
    held_count: int                  # checked but not followed today
    deferred_count: int              # beyond the candidate pool entirely
    batches: list = field(default_factory=list)
    checkpoint_points: list = field(default_factory=list)

    @property
    def not_followed_today(self):
        return self.held_count + self.deferred_count

    @property
    def follow_batches(self):
        """Number of batches that contain at least one scheduled follow."""
        return sum(1 for b in self.batches if b.follow)

    @property
    def pacing_minutes(self):
        """Follow pacing window: follow batches x interval.

        Default: 20 batches carrying follows x 5 minutes = 100 minutes
        for 100 follows at 5 follows per 5 minutes. (The remaining
        5 batches are the held/skipped candidate pool, not pacing.)
        """
        return self.follow_batches * self.interval_minutes


def build_plan(usernames, total=DEFAULT_TOTAL, batches=DEFAULT_BATCHES,
               batch_size=DEFAULT_BATCH_SIZE,
               interval_minutes=DEFAULT_INTERVAL_MINUTES,
               checkpoint_every=DEFAULT_CHECKPOINT_EVERY,
               start=None):
    """Build a follow plan from a deduped username list.

    The candidate pool is ``batches * batch_size`` people checked.
    At most ``total`` of them are scheduled to follow (cap wins);
    the rest of the pool is held/skipped (duplicates,
    already-followed, or held for tomorrow) and anyone beyond the
    pool is deferred. Checkpoints land on every multiple of
    ``checkpoint_every`` scheduled follows.
    """
    for name, value in (("total", total), ("batches", batches),
                        ("batch_size", batch_size),
                        ("interval_minutes", interval_minutes),
                        ("checkpoint_every", checkpoint_every)):
        if value <= 0:
            raise ValueError(f"{name} must be a positive integer, got {value}")

    if start is None:
        start = datetime.now().astimezone()

    capacity = batches * batch_size
    checked = list(usernames[:capacity])
    deferred = max(0, len(usernames) - capacity)
    follow_count = min(total, len(checked))
    held_count = len(checked) - follow_count

    checkpoint_points = list(range(checkpoint_every, follow_count + 1,
                                   checkpoint_every))

    plan_batches = []
    cumulative = 0
    for index in range(batches):
        chunk = checked[index * batch_size:(index + 1) * batch_size]
        if not chunk:
            break
        # Position of this chunk within the checked list decides the
        # follow/held split; the cap can cut through a batch.
        chunk_start = index * batch_size
        follow = [u for pos, u in enumerate(chunk, start=chunk_start)
                  if pos < follow_count]
        held = [u for pos, u in enumerate(chunk, start=chunk_start)
                if pos >= follow_count]
        previous_cumulative = cumulative
        cumulative += len(follow)
        hits = [cp for cp in checkpoint_points
                if previous_cumulative < cp <= cumulative]
        offset = index * interval_minutes
        window_start = start + timedelta(minutes=offset)
        plan_batches.append(Batch(
            number=index + 1,
            offset_minutes=offset,
            start_time=window_start,
            window_end=window_start + timedelta(minutes=interval_minutes),
            follow=follow,
            held=held,
            cumulative_followed=cumulative,
            checkpoints=hits,
        ))

    return Plan(
        total=total,
        batches_configured=batches,
        batch_size=batch_size,
        interval_minutes=interval_minutes,
        checkpoint_every=checkpoint_every,
        start=start,
        input_count=len(usernames),
        candidate_capacity=capacity,
        candidates_checked=len(checked),
        followed_count=follow_count,
        held_count=held_count,
        deferred_count=deferred,
        batches=plan_batches,
        checkpoint_points=checkpoint_points,
    )


def math_check_lines(total=DEFAULT_TOTAL, batches=DEFAULT_BATCHES,
                     batch_size=DEFAULT_BATCH_SIZE,
                     interval_minutes=DEFAULT_INTERVAL_MINUTES,
                     checkpoint_every=DEFAULT_CHECKPOINT_EVERY):
    """The documented reconciliation, for the configured numbers."""
    capacity = batches * batch_size
    followed = min(total, capacity)
    held = capacity - followed
    checkpoints = list(range(checkpoint_every, followed + 1, checkpoint_every))
    follow_batches = -(-followed // batch_size) if followed else 0  # ceil
    pacing = follow_batches * interval_minutes
    lines = [
        "MATH CHECK (muse math, every number preserved)",
        f"  {batches} batches of {batch_size} = {capacity} candidates checked",
        f"  follow cap (--total): at most {total} new people followed today",
        f"  scheduled follows: {followed} "
        f"(in {follow_batches} batches of up to {batch_size})",
        f"  extra {held} candidates: duplicates, already-followed skips, "
        f"or held for tomorrow -- NOT followed today",
        f"  checkpoints: report every {checkpoint_every} followed"
        + (f", at {', '.join(str(c) for c in checkpoints)}"
           if checkpoints else " (none reached)"),
        f"  pacing: {batch_size} follows per {interval_minutes} minutes "
        f"= {pacing} minutes of follow pacing for {followed} follows",
        f"  note: {batches} batches of {batch_size} = {capacity} candidates "
        f"checked, not {followed} follows; the cap wins.",
        "  alternatives are config changes, e.g. --batch-size 4 "
        "(25 x 4 = 100 candidates, 100 followed, 0 held) or "
        "--total 125 (25 x 5 = 125 candidates, 125 followed, 0 held).",
    ]
    return lines


def format_schedule(plan):
    lines = []
    lines.append("INSTAGRAM HOME-FEED FOLLOW PLAN (planning only, no actions taken)")
    lines.append(f"start: {plan.start.isoformat(timespec='minutes')}")
    lines.append(
        f"config: --total {plan.total} --batches {plan.batches_configured} "
        f"--batch-size {plan.batch_size} "
        f"--interval-minutes {plan.interval_minutes} "
        f"--checkpoint-every {plan.checkpoint_every}")
    lines.append(
        f"rate: {plan.batch_size} follows per {plan.interval_minutes} minutes")
    lines.append("")
    lines.extend(math_check_lines(plan.total, plan.batches_configured,
                                  plan.batch_size, plan.interval_minutes,
                                  plan.checkpoint_every))
    lines.append("")
    lines.append(f"deduped usernames supplied: {plan.input_count}")
    lines.append(f"candidate pool capacity: {plan.candidate_capacity} "
                 f"({plan.batches_configured} batches x {plan.batch_size})")
    lines.append(f"candidates checked: {plan.candidates_checked}")
    lines.append(f"scheduled to follow today: {plan.followed_count} "
                 f"(cap {plan.total})")
    lines.append(f"held/skipped in pool (not followed today): {plan.held_count}")
    lines.append(f"deferred beyond candidate pool: {plan.deferred_count}")
    lines.append(f"total not followed today: {plan.not_followed_today}")
    lines.append(f"follow pacing: {plan.pacing_minutes} minutes "
                 f"({plan.follow_batches} follow batches x "
                 f"{plan.interval_minutes} minutes)")
    lines.append("")
    if not plan.batches:
        lines.append("No usernames supplied: no batches scheduled.")
        return "\n".join(lines) + "\n"
    for batch in plan.batches:
        lines.append(
            f"Batch {batch.number:02d}  T+{batch.offset_minutes:03d} min  "
            f"{batch.start_time.isoformat(timespec='minutes')} to "
            f"{batch.window_end.isoformat(timespec='minutes')}  "
            f"(cumulative followed after batch: {batch.cumulative_followed})")
        for name in batch.follow:
            lines.append(f"  follow  @{name}")
        for name in batch.held:
            lines.append(f"  held    @{name}  "
                         f"(checked; duplicate / already-followed / "
                         f"held for tomorrow, not followed today)")
        for cp in batch.checkpoints:
            lines.append(f"  *** CHECKPOINT {cp}: {cp} followed -- "
                         f"stop and report before continuing ***")
    return "\n".join(lines) + "\n"


def receipt_rows(plan):
    """Rows for the receipt log template.

    Follow rows leave ``result`` blank to fill in with one of
    followed/requested/skipped/blocked. Held rows are pre-marked
    skipped because they are not followed today.
    """
    rows = []
    for batch in plan.batches:
        date = batch.start_time.date().isoformat()
        for name in batch.follow:
            rows.append({
                "date": date,
                "batch": batch.number,
                "username": name,
                "result": "",
                "notes": "result: " + "/".join(RESULT_OPTIONS),
            })
        for name in batch.held:
            rows.append({
                "date": date,
                "batch": batch.number,
                "username": name,
                "result": "skipped",
                "notes": "held: duplicate / already-followed / "
                         "held for tomorrow, not followed today",
            })
    return rows


def format_receipt(plan, receipt_format="csv"):
    rows = receipt_rows(plan)
    if receipt_format == "markdown":
        lines = [
            "| date | batch | username | result | notes |",
            "| --- | --- | --- | --- | --- |",
        ]
        for row in rows:
            lines.append(
                f"| {row['date']} | {row['batch']} | @{row['username']} "
                f"| {row['result']} | {row['notes']} |")
        return "\n".join(lines) + "\n"
    buffer = io.StringIO()
    writer = csv.DictWriter(
        buffer, fieldnames=["date", "batch", "username", "result", "notes"])
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def parse_start(value):
    if value is None:
        return datetime.now().astimezone()
    text = value.strip()
    if text.endswith(("Z", "z")):
        text = text[:-1] + "+00:00"
    parsed = datetime.fromisoformat(text)
    if parsed.tzinfo is None:
        parsed = parsed.astimezone()
    return parsed


def read_usernames(path):
    if path and path != "-":
        with open(path, "r", encoding="utf-8") as handle:
            return dedupe_usernames(handle)
    if path == "-" or not sys.stdin.isatty():
        return dedupe_usernames(sys.stdin)
    return []


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Plan Instagram home-feed follow batches "
                    "(planning only; takes no actions).")
    parser.add_argument("file", nargs="?", default=None,
                        help="username list, one per line "
                             "(default: stdin; '-' also means stdin)")
    parser.add_argument("--total", type=int, default=DEFAULT_TOTAL,
                        help="follow cap: max new people followed today "
                             f"(default {DEFAULT_TOTAL})")
    parser.add_argument("--batches", type=int, default=DEFAULT_BATCHES,
                        help="batch count of candidates checked "
                             f"(default {DEFAULT_BATCHES})")
    parser.add_argument("--batch-size", type=int, default=DEFAULT_BATCH_SIZE,
                        help=f"candidates per batch (default {DEFAULT_BATCH_SIZE})")
    parser.add_argument("--rate", type=int, default=None,
                        help="people followed per interval; sets --batch-size")
    parser.add_argument("--interval-minutes", type=int,
                        default=DEFAULT_INTERVAL_MINUTES,
                        help="minutes per batch window "
                             f"(default {DEFAULT_INTERVAL_MINUTES})")
    parser.add_argument("--checkpoint-every", type=int,
                        default=DEFAULT_CHECKPOINT_EVERY,
                        help="report every N followed "
                             f"(default {DEFAULT_CHECKPOINT_EVERY})")
    parser.add_argument("--start", default=None,
                        help="ISO start time (default: now)")
    parser.add_argument("--format", choices=("schedule", "receipt", "math-check"),
                        default="schedule",
                        help="output format (default schedule)")
    parser.add_argument("--receipt-format", choices=("csv", "markdown"),
                        default="csv",
                        help="receipt template style (default csv)")
    parser.add_argument("--math-check", action="store_true",
                        help="print only the math reconciliation and exit")
    args = parser.parse_args(argv)

    batch_size = args.rate if args.rate is not None else args.batch_size

    if args.math_check or args.format == "math-check":
        print("\n".join(math_check_lines(
            args.total, args.batches, batch_size,
            args.interval_minutes, args.checkpoint_every)))
        return 0

    try:
        start = parse_start(args.start)
        usernames = read_usernames(args.file)
        plan = build_plan(usernames, total=args.total, batches=args.batches,
                          batch_size=batch_size,
                          interval_minutes=args.interval_minutes,
                          checkpoint_every=args.checkpoint_every,
                          start=start)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    if args.format == "receipt":
        sys.stdout.write(format_receipt(plan, args.receipt_format))
    else:
        sys.stdout.write(format_schedule(plan))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Planner version: 0.1.0 (2026-12-28)
