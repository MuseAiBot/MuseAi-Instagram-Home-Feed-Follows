#!/usr/bin/env python3
"""Tests for planner.py. Placeholder usernames only (user001, ...)."""

import os
import sys
import unittest
from datetime import datetime, timezone

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import planner

START = datetime(2026, 12, 28, 9, 0, tzinfo=timezone.utc)


def users(count):
    return [f"user{i:03d}" for i in range(1, count + 1)]


def default_plan(count=125, **overrides):
    kwargs = dict(start=START)
    kwargs.update(overrides)
    return planner.build_plan(users(count), **kwargs)


class TestExactReconciliation(unittest.TestCase):
    """Git-FED's numbers: 100 today, 50 interval, 25 batches of 5,
    5 people followed per 5 minutes."""

    def test_defaults_are_git_fed_numbers(self):
        self.assertEqual(planner.DEFAULT_TOTAL, 100)
        self.assertEqual(planner.DEFAULT_BATCHES, 25)
        self.assertEqual(planner.DEFAULT_BATCH_SIZE, 5)
        self.assertEqual(planner.DEFAULT_INTERVAL_MINUTES, 5)
        self.assertEqual(planner.DEFAULT_CHECKPOINT_EVERY, 50)

    def test_25_batches_of_5_is_125_candidates_checked(self):
        plan = default_plan(125)
        self.assertEqual(plan.candidate_capacity, 125)
        self.assertEqual(plan.candidates_checked, 125)
        self.assertEqual(len(plan.batches), 25)
        for batch in plan.batches:
            self.assertEqual(len(batch.usernames), 5)

    def test_follow_cap_100_and_extra_25_held_not_followed(self):
        plan = default_plan(125)
        self.assertEqual(plan.followed_count, 100)
        self.assertEqual(plan.held_count, 25)
        self.assertEqual(plan.deferred_count, 0)
        self.assertEqual(plan.not_followed_today, 25)
        # First 20 batches carry the follows; last 5 are the held pool.
        self.assertEqual(plan.follow_batches, 20)
        for batch in plan.batches[:20]:
            self.assertEqual(len(batch.follow), 5)
            self.assertEqual(batch.held, [])
        for batch in plan.batches[20:]:
            self.assertEqual(batch.follow, [])
            self.assertEqual(len(batch.held), 5)

    def test_checkpoints_at_50_and_100(self):
        plan = default_plan(125)
        self.assertEqual(plan.checkpoint_points, [50, 100])
        marked = {b.number: b.checkpoints for b in plan.batches if b.checkpoints}
        self.assertEqual(marked, {10: [50], 20: [100]})
        self.assertEqual(plan.batches[9].cumulative_followed, 50)
        self.assertEqual(plan.batches[19].cumulative_followed, 100)

    def test_pacing_5_per_5_minutes_is_100_minutes(self):
        plan = default_plan(125)
        self.assertEqual(plan.pacing_minutes, 100)
        self.assertEqual(plan.batches[0].offset_minutes, 0)
        self.assertEqual(plan.batches[19].offset_minutes, 95)
        # Batch 20's window ends 100 minutes after the start.
        delta = plan.batches[19].window_end - START
        self.assertEqual(delta.total_seconds(), 100 * 60)

    def test_math_check_wording_never_equates_25x5_with_100_follows(self):
        text = "\n".join(planner.math_check_lines())
        self.assertIn("25 batches of 5 = 125 candidates checked", text)
        self.assertIn("at most 100 new people followed today", text)
        self.assertIn("extra 25 candidates", text)
        self.assertIn("NOT followed today", text)
        self.assertIn("at 50, 100", text)
        self.assertIn("5 follows per 5 minutes = 100 minutes", text)
        self.assertNotIn("25 batches of 5 = 100", text)
        self.assertNotIn("25 x 5 = 100 follows", text)


class TestCapAndDeferred(unittest.TestCase):
    def test_cap_wins_when_list_longer_than_pool(self):
        plan = default_plan(200)
        self.assertEqual(plan.candidates_checked, 125)
        self.assertEqual(plan.followed_count, 100)
        self.assertEqual(plan.held_count, 25)
        self.assertEqual(plan.deferred_count, 75)
        self.assertEqual(plan.not_followed_today, 100)

    def test_deferred_count_beyond_pool(self):
        plan = default_plan(150)
        self.assertEqual(plan.deferred_count, 25)
        self.assertEqual(plan.held_count, 25)
        self.assertEqual(plan.followed_count, 100)

    def test_short_list_follows_everyone_checked(self):
        plan = default_plan(30)
        self.assertEqual(plan.candidates_checked, 30)
        self.assertEqual(plan.followed_count, 30)
        self.assertEqual(plan.held_count, 0)
        self.assertEqual(plan.deferred_count, 0)
        self.assertEqual(len(plan.batches), 6)
        self.assertEqual(plan.checkpoint_points, [])

    def test_list_between_cap_and_pool(self):
        plan = default_plan(110)
        self.assertEqual(plan.followed_count, 100)
        self.assertEqual(plan.held_count, 10)
        self.assertEqual(plan.deferred_count, 0)
        self.assertEqual(plan.checkpoint_points, [50, 100])

    def test_cap_cutting_through_a_batch(self):
        plan = default_plan(125, total=102)
        self.assertEqual(plan.followed_count, 102)
        self.assertEqual(plan.held_count, 23)
        batch21 = plan.batches[20]
        self.assertEqual(len(batch21.follow), 2)
        self.assertEqual(len(batch21.held), 3)

    def test_empty_list(self):
        plan = planner.build_plan([], start=START)
        self.assertEqual(plan.input_count, 0)
        self.assertEqual(plan.candidates_checked, 0)
        self.assertEqual(plan.followed_count, 0)
        self.assertEqual(plan.held_count, 0)
        self.assertEqual(plan.deferred_count, 0)
        self.assertEqual(plan.batches, [])
        self.assertEqual(plan.checkpoint_points, [])
        self.assertEqual(plan.pacing_minutes, 0)
        self.assertIn("No usernames supplied", planner.format_schedule(plan))


