"""Prepare the current Berlin research slot. Run from a clean branch checkout."""

import argparse
from datetime import date, datetime, timedelta
from http.client import IncompleteRead
import json
from pathlib import Path
import sys
from urllib.error import URLError
from urllib.parse import urlsplit
from xml.etree.ElementTree import ParseError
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


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def web_url(value):
    if not nonblank(value) or any(c.isspace() for c in value):
        return False
    parsed = urlsplit(value)
    return parsed.scheme in ("https", "http") and bool(parsed.hostname)


def validate_focus(data):
    for field in ("question", "source_location", "baseline", "consequence", "first_milestone",
                  "independent_assessment", "checkpoint", "next_step"):
        if not nonblank(data.get(field)):
            raise ValueError(f"{field} must be a nonblank string")
    if not web_url(data.get("passage")):
        raise ValueError("passage must be a source URL")
    checked = data.get("checked_on")
    try:
        valid_date = nonblank(checked) and date.fromisoformat(checked).isoformat() == checked
    except ValueError:
        valid_date = False
    if not valid_date:
        raise ValueError("checked_on must be an ISO date (YYYY-MM-DD)")
    searches = data.get("searches")
    if not isinstance(searches, list) or not searches or not all(nonblank(s) for s in searches):
        raise ValueError("searches must list the searches actually conducted")
    related = data.get("related_work")
    if not isinstance(related, list) or not related:
        raise ValueError("related_work must include at least one source with a finding")
    for item in related:
        if not isinstance(item, dict) or not web_url(item.get("url")) or not nonblank(item.get("finding")):
            raise ValueError("each related_work entry needs a source URL and a nonblank finding")


def load_focus(day, *, park_previous=False):
    focus = None
    older = []
    for path in sorted((LOOP / "problems").glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or data.get("status") not in ("active", "review", "parked", "closed"):
                raise ValueError("expected an object with status active, review, parked, or closed")
            live = data["status"] in ("active", "review")
            if live:
                validate_focus(data)
            # Legacy active records predate the separate admission date.
            stamp = data.get("selected_on", data.get("checked_on") if live else None)
            if stamp is None:
                continue
            if not nonblank(stamp) or date.fromisoformat(stamp).isoformat() != stamp:
                raise ValueError("selected_on must be an ISO date (YYYY-MM-DD)")
            selected = date.fromisoformat(stamp)
            if selected < day and live:
                older.append((path, data, stamp))
            if selected != day:
                continue
        except (ValueError, OSError) as exc:
            raise ValueError(f"{path}: {exc}") from exc
        if focus is not None:
            raise ValueError(f"multiple selections for {day}: {focus[0]} and {path}")
        focus = path, data
    if park_previous and older:
        from intake import atomic_write

        for path, data, stamp in older:
            data.update(selected_on=stamp, parked_from=data["status"], status="parked",
                        park_reason="The Berlin research day ended.")
            atomic_write(path, (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())
            print(f"Parked previous selection from {stamp}: {path}")
    return focus


def show_route(focus):
    if focus is None:
        print("Route: DISCOVER")
        return
    path, data = focus
    if data["status"] in ("parked", "closed"):
        print(f"Route: DONE\nToday's selection is {data['status']}: {path}")
        return
    print("Route:", "PROVE" if data["status"] == "active" else "REVIEW")
    print(f"Focus record: {path}")
    print(f"Checkpoint: {data['checkpoint']}")
    print(f"Next step: {data['next_step']}")


def earlier_pool(day):
    for path in sorted((LOOP / "runs").glob("????-??-??/candidates.json"), reverse=True):
        try:
            snapshot_day = date.fromisoformat(path.parent.name)
        except ValueError:
            continue
        if snapshot_day < day and path.is_file():
            return path
    return None


def refresh_pool(day, pool, cache):
    from intake import IntakeUnavailable, main as collect

    try:
        collect(["--date", day.isoformat(), "--cache", str(cache / day.isoformat()), "--output", str(pool)])
    except (IntakeUnavailable, URLError, TimeoutError, ConnectionError, IncompleteRead, ParseError) as exc:
        print(f"arXiv intake unavailable: {exc}", file=sys.stderr)
        return False
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, help="directory outside the checkout")
    parser.add_argument("--at", type=datetime.fromisoformat, help="replay an ISO timestamp with UTC offset")
    parser.add_argument("--check-focus", action="store_true", help="validate focus records and print the route only")
    args = parser.parse_args()
    now = args.at or datetime.now(BERLIN)
    if now.utcoffset() is None:
        parser.error("--at requires an offset")
    local = now.astimezone(BERLIN)
    if args.check_focus:
        show_route(load_focus(local.date()))
        return
    if args.cache is None:
        parser.error("--cache is required to open a slot")
    day, slot = scheduled_slot(local)
    if day != local.date():
        print(f"Next research slot: {local.date()}/0800 Europe/Berlin")
        return
    folder = LOOP / "runs" / day.isoformat()
    record = folder / f"{slot}.md"
    if record.exists():
        print(f"Completed slot: {record}")
        return

    focus = load_focus(day, park_previous=args.at is None)
    show_route(focus)
    if focus and focus[1]["status"] in ("parked", "closed"):
        return
    pool = folder / "candidates.json"
    if not pool.exists() and not refresh_pool(day, pool, args.cache):
        pool = earlier_pool(day)
        if pool is not None:
            print(f"Using earlier candidate pool from {pool.parent.name}.", file=sys.stderr)
        elif focus is None:
            print("No cached pool. Continue discovery from original conjectures and published problem lists.")
    if pool is not None:
        print(f"Candidate pool: {pool}")
    if focus is None:
        print(f"Review or prepare shortlist: {folder / 'shortlist.json'}")
    else:
        print(f"Focused work budget: 60 minutes. Inspect with: python3 -B loop/proof_time.py {day}/{slot} status")
    print(f"Write the final slot record once the research pass is finished: {record}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        sys.exit(str(exc))
