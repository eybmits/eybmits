"""Prepare the current Berlin research slot. Run from a clean branch checkout."""

import argparse
from datetime import datetime, timedelta
from pathlib import Path
import subprocess
import sys
from zoneinfo import ZoneInfo


BERLIN = ZoneInfo("Europe/Berlin")
SLOTS = (8, 14, 20)
LOOP = Path(__file__).resolve().parent


def scheduled_slot(now):
    day = now.date()
    for hour in reversed(SLOTS):
        if hour <= now.hour:
            return day, f"{hour:02}00"
    return day - timedelta(days=1), "2000"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True, help="directory outside the checkout")
    parser.add_argument("--at", type=datetime.fromisoformat, help="replay an ISO timestamp with UTC offset")
    args = parser.parse_args()
    now = args.at or datetime.now(BERLIN)
    if now.utcoffset() is None:
        parser.error("--at requires an offset")
    day, slot = scheduled_slot(now.astimezone(BERLIN))
    folder = LOOP / "runs" / day.isoformat()
    record = folder / f"{slot}.md"
    if record.exists():
        print(f"Completed slot: {record}")
        return

    pool = folder / "candidates.json"
    if not pool.exists():
        subprocess.run(
            [sys.executable, str(LOOP / "intake.py"), "--date", day.isoformat(),
             "--cache", str(args.cache / day.isoformat()), "--output", str(pool)],
            check=True,
        )
    print(f"Candidate pool: {pool}")
    print(f"Review or prepare shortlist: {folder / 'shortlist.json'}")
    print(f"Write the final slot record once the research pass is finished: {record}")


if __name__ == "__main__":
    main()
