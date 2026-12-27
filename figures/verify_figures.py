# -*- coding: utf-8 -*-
"""Verify figure files, DPI, source CSV consistency with stage 2 results, and
manuscript caption/source references."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
STAGE3 = HERE.parent
PIPE = STAGE3.parent
S2 = PIPE / "阶段2-B-职业伤害时点"
R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
SIM = json.loads((STAGE3 / "simultaneous_bounds_classification.json").read_text(encoding="utf-8"))
SIMK = {g["key"]: g for g in SIM["key_groups"]}
FS = json.loads((HERE / "figure_sources.json").read_text(encoding="utf-8"))
MS = (STAGE3 / "Manuscript_en_v2_BMCPH.md").read_text(encoding="utf-8")

checks = []
fails = []


def ck(cond, cid, detail=""):
    checks.append({"id": cid, "pass": bool(cond), "detail": "" if cond else detail})
    if not cond:
        fails.append(f"[{cid}] {detail}")


def csv_rows(name):
    with open(HERE / name, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def csv_rows_from_path(p):
    with open(p, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


for i in (1, 2, 3):
    for ext in ("png", "tif"):
        p = HERE / f"Figure{i}.{ext}"
        ck(p.exists() and p.stat().st_size > 50000, f"F{i}_{ext}_exists", str(p))
        if p.exists():
            with Image.open(p) as im:
                dpi = im.info.get("dpi", (0, 0))
                ck(abs(float(dpi[0]) - 600) < 1 and abs(float(dpi[1]) - 600) < 1, f"F{i}_{ext}_dpi600", str(dpi))
                ck(im.mode in ("RGB", "RGBA"), f"F{i}_{ext}_mode", im.mode)
                w, h = im.size
                ck(w >= 1800 and h >= 1800, f"F{i}_{ext}_size", f"{w}x{h}")
                if ext == "tif":
                    ck(im.info.get("compression") == "tiff_lzw", f"F{i}_tif_lzw", str(im.info.get("compression")))
    ck((HERE / f"Figure{i}_source.csv").exists(), f"F{i}_source_exists")
    ck(f"Source data: Figure{i}_source.csv" in FS["captions"][f"Figure{i}"], f"F{i}_caption_source_ref")


def norm_cap(s):
    return re.sub(r"\s+", " ", s.replace("**", "").replace("`", "").replace("*", "")).strip()


MS_NORM = norm_cap(MS)
for i in (1, 2, 3):
    cap = FS["captions"][f"Figure{i}"]
    short = norm_cap(cap.split("Source data:")[0])
    ck(short[:110] in MS_NORM, f"F{i}_caption_in_ms", short[:110])

# Figure 1 source vs results
rows1 = csv_rows("Figure1_source.csv")
ck(len(rows1) == 10, "F1_rows10", str(len(rows1)))
bins = R["overall"]["bins"]
for r, b in zip(rows1[:6], bins):
    ck(r["key"] == b["id"], f"F1_bin_key_{b['id']}")
    ck(int(r["n_or_value"]) == int(b["n"]), f"F1_bin_n_{b['id']}")
    ck(abs(float(r["pct_known"]) - float(b["pct_known"])) < 1e-9, f"F1_bin_pct_{b['id']}")
    ck(abs(float(r["ci_low"]) - float(b["ci95_wilson"][0])) < 1e-9, f"F1_bin_lo_{b['id']}")
    ck(abs(float(r["pct_all_lower"]) - float(b["pct_all_lower"])) < 1e-9, f"F1_bin_alllo_{b['id']}")
    ck(abs(float(r["pct_all_upper"]) - float(b["pct_all_upper"])) < 1e-9, f"F1_bin_allhi_{b['id']}")
wins = R["overall"]["windows"]
for r, k in zip(rows1[6:], ["night_0000_0759", "daytime_0800_1559", "evening_1600_2359", "late_evening_2000_2359"]):
    w = wins[k]
    ck(r["key"] == k, f"F1_win_key_{k}")
    ck(abs(float(r["pct_known"]) - float(w["pct_known"])) < 1e-9, f"F1_win_pct_{k}")
    ck(abs(float(r["pct_all_lower"]) - float(w["pct_all_lower"])) < 1e-9, f"F1_win_lo_{k}")
    ck(abs(float(r["pct_all_upper"]) - float(w["pct_all_upper"])) < 1e-9, f"F1_win_hi_{k}")

# Figure 2 source vs results/panels
rows2 = csv_rows("Figure2_source.csv")
ck(len(rows2) == 12 + 7 + 9 + 12 * 2, "F2_rows52", str(len(rows2)))
annual = {r["group"]: r for r in rows2 if r["panel"] == "A_annual_missing"}
for y in range(2011, 2023):
    r = annual[str(y)]
    ap = {x["year"]: x for x in csv_rows_from_path(S2 / "annual_year_panel.csv")}[str(y)]
    ck(abs(float(r["value_pct"]) - float(ap["missing_pct"])) < 1e-9, f"F2_annual_{y}")
ev = [r for r in rows2 if r["panel"] == "B_event_missing"]
ck(len(ev) == 7, "F2_event_rows")
for r in ev:
    src = {x["label"]: x for x in csv_rows_from_path(S2 / "event_time_panel.csv")}[r["group"]]
    ck(abs(float(r["value_pct"]) - float(src["missing_pct"])) < 1e-9, f"F2_event_{r['group']}")
sv = [r for r in rows2 if r["panel"] == "C_source_missing"]
ck(len(sv) == 9, "F2_source_rows")
for r in sv:
    src = {x["label"]: x for x in csv_rows_from_path(S2 / "source_time_panel.csv")}[r["group"]]
    ck(abs(float(r["value_pct"]) - float(src["missing_pct"])) < 1e-9, f"F2_source_{r['group']}")
ind = [r for r in rows2 if r["panel"] == "D_industry_coverage"]
occ = [r for r in rows2 if r["panel"] == "D_occupation_coverage"]
yc = {x["year"]: x for x in csv_rows_from_path(S2 / "year_coverage_panel.csv")}
ck(len(ind) == 12 and len(occ) == 12, "F2_cov_rows")
for r in ind:
    ck(abs(float(r["value_pct"]) - float(yc[r["group"]]["industry_coverage_pct"])) < 1e-9, f"F2_indcov_{r['group']}")
for r in occ:
    ck(abs(float(r["value_pct"]) - float(yc[r["group"]]["occupation_coverage_pct"])) < 1e-9, f"F2_occcov_{r['group']}")

# Figure 3 source vs results
rows3 = csv_rows("Figure3_source.csv")
ck(len(rows3) == 8, "F3_rows8", str(len(rows3)))
for r in rows3:
    g = R["key_bounds"][r["key"]]
    ck(int(r["total"]) == int(g["total"]), f"F3_total_{r['key']}")
    ck(int(r["time_known"]) == int(g["time_known"]), f"F3_known_{r['key']}")
    ck(int(r["time_missing"]) == int(g["time_missing"]), f"F3_miss_{r['key']}")
    ck(abs(float(r["pct_known"]) - float(g["pct_known_window"])) < 1e-9, f"F3_pct_{r['key']}")
    ck(abs(float(r["ci_low"]) - float(g["ci95_wilson"][0])) < 1e-9, f"F3_lo_{r['key']}")
    ck(abs(float(r["pct_all_lower"]) - float(g["pct_all_lower"])) < 1e-9, f"F3_alllo_{r['key']}")
    ck(abs(float(r["pct_all_upper"]) - float(g["pct_all_upper"])) < 1e-9, f"F3_allhi_{r['key']}")
    ck(r["extreme_position"] == g["extreme_position"], f"F3_pos_{r['key']}")
    sg = SIMK[r["key"]]
    ck(r["simultaneous_class"] == sg["simultaneous_class"], f"F3_sim_{r['key']}")
    ck(abs(float(r["national_lower"]) - sg["national_lower"]) < 1e-9 and abs(float(r["national_upper"]) - sg["national_upper"]) < 1e-9, f"F3_nat_{r['key']}")

# hashes match figure_sources.json
for f, h in FS["files_sha256"].items():
    b = (HERE / f).read_bytes()
    ck(hashlib.sha256(b).hexdigest() == h["sha256"] and len(b) == h["bytes"], f"hash_{f}")

rec = {
    "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "checks_total": len(checks),
    "checks_failed": len(fails),
    "passed": len(fails) == 0,
    "figures": ["Figure1.png", "Figure1.tif", "Figure2.png", "Figure2.tif", "Figure3.png", "Figure3.tif"],
    "failures": fails,
    "checks": checks,
}
(HERE / "verify_figures.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("checks", len(checks), "failed", len(fails))
for x in fails[:20]:
    print(x)
print("PASS" if not fails else "FAIL")