class TestAlternativeConfigs(unittest.TestCase):
    def test_25_by_4_config(self):
        plan = default_plan(125, batch_size=4)
        self.assertEqual(plan.candidate_capacity, 100)
        self.assertEqual(plan.candidates_checked, 100)
        self.assertEqual(plan.followed_count, 100)
        self.assertEqual(plan.held_count, 0)
        self.assertEqual(plan.deferred_count, 25)
        self.assertEqual(plan.checkpoint_points, [50, 100])
        self.assertEqual(len(plan.batches), 25)

    def test_total_125_config(self):
        plan = default_plan(125, total=125)
        self.assertEqual(plan.candidate_capacity, 125)
        self.assertEqual(plan.followed_count, 125)
        self.assertEqual(plan.held_count, 0)
        self.assertEqual(plan.deferred_count, 0)
        self.assertEqual(plan.checkpoint_points, [50, 100])
        self.assertEqual(plan.follow_batches, 25)
        self.assertEqual(plan.pacing_minutes, 125)

    def test_batch_count_and_interval_configurable(self):
        plan = default_plan(40, total=40, batches=10, batch_size=4,
                            interval_minutes=10, checkpoint_every=20)
        self.assertEqual(plan.candidate_capacity, 40)
        self.assertEqual(plan.followed_count, 40)
        self.assertEqual(plan.checkpoint_points, [20, 40])
        self.assertEqual(plan.pacing_minutes, 100)
        self.assertEqual(plan.batches[1].offset_minutes, 10)

    def test_invalid_config_rejected(self):
        for kwargs in (dict(total=0), dict(batches=0), dict(batch_size=0),
                       dict(interval_minutes=0), dict(checkpoint_every=0)):
            with self.assertRaises(ValueError):
                default_plan(10, **kwargs)


class TestDedupe(unittest.TestCase):
    def test_dedupe_preserving_order(self):
        lines = ["user003", "user001", "user003", "@user002",
                 "user001", "", "  user004  ", "# a comment", "@user002"]
        self.assertEqual(planner.dedupe_usernames(lines),
                         ["user003", "user001", "user002", "user004"])

    def test_dedupe_case_insensitive_keeps_first_spelling(self):
        self.assertEqual(
            planner.dedupe_usernames(["User001", "user001", "USER002"]),
            ["User001", "USER002"])


class TestReceiptAndScheduleOutput(unittest.TestCase):
    def test_receipt_csv_template(self):
        plan = default_plan(125)
        text = planner.format_receipt(plan, "csv")
        lines = text.strip().splitlines()
        self.assertEqual(lines[0], "date,batch,username,result,notes")
        self.assertEqual(len(lines), 1 + 125)
        # Follow rows: result left blank to fill in.
        self.assertIn("2026-12-28,1,user001,,", lines[1])
        for option in ("followed", "requested", "skipped", "blocked"):
            self.assertIn(option, lines[1])
        # Held rows: pre-marked skipped, not followed today.
        self.assertTrue(any(",skipped," in line and "not followed today" in line
                            for line in lines))

    def test_receipt_markdown_template(self):
        plan = default_plan(10)
        text = planner.format_receipt(plan, "markdown")
        lines = text.strip().splitlines()
        self.assertEqual(lines[0], "| date | batch | username | result | notes |")
        self.assertEqual(len(lines), 2 + 10)
        self.assertIn("@user001", lines[2])

    def test_schedule_output_markers(self):
        plan = default_plan(125)
        text = planner.format_schedule(plan)
        self.assertIn("Batch 01", text)
        self.assertIn("Batch 25", text)
        self.assertIn("CHECKPOINT 50", text)
        self.assertIn("CHECKPOINT 100", text)
        self.assertIn("scheduled to follow today: 100", text)
        self.assertIn("held/skipped in pool (not followed today): 25", text)
        self.assertIn("follow pacing: 100 minutes", text)
        self.assertNotIn("25 batches of 5 = 100", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
