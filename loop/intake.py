#!/usr/bin/env python3
"""Build a versioned, ranked arXiv reading queue using only the Python stdlib."""

import argparse
import calendar
from collections import Counter
from datetime import date, timedelta
from hashlib import sha256
import json
from pathlib import Path
import re
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

API = "https://export.arxiv.org/api/query"
ATOM = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
TOPICS = [
    ("quantum-algorithms", 'cat:quant-ph AND (abs:algorithm OR abs:complexity OR abs:query OR abs:circuit)'),
    ("error-correction", 'cat:quant-ph AND (abs:"error correction" OR abs:stabilizer OR abs:"quantum codes" OR abs:"fault tolerant")'),
    ("quantum-information", 'cat:quant-ph AND (abs:entanglement OR abs:channel OR abs:measurement OR abs:nonlocality)'),
    ("combinatorics", 'cat:math.CO'),
    ("number-theory-algebra", '(cat:math.NT OR cat:math.AC OR cat:math.RA)'),
    ("logic-optimization", '(cat:math.LO OR cat:math.OC OR cat:cs.DM)'),
]
SIGNALS = [
    (4, "author-uncertainty", r"\b(remains? open|remains? unknown|we conjecture|we ask whether|open questions?|we pose|open problems?)\b"),
    (2, "formal-objects", r"\b(graphs?|codes?|permutations?|matrices|lattices?|polynomials?|finite fields?|circuits?)\b"),
    (2, "proof-method", r"\b(lemmas?|theorems?|we prove|we show|characteri[sz](e|ation)|necessary and sufficient|tight bounds?)\b"),
    (1, "finite-witness", r"\b(counterexamples?|certificates?|enumerat(e|ion)|finite|exact|algorithm)\b"),
]
REQUEST_GAP = 3.2


class IntakeUnavailable(ValueError):
    """The upstream service did not supply a usable daily pool."""


def query_lanes(day):
    def window(start, end):
        return f"submittedDate:[{start:%Y%m%d}0000 TO {end:%Y%m%d}2359]"

    recent = window(day - timedelta(days=14), day)
    for name, expr in TOPICS:
        yield f"recent/{name}", f"({expr}) AND {recent}", 10

    # A rotating historical month per archive lane. Mixing rather than ranking all
    # years together gives overlooked papers a chance without a popularity signal.
    month_count = (day.year - 1 - 2008) * 12
    if month_count < 12:
        raise ValueError("archive sampling requires a date from 2010 onward")
    # Rotate through two quantum and two mathematics lanes each day.
    rotation = day.toordinal() % 3
    lanes = [(rotation - 1) % 3, (rotation + 1) % 3,
             3 + rotation, 3 + (rotation - 1) % 3]
    for offset, lane_index in enumerate(lanes):
        name, expr = TOPICS[lane_index]
        month_index = (day.toordinal() * 37 + offset * 53) % month_count
        year, month = 2008 + month_index // 12, 1 + month_index % 12
        older = window(date(year, month, 1), date(year, month, calendar.monthrange(year, month)[1]))
        yield f"archive/{name}", f"({expr}) AND {older}", 5


def retrieve(url, cache, offline):
    key = sha256(url.encode()).hexdigest()
    filename = cache / f"{key}.xml"
    if filename.exists():
        return ET.fromstring(filename.read_bytes())
    if offline:
        raise ValueError(f"offline cache miss for {url}")
    for attempt in range(3):
        time.sleep(REQUEST_GAP * (2 ** attempt))
        try:
            request = Request(url, headers={"User-Agent": "proofs-in-passing/1.0 (arXiv research intake)"})
            with urlopen(request, timeout=50) as response:
                payload = response.read()
            root = ET.fromstring(payload)
            if root.tag != "{http://www.w3.org/2005/Atom}feed":
                raise IntakeUnavailable("expected an arXiv Atom feed")
            for node in root.findall("a:entry", ATOM):
                if node.findtext("a:title", "", ATOM).strip().lower() == "error":
                    raise IntakeUnavailable(f"arXiv query failed: {node.findtext('a:summary', '', ATOM)}")
            atomic_write(filename, payload)
            return root
        except HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise
            after = exc.headers.get("Retry-After", "")
            if after.isdigit():
                time.sleep(int(after))
        except (URLError, TimeoutError, ET.ParseError):
            if attempt == 2:
                raise


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(data)
    Path(tmp.name).replace(path)


