#!/usr/bin/env python3
"""Validate monthly Betty's table data and generate a local-only append candidate."""
import argparse
from datetime import date, datetime
from zoneinfo import ZoneInfo
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

KEYS = ("k", "p", "c", "f")
MEALS = {"早餐", "午餐", "晚餐", "加餐"}

def fail(message):
    raise ValueError(message)

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), parse_constant=lambda x: fail("Invalid JSON number: " + x))

def norm(s):
    return "".join(unicodedata.normalize("NFKC", s).lower().split())

def packet(p, month, today):
    if not isinstance(p, dict) or p.get("schema") != "daily-fuel.meal.v1":
        fail("Invalid schema")
    if not isinstance(p.get("import_id"), str) or not re.fullmatch(r"[a-zA-Z0-9_-]{8,100}", p["import_id"]):
        fail("Invalid import_id")
    d = p.get("date")
    if not isinstance(d, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
        fail("Invalid date")
    parsed = date.fromisoformat(d)
    if d[:7] != month or parsed > today or parsed < date(2000, 1, 1):
        fail("Date outside allowed range or month")
    if p.get("meal") not in MEALS:
        fail("Invalid meal")
    items = p.get("items")
    if not isinstance(items, list) or not 1 <= len(items) <= 30:
        fail("Invalid item count")
    for i in items:
        if not isinstance(i, dict) or not isinstance(i.get("name"), str) or not i["name"].strip():
            fail("Invalid item name")
        if any(type(i.get(k)) not in (int, float) or not (0 <= i[k] <= 100000) or not math.isfinite(i[k]) for k in KEYS):
            fail("Unknown or invalid nutrients")
        for k in ("portion", "note"):
            if k in i and not isinstance(i[k], str):
                fail("Invalid item description")
    return p

def signature(p):
    # Matches the clients' approximate numeric signature to one decimal.
    def rounded(n):
        return math.floor(n * 10 + 0.5) / 10
    return (p["date"], p["meal"], tuple(sorted((norm(i["name"]), *(rounded(i[k]) for k in KEYS)) for i in p["items"])))

def monthly(data, month, today):
    if not isinstance(data, list) or len(data) > 10000:
        fail("Expected monthly JSON array (max 10000 packets)")
    ids = set()
    for p in data:
        packet(p, month, today)
        if p["import_id"] in ids:
            fail("Repeated ID in existing month: " + p["import_id"])
        ids.add(p["import_id"])
    return data

def candidate(data, new, confirmed_distinct=False):
    for old in data:
        if old["import_id"] == new["import_id"]:
            fail("Same import_id already present; review original, do not append")
        if signature(old) == signature(new):
            fail("Exact meal signature already present; do not append")
        if old["date"] == new["date"] and old["meal"] == new["meal"]:
            names = {norm(i["name"]) for i in old["items"]}
            if names.intersection(norm(i["name"]) for i in new["items"]) and not confirmed_distinct:
                fail("Possible overlap; review whether supplemental, correction or separate portion")
    if len(data) >= 10000:
        fail("Monthly packet limit reached")
    return data + [new]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for op in ("validate", "append"):
        p = sub.add_parser(op)
        p.add_argument("current")
        p.add_argument("--month", required=True)
        p.add_argument("--timezone", default="Asia/Shanghai")
        if op == "append":
            p.add_argument("new")
            p.add_argument("--out", required=True)
            p.add_argument("--confirmed-distinct", action="store_true")
    a = parser.parse_args()
    try:
        if not re.fullmatch(r"\d{4}-\d{2}", a.month):
            fail("Invalid month")
        date.fromisoformat(a.month + "-01")
        today = datetime.now(ZoneInfo(a.timezone)).date()
        data = monthly(read(a.current), a.month, today)
        if a.action == "append":
            new = packet(read(a.new), a.month, today)
            result = candidate(data, new, a.confirmed_distinct)
            # Create only a new candidate; never replace original or existing output.
            with Path(a.out).open("x", encoding="utf-8") as f:
                json.dump(result, f, ensure_ascii=False, indent=2, allow_nan=False)
                f.write("\n")
            print(f"Candidate ready: {len(result)} packets, local only")
        else:
            print(f"Valid: {len(data)} packets")
    except (ValueError, OSError, TypeError, KeyError) as exc:
        print(f"Stopped: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
