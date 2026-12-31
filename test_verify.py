#!/usr/bin/env python3
"""Boundary tests for verify.py, with particular attention to midnight."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

import verify


class VerdictBoundaryTests(unittest.TestCase):
    def test_one_microsecond_before_beijing_midnight_waits(self):
        now = datetime(2026, 12, 31, 23, 59, 59, 999999, tzinfo=verify.BEIJING)
        self.assertEqual(verify.verdict(now), (1, "WAIT"))

    def test_one_second_before_beijing_midnight_waits(self):
        now = datetime(2026, 12, 31, 23, 59, 59, tzinfo=verify.BEIJING)
        self.assertEqual(verify.verdict(now), (1, "WAIT"))

    def test_exact_beijing_midnight_passes(self):
        now = datetime(2027, 1, 1, 0, 0, 0, tzinfo=verify.BEIJING)
        self.assertEqual(verify.verdict(now), (0, "PASS The universe agrees with us."))

    def test_one_microsecond_after_beijing_midnight_passes(self):
        now = datetime(2027, 1, 1, 0, 0, 0, 1, tzinfo=verify.BEIJING)
        self.assertEqual(verify.verdict(now), (0, "PASS The universe agrees with us."))

    def test_utc_boundary_is_sixteen_hundred_hours(self):
        before = datetime(2026, 12, 31, 15, 59, 59, 999999, tzinfo=timezone.utc)
        at = datetime(2026, 12, 31, 16, 0, 0, tzinfo=timezone.utc)
        self.assertEqual(verify.verdict(before), (1, "WAIT"))
        self.assertEqual(verify.verdict(at), (0, "PASS The universe agrees with us."))

    def test_other_offsets_are_converted_not_trusted(self):
        # 02:00 on 1 January in UTC+14 is still 12:00 UTC on 31 December.
        far_east = datetime(2027, 1, 1, 2, 0, 0, tzinfo=timezone(timedelta(hours=14)))
        # 04:00 on 31 December in UTC-12 is already 16:00 UTC: midnight in Beijing.
        far_west = datetime(
            2026, 12, 31, 4, 0, 0, tzinfo=timezone(timedelta(hours=-12))
        )
        self.assertEqual(verify.verdict(far_east), (1, "WAIT"))
        self.assertEqual(verify.verdict(far_west), (0, "PASS The universe agrees with us."))

    def test_far_future_still_passes(self):
        now = datetime(2030, 6, 15, 12, 0, 0, tzinfo=timezone.utc)
        self.assertEqual(verify.verdict(now), (0, "PASS The universe agrees with us."))

    def test_naive_datetime_is_rejected(self):
        with self.assertRaises(ValueError):
            verify.verdict(datetime(2027, 1, 1, 0, 0, 0))


class ParsingTests(unittest.TestCase):
    def test_naive_timestamp_is_beijing_time(self):
        parsed = verify.parse_instant("2027-01-01T00:00:00")
        self.assertEqual(parsed.utcoffset(), timedelta(hours=8))
        self.assertEqual(parsed, verify.TARGET)

    def test_z_suffix_is_utc(self):
        parsed = verify.parse_instant("2026-12-31T16:00:00Z")
        self.assertEqual(parsed.utcoffset(), timedelta(0))
        self.assertEqual(verify.verdict(parsed), (0, "PASS The universe agrees with us."))

    def test_whitespace_and_lowercase_z_are_tolerated(self):
        parsed = verify.parse_instant("  2026-12-31T15:59:59.999999z  ")
        self.assertEqual(verify.verdict(parsed), (1, "WAIT"))

    def test_invalid_timestamp_raises(self):
        with self.assertRaises(ValueError):
            verify.parse_instant("the day after tomorrow")


class CommandLineTests(unittest.TestCase):
    def run_main(self, argv):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = verify.main(argv)
        return code, stdout.getvalue(), stderr.getvalue()

    def test_live_clock_before_midnight_waits(self):
        before = datetime(2026, 12, 31, 23, 59, 59, 999999, tzinfo=verify.BEIJING)
        with patch.object(verify, "beijing_now", return_value=before):
            code, out, err = self.run_main([])
        self.assertEqual((code, out, err), (1, "WAIT\n", ""))

    def test_live_clock_at_midnight_passes(self):
        with patch.object(verify, "beijing_now", return_value=verify.TARGET):
            code, out, err = self.run_main([])
        self.assertEqual((code, out, err), (0, "PASS The universe agrees with us.\n", ""))

    def test_now_flag_before_midnight(self):
        code, out, err = self.run_main(["--now", "2026-12-31T23:59:59+08:00"])
        self.assertEqual((code, out, err), (1, "WAIT\n", ""))

    def test_now_flag_at_midnight(self):
        code, out, err = self.run_main(["--now", "2026-12-31T16:00:00Z"])
        self.assertEqual((code, out, err), (0, "PASS The universe agrees with us.\n", ""))

    def test_now_flag_naive_is_beijing(self):
        code, out, err = self.run_main(["--now", "2027-01-01T00:00:00"])
        self.assertEqual((code, out, err), (0, "PASS The universe agrees with us.\n", ""))

    def test_invalid_now_flag_is_a_usage_error(self):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            with self.assertRaises(SystemExit) as caught:
                verify.main(["--now", "not-a-date"])
        self.assertEqual(caught.exception.code, 2)
        self.assertEqual(stdout.getvalue(), "")
        self.assertIn("invalid --now value", stderr.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