def entry(node):
    def value(key):
        return " ".join(node.findtext("a:" + key, "", ATOM).split())

    version = value("id").split("/abs/")[-1]
    if not re.fullmatch(r"(?:[a-z.-]+/\d{7}|\d{4}\.\d{4,5})v\d+", version):
        raise ValueError(f"unexpected arXiv identifier {version!r}")
    text = (value("title") + " " + value("summary")).lower()
    signals = {name: weight for weight, name, pattern in SIGNALS if re.search(pattern, text)}
    return {
        "id": re.sub(r"v\d+$", "", version),
        "version": version,
        "url": "https://arxiv.org/abs/" + version,
        "title": value("title"),
        "submitted": value("published")[:10],
        "updated": value("updated")[:10],
        "categories": [c.attrib["term"] for c in node.findall("a:category", ATOM)],
        "reading_signals": signals,
        "reading_priority": sum(signals.values()),
    }


def ordering(paper):
    return (-paper["reading_priority"], paper["id"])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", required=True, type=date.fromisoformat, help="Berlin run date (YYYY-MM-DD)")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--cache", required=True, type=Path, help="reusable local Atom response directory")
    parser.add_argument("--include", action="append", default=[], help="additional arXiv ID for an independently spotted lead")
    parser.add_argument("--offline", action="store_true", help="replay cached Atom feeds only")
    args = parser.parse_args(argv)
    args.cache.mkdir(parents=True, exist_ok=True)
    queries, records = [], {}
    lanes = list(query_lanes(args.date))
    if args.include:
        lanes.append(("editorial/watchlist", None, len(set(args.include))))
    for lane, expr, quota in lanes:
        params = dict(start=0, max_results=40, sortBy="submittedDate", sortOrder="descending")
        if expr:
            params["search_query"] = expr
        else:
            params["id_list"] = ",".join(sorted(set(args.include)))
            params["max_results"] = quota
        url = API + "?" + urlencode(params)
        root = retrieve(url, args.cache, args.offline)
        papers = [entry(node) for node in root.findall("a:entry", ATOM)]
        if lane == "editorial/watchlist":
            if not all(any(i in (p["id"], p["version"]) for p in papers) for i in args.include):
                raise ValueError("a requested watchlist identifier was missing")
        eligible = [p for p in papers if p["submitted"] <= args.date.isoformat()]
        selected = 0
        for p in sorted(eligible, key=ordering):
            if p["id"] in records:
                records[p["id"]]["also_found_in"].append(lane)
                continue
            if selected < quota:
                p.update(lane=lane, also_found_in=[])
                records[p["id"]] = p
                selected += 1
        queries.append({"lane": lane, "query_url": url, "feed_updated": root.findtext("a:updated", "", ATOM),
                        "returned": len(papers), "new_selections": selected})
    ranked = sorted(records.values(), key=ordering)
    if not 50 <= len(ranked) <= 100:
        raise IntakeUnavailable(f"received {len(ranked)} distinct records; inspect lane coverage before writing")
    for rank, paper in enumerate(ranked, 1):
        paper["reading_rank"] = rank
    snapshot = {
        "as_of": args.date.isoformat(),
        "basis": "Metadata signals rank paper-reading priority only. A passing keyword may concern a solved question. Claim verification and scientific importance require a separate sourced assessment.",
        "queries": queries,
        "signals": [{"weight": weight, "name": label, "pattern": expr} for weight, label, expr in SIGNALS],
        "papers": ranked,
    }
    atomic_write(args.output, (json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n").encode())
    print(f"{len(ranked)} unique papers in {args.output}")
    print(dict(Counter(p["lane"].split("/")[0] for p in ranked)))


if __name__ == "__main__":
    main()
