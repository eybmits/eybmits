"""Time focused work in one Berlin research slot. Only finished blocks count."""

import argparse
from datetime import date, datetime, timedelta, timezone
import fcntl
import json
import os

from intake import atomic_write
from open_run import BERLIN, LOOP, SLOTS, load_focus, scheduled_slot


BUDGET_SECONDS = 3600


def slot_parts(slot):
    day, _, label = slot.partition("/")
    if date.fromisoformat(day).isoformat() != day or label not in {f"{h:02}00" for h in SLOTS}:
        raise ValueError("use the slot ID printed by open_run.py, for example 2026-12-04/1400")
    return day, label


def elapsed(start, end):
    return int((datetime.fromisoformat(end) - datetime.fromisoformat(start)).total_seconds())


def update(slot, action, note):
    day, label = slot_parts(slot)
    folder = LOOP / "runs" / day
    if not folder.exists() and action == "begin":
        folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{label}-time.json"
    if not folder.exists():
        if action != "status":
            raise ValueError("no work block exists for this slot")
        print(f"Confirmed: 0 s. Remaining: {BUDGET_SECONDS} s.")
        return

    # One clock per checkout, including at a Berlin slot or date change.
    fd = os.open(folder.parent, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        ledger = json.loads(path.read_text()) if path.exists() else {"slot": slot, "blocks": [], "started": None}
        now = datetime.now(timezone.utc).replace(microsecond=0)
        stamp = now.isoformat()
        used = sum(elapsed(b["start"], b["end"]) for b in ledger["blocks"])
        start = ledger["started"]
        if action == "begin":
            local = now.astimezone(BERLIN)
            if local.date() != date.fromisoformat(day) or scheduled_slot(local) != (local.date(), label):
                raise ValueError("begin work in the current scheduled slot")
            if (folder / f"{label}.md").exists() or used >= BUDGET_SECONDS:
                raise ValueError("this slot is already complete or its time budget is spent")
            if start:
                raise ValueError("block already open; use status, or discard an interrupted block")
            for other in folder.parent.glob("????-??-??/*-time.json"):
                if other != path and json.loads(other.read_text()).get("started"):
                    raise ValueError(f"another block is open in {other}; stop it or discard an interrupted block")
            if ledger["blocks"] and elapsed(ledger["blocks"][-1]["end"], stamp) < 0:
                raise ValueError("clock precedes the last confirmed block")
            focus = load_focus(local.date())
            if (not focus or focus[1]["status"] not in ("active", "review")
                    or ledger.get("problem", focus[0].stem) != focus[0].stem):
                raise ValueError("a block must belong to the same admitted problem in PROVE or REVIEW")
            ledger.update(problem=focus[0].stem, started=stamp)
        elif action in ("stop", "discard"):
            if not start or not note or not note.strip():
                raise ValueError("an open block and a note describing the work or interruption are required")
            if action == "stop":
                seconds = elapsed(start, stamp)
                if seconds < 0:
                    raise ValueError("clock moved backwards; discard this uncertain block")
                ledger["blocks"].append({"start": start, "end": stamp, "evidence": note.strip()})
                used += seconds
            else:
                ledger.setdefault("discarded", []).append({"start": start, "observed": stamp, "reason": note.strip()})
            ledger["started"] = None
        if action not in ("status", "check"):
            atomic_write(path, (json.dumps(ledger, indent=2, ensure_ascii=False) + "\n").encode())
        remaining = max(0, BUDGET_SECONDS - used)
        print(f"Confirmed: {used} s. Remaining: {remaining} s.")
        if used > BUDGET_SECONDS:
            print(f"Over budget: {used - BUDGET_SECONDS} s.")
        if ledger["started"]:
            deadline = datetime.fromisoformat(ledger["started"]) + timedelta(seconds=remaining)
            print(f"Open block since {ledger['started']}. End focused work by {deadline.isoformat()} "
                  f"({max(0, int((deadline - now).total_seconds()))} s from now).")
        if action == "check" and (remaining or ledger["started"]):
            raise ValueError("the hour is incomplete; continue the work or document a verified result or interruption")
    finally:
        os.close(fd)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slot", metavar="YYYY-MM-DD/HHMM")
    parser.add_argument("action", choices=("status", "begin", "stop", "discard", "check"))
    parser.add_argument("note", nargs="?", help="work evidence for stop; interruption reason for discard")
    args = parser.parse_args()
    try:
        update(args.slot, args.action, args.note)
    except ValueError as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
