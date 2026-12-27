# -*- coding: utf-8 -*-
"""Compute simultaneous worst-case (two-sided) extreme-bound classification for
the eight key groups and all 236 group-window cells. Needed after Gate B v1 P0-1:
a group is 'above simultaneous bounds' only if its lower bound exceeds the
national upper bound for the same window, and 'below' only if its upper bound
is below the national lower bound. The stage 2 'extreme_position' compares a
group's bounds with the national known-time share and is retained as a
one-sided reference."""
from __future__ import annotations

import csv
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent.parent.parent / "阶段3-B-职业伤害时点"
S2 = HERE.parent / "阶段2-B-职业伤害时点"
R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))

nat = {}
for k, v in R["overall"]["windows"].items():
    nat[k] = {"known_pct": v["pct_known"], "lower": v["pct_all_lower"], "upper": v["pct_all_upper"], "ci95": v["ci95_wilson"]}


def classify(gl, gh, window):
    n = nat[window]
    if gl > n["upper"]:
        return "above_simultaneous"
    if gh < n["lower"]:
        return "below_simultaneous"
    if gl > n["known_pct"]:
        return "above_known_share_only"
    if gh < n["known_pct"]:
        return "below_known_share_only"
    return "crosses_known_share"


rows = list(csv.DictReader(open(S2 / "bounds_panel.csv", encoding="utf-8-sig")))
counts = Counter()
cells = []
for r in rows:
    gl, gh = float(r["pct_all_lower"]), float(r["pct_all_upper"])
    cls = classify(gl, gh, r["window"])
    counts[cls] += 1
    cells.append({"dimension": r["dimension"], "code": r["code"], "label": r["label"], "window": r["window"],
                  "pct_all_lower": gl, "pct_all_upper": gh, "national_known_pct": nat[r["window"]]["known_pct"],
                  "national_lower": nat[r["window"]]["lower"], "national_upper": nat[r["window"]]["upper"],
                  "simultaneous_class": cls})

kg = []
row_lookup = {(r["dimension"], r["code"], r["window"]): r for r in rows}
for key, g in R["key_bounds"].items():
    gl, gh = g["pct_all_lower"], g["pct_all_upper"]
    cls = classify(gl, gh, g["window"])
    n = nat[g["window"]]
    rr = row_lookup[(g["dimension"], g["code"], g["window"])]
    kg.append({"key": key, "label": g["label"], "window": g["window"], "pct_known": g["pct_known_window"],
               "n_known_window": int(rr["n_known"]),
               "ci95": g["ci95_wilson"], "pct_all_lower": gl, "pct_all_upper": gh,
               "national_known_pct": n["known_pct"], "national_lower": n["lower"], "national_upper": n["upper"],
               "margin_lower_minus_national_upper": round(gl - n["upper"], 2),
               "simultaneous_class": cls,
               "one_sided_vs_known": "above" if gl > n["known_pct"] else ("below" if gh < n["known_pct"] else "crosses"),
               "below_simultaneous": gh < n["lower"]})

out = {
    "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "definition": {
        "above_simultaneous": "group lower bound > national upper bound in the same window",
        "below_simultaneous": "group upper bound < national lower bound in the same window",
        "above_known_share_only": "group lower > national known-time share but <= national upper bound",
        "below_known_share_only": "group upper < national known-time share but >= national lower bound",
        "crosses_known_share": "otherwise",
        "note": "Stage 2 extreme_position is retained as a one-sided reference against the national known-time share.",
    },
    "national_window_bounds": nat,
    "counts_236": dict(counts),
    "key_groups": kg,
    "cells": cells,
}
(HERE / "simultaneous_bounds_classification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("counts:", dict(counts))
for g in kg:
    print(g["key"], g["simultaneous_class"], g["pct_all_lower"], g["national_upper"], "| one-sided:", g["one_sided_vs_known"])
