#!/usr/bin/env python3
"""Check whether Beijing has reached New Year's Day 2027.

Before 2027-01-01 00:00:00 UTC+8 the verdict is WAIT (exit status 1).
At or after that instant it is PASS The universe agrees with us. (exit 0).

That is the entire backend. It has no dependencies, no telemetry, and no
patience for rounding midnight down.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
from typing import Optional, Sequence, Tuple

BEIJING = timezone(timedelta(hours=8), name="Beijing (UTC+8)")
TARGET = datetime(2027, 1, 1, 0, 0, 0, tzinfo=BEIJING)
WAIT_LINE = "WAIT"
PASS_LINE = "PASS The universe agrees with us."
WAIT_EXIT = 1
PASS_EXIT = 0


def beijing_now() -> datetime:
    """Return the current instant as a timezone-aware Beijing datetime."""
    return datetime.now(timezone.utc).astimezone(BEIJING)


def verdict(now: datetime) -> Tuple[int, str]:
    """Return ``(exit_status, line)`` for a timezone-aware instant.

    Midnight is inclusive: the exact instant 2027-01-01T00:00:00+08:00 has
    already passed from WAIT to PASS. One microsecond earlier has not.
    """
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("now must be timezone-aware")
    if now.astimezone(BEIJING) >= TARGET:
        return PASS_EXIT, PASS_LINE
    return WAIT_EXIT, WAIT_LINE


def parse_instant(text: str) -> datetime:
    """Parse an ISO-8601 instant.

    A trailing ``Z`` is accepted. Timestamps without an offset are interpreted
    as Beijing time, since Beijing time is the subject of this program.
    """
    value = text.strip()
    if value.endswith(("Z", "z")):
        value = value[:-1] + "+00:00"
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        parsed = parsed.replace(tzinfo=BEIJING)
    return parsed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="verify.py",
        description="Verify whether Beijing has reached New Year's Day 2027.",
    )
    parser.add_argument(
        "--now",
        metavar="ISO-8601",
        help=(
            "evaluate at this instant instead of the current clock; "
            "timestamps without an offset are interpreted as Beijing time"
        ),
    )
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        now = parse_instant(args.now) if args.now is not None else beijing_now()
    except ValueError as exc:
        build_parser().error(f"invalid --now value: {exc}")
    code, line = verdict(now)
    print(line)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
