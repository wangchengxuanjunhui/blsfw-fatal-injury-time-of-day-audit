# -*- coding: utf-8 -*-
"""B-17 stage 2 analysis: US fatal occupational injury time of day audit.

Reads derived panels plus documented raw-cache files for measurement-audit
cross-checks. Deterministic, no random sampling.
"""
import csv
import hashlib
import json
import math
import os
import sys

import numpy as np
from scipy import stats

sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
STAGE2 = os.path.join(ROOT, "论文流水线", "阶段2-B-职业伤害时点")
STAGE1 = os.path.join(ROOT, "论文流水线", "阶段1-B-职业伤害时点")
CACHE = os.path.join(ROOT, "论文流水线", "_src", "round019_blsfw", "_cache", "api")
TIME_IDS = ["I1X", "I2X", "I3X", "I4X", "I5X", "I6X"]
TIME_SHORT = {"I1X": "00:00-03:59", "I2X": "04:00-07:59", "I3X": "08:00-11:59",
              "I4X": "12:00-15:59", "I5X": "16:00-19:59", "I6X": "20:00-23:59"}
WINDOWS = {
    "night_0000_0759": ["I1X", "I2X"],
    "daytime_0800_1559": ["I3X", "I4X"],
    "evening_1600_2359": ["I5X", "I6X"],
    "late_evening_2000_2359": ["I6X"],
}
EVENT_CODES = ["1XXXXX", "2XXXXX", "3XXXXX", "4XXXXX", "5XXXXX", "6XXXXX", "7XXXXX"]
IND_CODES = ["GP2AFH", "GP2MIN", "GP2CON", "GP2MFG", "SP2UTL", "SP2WHT", "SP2RET", "SP2TRW",
             "SP2INF", "SP2FIN", "SP2RRL", "SP2PST", "SP2MCE", "SP2ADW", "SP2EDS", "SP2HSA",
             "SP2AER", "SP2AFS", "SP2OTS", "SP2PAD"]
OCC_CODES = ["11XXXX", "13XXXX", "15XXXX", "17XXXX", "19XXXX", "21XXXX", "23XXXX", "25XXXX",
             "27XXXX", "29XXXX", "31XXXX", "33XXXX", "35XXXX", "37XXXX", "39XXXX", "41XXXX",
             "43XXXX", "45XXXX", "47XXXX", "49XXXX", "51XXXX", "53XXXX", "55XXXX"]
SRC_CODES = ["1XXXXX", "2XXXXX", "3XXXXX", "4XXXXX", "5XXXXX", "6XXXXX", "7XXXXX", "8XXXXX", "9XXXXX"]

assertions = []


def ck(cid, cond, detail=None):
    assertions.append({"id": cid, "pass": bool(cond), "detail": detail})
    if not cond:
        print("FAIL", cid, detail)


def read_panel(name):
    path = os.path.join(STAGE2, name)
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def f(row, key):
    v = row.get(key)
    if v is None or v == "":
        return None
    return float(v)


def i(row, key):
    return int(round(float(row[key])))


def pct(a, b, nd=2):
    return round(100.0 * a / b, nd) if b else None


def wilson(k, n, z=1.959963984540054):
    if n <= 0:
        return [None, None]
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(100 * (centre - half), 2), round(100 * (centre + half), 2)]


def chi2_test(matrix):
    mat = np.array(matrix, dtype=float)
    chi2, p, dof, exp = stats.chi2_contingency(mat, correction=False)
    n = mat.sum()
    k = min(mat.shape) - 1
    v = math.sqrt(chi2 / (n * k)) if n > 0 and k > 0 else None
    return {
        "chi2": round(float(chi2), 3), "df": int(dof), "p": float(f"{p:.6g}"),
        "n": int(n), "cramers_v": round(float(v), 4) if v is not None else None,
        "min_expected": round(float(exp.min()), 3),
        "cells_expected_lt5": int((exp < 5).sum()),
    }


def ols_trend(xs, ys):
    xs = np.array(xs, dtype=float)
    ys = np.array(ys, dtype=float)
    n = len(xs)
    res = stats.linregress(xs, ys)
    se = float(res.stderr)
    t = float(res.slope / se) if se > 0 else None
    p = float(2 * stats.t.sf(abs(t), n - 2)) if t is not None else None
    tcrit = float(stats.t.ppf(0.975, n - 2))
    lo = float(res.slope - tcrit * se)
    hi = float(res.slope + tcrit * se)
    return {
        "slope": round(float(res.slope), 4), "se": round(se, 4),
        "t": round(t, 3) if t is not None else None,
        "p": float(f"{p:.6g}") if p is not None else None,
        "ci95": [round(lo, 4), round(hi, 4)], "n": n,
        "r2": round(float(res.rvalue ** 2), 4),
    }


def risk_diff(k1, n1, k2, n2):
    p1, p2 = k1 / n1, k2 / n2
    diff = 100.0 * (p1 - p2)
    se = 100.0 * math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    z = diff / se if se > 0 else None
    p = float(2 * stats.norm.sf(abs(z))) if z is not None else None
    return {
        "p1": round(100 * p1, 2), "p2": round(100 * p2, 2),
        "diff_pp": round(diff, 2), "se_pp": round(se, 2),
        "ci95": [round(diff - 1.959963984540054 * se, 2),
                 round(diff + 1.959963984540054 * se, 2)],
        "z": round(z, 3) if z is not None else None,
        "p": float(f"{p:.6g}") if p is not None else None,
    }


def raw_json(name):
    with open(os.path.join(CACHE, name + ".json"), "rb") as fh:
        return json.loads(fh.read().decode("utf-8-sig"))


def raw_int_sum(name):
    d = raw_json(name)
    s = 0
    for x in d.get("Series", []):
        s += int(round(float(x.get("Value") or 0)))
    return s


def raw_bins(name):
    d = raw_json(name)
    m = {str(x.get("Id")): x.get("Value") for x in d.get("Series", [])}
    return {t: int(round(float(m.get(t) or 0))) for t in TIME_IDS}


meta = json.load(open(os.path.join(STAGE2, "build_meta.json"), encoding="utf-8"))
annual = read_panel("annual_year_panel.csv")
tbin = read_panel("time_bin_panel.csv")
event = read_panel("event_time_panel.csv")
industry = read_panel("industry_time_panel.csv")
occupation = read_panel("occupation_time_panel.csv")
source = read_panel("source_time_panel.csv")
ycov = read_panel("year_coverage_panel.csv")
dcov = read_panel("dimension_coverage_panel.csv")
bounds = read_panel("bounds_panel.csv")
panels = {"event": event, "industry": industry, "occupation": occupation, "source": source}

total = int(meta["total"])
known = int(meta["time_known"])
missing = int(meta["time_missing"])
overall_bins = {t: i(next(r for r in tbin if r["id"] == t), "n") for t in TIME_IDS}

# ---------- integrity ----------
checks_raw = {}
checks_raw["total_59923"] = total == 59923
checks_raw["known_52329"] = known == 52329
checks_raw["missing_7594"] = missing == 7594
checks_raw["known_plus_missing"] = known + missing == total
checks_raw["bins_sum_52329"] = sum(overall_bins.values()) == 52329
checks_raw["annual_known_sum_52329"] = sum(i(r, "time_known") for r in annual) == 52329
checks_raw["annual_missing_nonneg"] = all(i(r, "time_missing") >= 0 for r in annual)
checks_raw["event_sum_59843"] = sum(i(r, "total") for r in event) == 59843
checks_raw["event_known_sum_52076"] = sum(i(r, "time_known") for r in event) == 52076
checks_raw["industry_sum_59016"] = sum(i(r, "total") for r in industry) == 59016
checks_raw["industry_known_sum_51406"] = sum(i(r, "time_known") for r in industry) == 51406
checks_raw["occupation_sum_59694"] = sum(i(r, "total") for r in occupation) == 59694
checks_raw["occupation_known_sum_51794"] = sum(i(r, "time_known") for r in occupation) == 51794
checks_raw["source_sum_59923"] = sum(i(r, "total") for r in source) == 59923
checks_raw["source_known_sum_52277"] = sum(i(r, "time_known") for r in source) == 52277
checks_raw["bounds_rows_236"] = len(bounds) == 236
checks_raw["year_coverage_12"] = len(ycov) == 12
checks_raw["dimension_coverage_11"] = len(dcov) == 11
time_dist = {str(x.get("Id")): float(x.get("Value") or 0) for x in raw_json("time_dist").get("Series", [])}
max_dist_diff = max(abs(100.0 * overall_bins[t] / known - time_dist.get(t, 0)) for t in TIME_IDS)
checks_raw["time_dist_matches_counts"] = max_dist_diff < 0.01
y2023 = raw_json("year_2023_range")
y2023s = raw_json("year_2023_single")
t2023 = raw_json("time_2023_single")
checks_raw["year_2023_queries_return_12"] = len(y2023.get("Series", [])) == 12 and len(y2023s.get("Series", [])) == 12
checks_raw["time_2023_empty"] = len(t2023.get("Series", [])) == 0
for k, v in checks_raw.items():
    ck("integrity_" + k, v)

integrity = {
    "year_total": total, "time_known": known, "time_missing": missing,
    "known_pct": pct(known, total), "missing_pct": pct(missing, total),
    "missing_ci95_wilson": wilson(missing, total),
    "time_dist_max_abs_diff_pp": round(max_dist_diff, 6),
    "year_2023_range_series": len(y2023.get("Series", [])),
    "year_2023_single_series": len(y2023s.get("Series", [])),
    "time_2023_single_series": len(t2023.get("Series", [])),
    "panels": {p["file"]: {"rows": p["rows"], "bytes": p["bytes"], "sha256": p["sha256"]}
               for p in meta["panels"]},
    "input_count": len(meta["inputs"]),
    "input_bytes_total": sum(v["bytes"] for v in meta["inputs"].values()),
    "raw_checks": checks_raw,
}

# ---------- overall ----------
windows = {}
for wn, ids in WINDOWS.items():
    n = sum(overall_bins[t] for t in ids)
    windows[wn] = {
        "n": n, "pct_known": pct(n, known), "ci95_wilson": wilson(n, known),
        "pct_all_lower": pct(n, total), "pct_all_upper": pct(n + missing, total),
    }
overall = {
    "total": total, "time_known": known, "time_missing": missing,
    "known_pct": pct(known, total), "missing_pct": pct(missing, total),
    "bins": [
        {"id": r["id"], "short": r["short"], "label": r["label"], "n": i(r, "n"),
         "pct_known": f(r, "pct_known"), "ci95_wilson": [f(r, "ci_low"), f(r, "ci_high")],
         "pct_all_lower": f(r, "pct_all_lower"), "pct_all_upper": f(r, "pct_all_upper")}
        for r in tbin
    ],
    "windows": windows,
}
ck("overall_daytime_n_29697", windows["daytime_0800_1559"]["n"] == 29697,
   windows["daytime_0800_1559"])
ck("overall_daytime_pct_56_75", windows["daytime_0800_1559"]["pct_known"] == 56.75)
ck("overall_daytime_bounds", windows["daytime_0800_1559"]["pct_all_lower"] == 49.56
   and windows["daytime_0800_1559"]["pct_all_upper"] == 62.23)
ck("overall_bin_sum_pct_100", abs(sum(r["pct_known"] for r in overall["bins"]) - 100.0) < 0.05)

# ---------- heterogeneity ----------
hetero = {}
for dim, rows in panels.items():
    mat = [[i(r, t) for t in TIME_IDS] for r in rows if i(r, "time_known") > 0]
    test = chi2_test(mat)
    mat_np = np.array(mat, float)
    chi2, p, dof, exp = stats.chi2_contingency(mat_np, correction=False)
    resid = (mat_np - exp) / np.sqrt(exp)
    labels = [(r["code"], r["label"]) for r in rows if i(r, "time_known") > 0]
    cells = []
    for ri, (code, label) in enumerate(labels):
        for ci_, t in enumerate(TIME_IDS):
            cells.append({
                "code": code, "label": label, "bin": t,
                "observed": int(mat_np[ri, ci_]),
                "expected": round(float(exp[ri, ci_]), 2),
                "std_residual": round(float(resid[ri, ci_]), 2),
            })
    top = sorted(cells, key=lambda x: abs(x["std_residual"]), reverse=True)[:10]
    hetero[dim] = {"n_known": test["n"], "groups": len(mat), "test": test,
                   "top_standardized_residuals": top}
    ck("hetero_" + dim + "_n", test["n"] == sum(i(r, "time_known") for r in rows))
    ck("hetero_" + dim + "_p_lt_001", test["p"] < 0.001, test["p"])
    ck("hetero_" + dim + "_v_positive", test["cramers_v"] > 0)

# ---------- missingness ----------
annual_slope = ols_trend([int(r["year"]) for r in annual], [f(r, "missing_pct") for r in annual])
year_test_missing = chi2_test([[i(r, "time_known"), i(r, "time_missing")] for r in annual])

def period_missing(rows):
    t = sum(i(r, "total") for r in rows)
    k = sum(i(r, "time_known") for r in rows)
    m = sum(i(r, "time_missing") for r in rows)
    return {"total": t, "time_known": k, "time_missing": m,
            "missing_pct": pct(m, t), "missing_ci95": wilson(m, t)}

pre_rows = [r for r in annual if int(r["year"]) <= 2019]
post_rows = [r for r in annual if int(r["year"]) >= 2020]
pm_pre = period_missing(pre_rows)
pm_post = period_missing(post_rows)
pm_diff = risk_diff(pm_post["time_missing"], pm_post["total"], pm_pre["time_missing"], pm_pre["total"])
pm_test = chi2_test([
    [pm_pre["time_known"], pm_pre["time_missing"]],
    [pm_post["time_known"], pm_post["time_missing"]],
])

missing_by_dim = {}
for dim, rows in panels.items():
    mat = [[i(r, "time_known"), i(r, "time_missing")] for r in rows if i(r, "total") > 0]
    test = chi2_test(mat)
    detail = []
    for r in rows:
        detail.append({
            "code": r["code"], "label": r["label"], "total": i(r, "total"),
            "time_known": i(r, "time_known"), "time_missing": i(r, "time_missing"),
            "missing_pct": f(r, "missing_pct"), "known_pct": round(100.0 * i(r, "time_known") / i(r, "total"), 2),
        })
    eligible = [d for d in detail if d["total"] >= 100]
    eligible_sorted = sorted(eligible, key=lambda d: d["missing_pct"])
    xs = [d["missing_pct"] for d in detail if d["total"] >= 100]
    ys = [f(next(r for r in rows if r["code"] == d["code"]), "day_pct") for d in detail if d["total"] >= 100]
    sp = stats.spearmanr(xs, ys)
    missing_by_dim[dim] = {
        "test_known_vs_missing": test,
        "n_total": sum(d["total"] for d in detail),
        "n_known": sum(d["time_known"] for d in detail),
        "n_missing": sum(d["time_missing"] for d in detail),
        "missing_pct": pct(sum(d["time_missing"] for d in detail), sum(d["total"] for d in detail)),
        "min_missing_total100": eligible_sorted[0] if eligible else None,
        "max_missing_total100": eligible_sorted[-1] if eligible else None,
        "max_minus_min_pp": round(eligible_sorted[-1]["missing_pct"] - eligible_sorted[0]["missing_pct"], 2) if eligible else None,
        "max_over_min_ratio": round(eligible_sorted[-1]["missing_pct"] / eligible_sorted[0]["missing_pct"], 2)
        if eligible and eligible_sorted[0]["missing_pct"] > 0 else None,
        "top5_missing_total100": list(reversed(eligible_sorted[-5:])),
        "bottom5_missing_total100": eligible_sorted[:5],
        "small_groups_total_lt100": [d for d in detail if d["total"] < 100],
        "spearman_missing_vs_daytime": {
            "rho": round(float(sp.statistic), 4) if np.isfinite(sp.statistic) else None,
            "p": float(f"{sp.pvalue:.6g}") if np.isfinite(sp.pvalue) else None,
            "n": len(xs),
        },
        "groups_detail": detail,
    }
    ck("missing_" + dim + "_test_p_lt_001", test["p"] < 0.001)
    ck("missing_" + dim + "_v_positive", test["cramers_v"] > 0)

missingness = {
    "annual_trend": annual_slope,
    "year_test_known_vs_missing": year_test_missing,
    "period_2011_2019": pm_pre,
    "period_2020_2022": pm_post,
    "period_diff_2020_2022_minus_2011_2019": pm_diff,
    "period_test_known_vs_missing": pm_test,
    "by_dimension": missing_by_dim,
}
ck("missing_annual_slope_positive", annual_slope["slope"] > 0 and annual_slope["p"] < 0.001, annual_slope)
ck("missing_period_pre_5252", pm_pre["time_missing"] == 5252, pm_pre)
ck("missing_period_post_2342", pm_post["time_missing"] == 2342, pm_post)
ck("missing_period_diff_3_36", pm_diff["diff_pp"] == 3.36, pm_diff)
ck("missing_event_max_overexertion_77_30",
   missing_by_dim["event"]["max_missing_total100"]["code"] == "7XXXXX"
   and missing_by_dim["event"]["max_missing_total100"]["missing_pct"] == 77.3)
ck("missing_event_min_transport_4_38",
   missing_by_dim["event"]["min_missing_total100"]["code"] == "2XXXXX"
   and missing_by_dim["event"]["min_missing_total100"]["missing_pct"] == 4.38)

# ---------- key bounds ----------
KEY_GROUPS = [
    ("construction_daytime", "industry", "GP2CON", "daytime_0800_1559"),
    ("falls_daytime", "event", "4XXXXX", "daytime_0800_1559"),
    ("exposure_daytime", "event", "5XXXXX", "daytime_0800_1559"),
    ("transportation_night", "industry", "SP2TRW", "night_0000_0759"),
    ("retail_late_evening", "industry", "SP2RET", "late_evening_2000_2359"),
    ("accommodation_late_evening", "industry", "SP2AFS", "late_evening_2000_2359"),
    ("violence_evening", "event", "1XXXXX", "evening_1600_2359"),
    ("health_care_night", "industry", "SP2HSA", "night_0000_0759"),
]
WIN_COL = {
    "night_0000_0759": ("night_n", "night_pct", "night_ci_low", "night_ci_high"),
    "daytime_0800_1559": ("day_n", "day_pct", "day_ci_low", "day_ci_high"),
    "evening_1600_2359": ("eve_n", "eve_pct", "eve_ci_low", "eve_ci_high"),
    "late_evening_2000_2359": ("late_n", "late_pct", "late_ci_low", "late_ci_high"),
}
key_bounds = {}
for name, dim, code, wn in KEY_GROUPS:
    r = next(x for x in panels[dim] if x["code"] == code)
    nc, pc, cl, ch = WIN_COL[wn]
    nwin = i(r, nc)
    tot = i(r, "total")
    miss = i(r, "time_missing")
    natp = windows[wn]["pct_known"]
    lo = pct(nwin, tot)
    hi = pct(nwin + miss, tot)
    if lo > natp:
        pos = "above_robust"
    elif hi < natp:
        pos = "below_robust"
    else:
        pos = "crosses_national"
    key_bounds[name] = {
        "dimension": dim, "code": code, "label": r["label"], "window": wn,
        "national_share_pct": natp, "total": tot, "time_known": i(r, "time_known"),
        "time_missing": miss, "missing_pct": f(r, "missing_pct"),
        "n_known_window": nwin, "pct_known_window": f(r, pc),
        "ci95_wilson": [f(r, cl), f(r, ch)],
        "pct_all_lower": lo, "pct_all_upper": hi,
        "diff_vs_national_pp": round(f(r, pc) - natp, 2),
        "extreme_position": pos,
        "robust_above_national": pos == "above_robust",
        "robust_below_national": pos == "below_robust",
    }
ck("key_construction_daytime_robust", key_bounds["construction_daytime"]["extreme_position"] == "above_robust",
   key_bounds["construction_daytime"])
ck("key_falls_daytime_robust", key_bounds["falls_daytime"]["extreme_position"] == "above_robust")
ck("key_exposure_daytime_crosses", key_bounds["exposure_daytime"]["extreme_position"] == "crosses_national")
ck("key_transportation_night_robust", key_bounds["transportation_night"]["extreme_position"] == "above_robust")
ck("key_retail_late_robust", key_bounds["retail_late_evening"]["extreme_position"] == "above_robust")
ck("key_violence_evening_robust", key_bounds["violence_evening"]["extreme_position"] == "above_robust")
ck("key_health_care_night_crosses", key_bounds["health_care_night"]["extreme_position"] == "crosses_national")

bounds_summary = {}
for b in bounds:
    key = b["dimension"] + "|" + b["window"]
    bounds_summary.setdefault(key, {"above_robust": 0, "below_robust": 0, "crosses_national": 0, "unknown": 0})
    bounds_summary[key][b["extreme_position"]] += 1

# ---------- temporal ----------
def period_stats(rows):
    b = {t: sum(i(r, t) for r in rows) for t in TIME_IDS}
    n = sum(b.values())
    return {
        "n_known": n, "bins": b,
        "pct": {t: pct(b[t], n) for t in TIME_IDS},
        "night_0000_0759_pct": pct(b["I1X"] + b["I2X"], n),
        "daytime_0800_1559_pct": pct(b["I3X"] + b["I4X"], n),
        "evening_1600_2359_pct": pct(b["I5X"] + b["I6X"], n),
        "late_evening_2000_2359_pct": pct(b["I6X"], n),
    }

p1119 = period_stats([r for r in annual if 2011 <= int(r["year"]) <= 2019])
p20 = period_stats([r for r in annual if int(r["year"]) == 2020])
p2122 = period_stats([r for r in annual if int(r["year"]) >= 2021])
p2022 = period_stats([r for r in annual if int(r["year"]) >= 2020])

def dist_test(a, b):
    return chi2_test([[a["bins"][t] for t in TIME_IDS], [b["bins"][t] for t in TIME_IDS]])

period_tests = {
    "2011_2019_vs_2020_2022": dist_test(p1119, p2022),
    "2011_2019_vs_2020": dist_test(p1119, p20),
    "2011_2019_vs_2021_2022": dist_test(p1119, p2122),
}
day_diff = risk_diff(
    round(p2022["n_known"] * p2022["daytime_0800_1559_pct"] / 100),
    p2022["n_known"],
    round(p1119["n_known"] * p1119["daytime_0800_1559_pct"] / 100),
    p1119["n_known"],
)
# exact numerator for difference instead of rounded pct
d2022 = p2022["bins"]["I3X"] + p2022["bins"]["I4X"]
d1119 = p1119["bins"]["I3X"] + p1119["bins"]["I4X"]
day_diff = risk_diff(d2022, p2022["n_known"], d1119, p1119["n_known"])
annual_trends = {
    "daytime_share": ols_trend([int(r["year"]) for r in annual], [f(r, "day_pct") for r in annual]),
    "night_share": ols_trend([int(r["year"]) for r in annual], [f(r, "night_pct") for r in annual]),
    "evening_share": ols_trend([int(r["year"]) for r in annual], [f(r, "eve_pct") for r in annual]),
    "late_evening_share": ols_trend([int(r["year"]) for r in annual], [f(r, "pct_I6X") for r in annual]),
}
yearly = []
for r in annual:
    yearly.append({
        "year": int(r["year"]), "total": i(r, "total"), "time_known": i(r, "time_known"),
        "time_missing": i(r, "time_missing"), "missing_pct": f(r, "missing_pct"),
        "bins": {t: i(r, t) for t in TIME_IDS},
        "pct": {t: f(r, "pct_" + t) for t in TIME_IDS},
        "daytime_pct": f(r, "day_pct"), "night_pct": f(r, "night_pct"),
        "evening_pct": f(r, "eve_pct"), "late_evening_pct": f(r, "pct_I6X"),
    })
max_late = max(yearly, key=lambda x: x["late_evening_pct"])
max_night = max(yearly, key=lambda x: x["night_pct"])
temporal = {
    "periods": {"2011_2019": p1119, "2020": p20, "2021_2022": p2122, "2020_2022": p2022},
    "period_tests": period_tests,
    "period_daytime_diff_2020_2022_minus_2011_2019": day_diff,
    "annual_trends": annual_trends,
    "yearly": yearly,
    "max_late_evening_year": {"year": max_late["year"], "pct": max_late["late_evening_pct"]},
    "max_night_year": {"year": max_night["year"], "pct": max_night["night_pct"]},
    "year_2011": {k: yearly[0][k] for k in ["year", "total", "time_known", "missing_pct", "pct"]},
    "year_2022": {k: yearly[-1][k] for k in ["year", "total", "time_known", "missing_pct", "pct"]},
}
ck("temporal_period_test_2011_2019_vs_2020_2022_p_0_191",
   abs(period_tests["2011_2019_vs_2020_2022"]["p"] - 0.191) < 0.001,
   period_tests["2011_2019_vs_2020_2022"])
ck("temporal_daytime_trend_negative", annual_trends["daytime_share"]["slope"] < 0)
ck("temporal_daytime_trend_nonsig", annual_trends["daytime_share"]["p"] > 0.05)
ck("temporal_2022_late_max", max_late["year"] == 2022, max_late)

# ---------- measurement audit ----------
def sum_total(rows):
    return sum(i(r, "total") for r in rows)

def sum_known(rows):
    return sum(i(r, "time_known") for r in rows)

cross_chart = {
    "event": {"chart_sum": sum_total(event), "gap_vs_total": total - sum_total(event),
              "coverage_pct": pct(sum_total(event), total),
              "known_sum": sum_known(event), "known_residual_vs_overall": known - sum_known(event),
              "known_residual_pct": pct(known - sum_known(event), known),
              "known_coverage_pct": pct(sum_known(event), known)},
    "industry": {"chart_sum": sum_total(industry), "gap_vs_total": total - sum_total(industry),
                 "coverage_pct": pct(sum_total(industry), total),
                 "known_sum": sum_known(industry), "known_residual_vs_overall": known - sum_known(industry),
                 "known_residual_pct": pct(known - sum_known(industry), known),
                 "known_coverage_pct": pct(sum_known(industry), known)},
    "occupation": {"chart_sum": sum_total(occupation), "gap_vs_total": total - sum_total(occupation),
                   "coverage_pct": pct(sum_total(occupation), total),
                   "known_sum": sum_known(occupation), "known_residual_vs_overall": known - sum_known(occupation),
                   "known_residual_pct": pct(known - sum_known(occupation), known),
                   "known_coverage_pct": pct(sum_known(occupation), known)},
    "source": {"chart_sum": sum_total(source), "gap_vs_total": total - sum_total(source),
               "coverage_pct": pct(sum_total(source), total),
               "known_sum": sum_known(source), "known_residual_vs_overall": known - sum_known(source),
               "known_residual_pct": pct(known - sum_known(source), known),
               "known_coverage_pct": pct(sum_known(source), known)},
}
ck("measure_event_gap_80", cross_chart["event"]["gap_vs_total"] == 80)
ck("measure_event_known_residual_253", cross_chart["event"]["known_residual_vs_overall"] == 253)
ck("measure_industry_gap_907", cross_chart["industry"]["gap_vs_total"] == 907)
ck("measure_industry_known_residual_923", cross_chart["industry"]["known_residual_vs_overall"] == 923)
ck("measure_occupation_gap_229", cross_chart["occupation"]["gap_vs_total"] == 229)
ck("measure_occupation_known_residual_535", cross_chart["occupation"]["known_residual_vs_overall"] == 535)
ck("measure_source_gap_0", cross_chart["source"]["gap_vs_total"] == 0)
ck("measure_source_known_residual_52", cross_chart["source"]["known_residual_vs_overall"] == 52)

def coverage_summary(rows, prefix):
    gaps = [i(r, prefix + "_gap") for r in rows]
    covs = [f(r, prefix + "_coverage_pct") for r in rows]
    return {
        "gap_total": sum(gaps), "gap_min": min(gaps), "gap_max": max(gaps),
        "gap_by_year": {r["year"]: i(r, prefix + "_gap") for r in rows},
        "coverage_mean_pct": round(sum(covs) / len(covs), 2),
        "coverage_min_pct": min(covs), "coverage_max_pct": max(covs),
    }

pre_cov = [r for r in ycov if int(r["year"]) <= 2019]
post_cov = [r for r in ycov if int(r["year"]) >= 2020]
post_total = sum(i(r, "national_total") for r in post_cov)
pre_total = sum(i(r, "national_total") for r in pre_cov)
year_coverage = {
    "2011_2019": {
        "national_total": pre_total,
        "industry": coverage_summary(pre_cov, "industry"),
        "occupation": coverage_summary(pre_cov, "occupation"),
    },
    "2020_2022": {
        "national_total": post_total,
        "industry": coverage_summary(post_cov, "industry"),
        "occupation": coverage_summary(post_cov, "occupation"),
    },
}
year_coverage["2020_2022"]["industry"]["gap_share_of_deaths_pct"] = pct(
    year_coverage["2020_2022"]["industry"]["gap_total"], post_total)
year_coverage["2020_2022"]["occupation"]["gap_share_of_deaths_pct"] = pct(
    year_coverage["2020_2022"]["occupation"]["gap_total"], post_total)
year_coverage["jump_2019_to_2020"] = {
    "industry": {"2019": i(post_cov[0], "industry_gap") if False else
                 i(next(r for r in ycov if r["year"] == "2019"), "industry_gap"),
                 "2020": i(next(r for r in ycov if r["year"] == "2020"), "industry_gap")},
    "occupation": {"2019": i(next(r for r in ycov if r["year"] == "2019"), "occupation_gap"),
                   "2020": i(next(r for r in ycov if r["year"] == "2020"), "occupation_gap")},
}
ck("measure_industry_coverage_post_266_302_316",
   year_coverage["2020_2022"]["industry"]["gap_by_year"] == {"2020": 266, "2021": 302, "2022": 316})
ck("measure_occupation_coverage_post_65_71_66",
   year_coverage["2020_2022"]["occupation"]["gap_by_year"] == {"2020": 65, "2021": 71, "2022": 66})
ck("measure_industry_gap_2019_2020_jump",
   year_coverage["jump_2019_to_2020"]["industry"] == {"2019": 8, "2020": 266})

filtered_ge = {}
for dim, codes in [("industry", IND_CODES), ("occupation", OCC_CODES), ("source", SRC_CODES)]:
    prefix = {"industry": "total_ind_", "occupation": "total_occ_", "source": "total_src_"}[dim]
    rows = panels[dim]
    detail = []
    for code in codes:
        r = next(x for x in rows if x["code"] == code)
        chart_n = i(r, "total")
        flt = raw_int_sum(prefix + code)
        detail.append({
            "code": code, "label": r["label"], "chart_total": chart_n,
            "filtered_total": flt, "diff": flt - chart_n,
            "diff_pct_of_chart": round(100.0 * (flt - chart_n) / chart_n, 2) if chart_n else None,
        })
    differing = [d for d in detail if d["diff"] != 0]
    max_abs = max(detail, key=lambda d: abs(d["diff"]))
    summary = {
        "chart_total": sum(d["chart_total"] for d in detail),
        "filtered_total": sum(d["filtered_total"] for d in detail),
        "diff_total": sum(d["filtered_total"] - d["chart_total"] for d in detail),
        "diff_pct_total": round(100.0 * sum(d["filtered_total"] - d["chart_total"] for d in detail)
                                / sum(d["chart_total"] for d in detail), 2),
        "n_groups": len(detail), "n_groups_differing": len(differing),
        "n_groups_lower": sum(1 for d in detail if d["diff"] < 0),
        "n_groups_higher": sum(1 for d in detail if d["diff"] > 0),
        "max_abs_diff": max_abs,
        "detail": detail,
    }
    filtered_ge[dim] = summary

empty_years = []
for y in ["2020", "2022"]:
    d = raw_json("ge_min_" + y)
    if len(d.get("Series", [])) == 0:
        empty_years.append(y)
filtered_ge["mining_special"] = {
    "T1_mining": filtered_ge["industry"]["detail"][1]["chart_total"],
    "TGE_mining_total": filtered_ge["industry"]["detail"][1]["filtered_total"],
    "empty_years": empty_years,
    "note": "T=GE filtered mining returns only 1,120 vs T=1 1,539 and empty series in 2020 and 2022",
}
ck("measure_filtered_mining_1120_vs_1539",
   filtered_ge["mining_special"]["TGE_mining_total"] == 1120
   and filtered_ge["mining_special"]["T1_mining"] == 1539)
ck("measure_filtered_mining_empty_years", empty_years == ["2020", "2022"], empty_years)
ck("measure_filtered_industry_total_diff_600", filtered_ge["industry"]["diff_total"] == -600,
   filtered_ge["industry"]["diff_total"])
ck("measure_filtered_occ_total_diff_140", filtered_ge["occupation"]["diff_total"] == -140,
   filtered_ge["occupation"]["diff_total"])
ck("measure_filtered_src_total_diff_497", filtered_ge["source"]["diff_total"] == -497,
   filtered_ge["source"]["diff_total"])

dimension_coverage = {d["dimension"]: {"groups": i(d, "groups"), "sum": i(d, "sum"),
                                        "gap_vs_total": i(d, "gap_vs_total"),
                                        "coverage_pct": f(d, "coverage_pct"),
                                        "note": d["note"]} for d in dcov}
measurement_audit = {
    "cross_chart": cross_chart,
    "year_coverage": year_coverage,
    "filtered_gender_chart": filtered_ge,
    "dimension_coverage": dimension_coverage,
    "notes": [
        "T=GE filtered sex chart is not used as denominator because it does not reproduce T=1, T=O or T=S chart totals and has empty mining series in 2020 and 2022.",
        "Event and industry filters cannot be combined in the public chart API, so event-by-industry crosses are unavailable.",
        "T=I filters are limited to E, GI, O, PI and SO; sex, age, status, activity and location did not change T=I results in stage 1 probes.",
    ],
}

# ---------- robustness ----------
# 1 event denominator scenarios
overall_bin_share = {t: overall_bins[t] / known for t in TIME_IDS}
event_known_total = sum_known(event)
residual_known = known - event_known_total
event_denom_rows = []
for r in event:
    ek = i(r, "time_known")
    extra = residual_known * ek / event_known_total
    row = {"code": r["code"], "label": r["label"], "event_known": ek, "reallocated_extra": round(extra, 3),
           "windows": {}}
    for wn, ids in WINDOWS.items():
        nwin = sum(i(r, t) for t in ids)
        extra_win = extra * sum(overall_bin_share[t] for t in ids)
        row["windows"][wn] = {
            "n": nwin,
            "pct_event_known_within_event": round(100.0 * nwin / ek, 2) if ek else None,
            "pct_reallocated_within_event": round(100.0 * (nwin + extra_win) / (ek + extra), 2) if ek + extra else None,
            "pct_contribution_overall_known": round(100.0 * nwin / known, 2),
            "pct_contribution_after_reallocation": round(100.0 * (nwin + extra_win) / known, 2),
        }
    event_denom_rows.append(row)
max_diff_realloc = max(abs(w["pct_event_known_within_event"] - w["pct_reallocated_within_event"])
                       for row in event_denom_rows for w in row["windows"].values())
max_diff_contribution = max(abs(w["pct_contribution_overall_known"] - w["pct_contribution_after_reallocation"])
                            for row in event_denom_rows for w in row["windows"].values())
event_denominators = {
    "overall_known": known, "event_known_sum": event_known_total, "residual": residual_known,
    "rows": event_denom_rows,
    "max_abs_diff_within_event_vs_reallocated_pp": round(max_diff_realloc, 2),
    "max_abs_diff_contribution_pre_vs_post_reallocation_pp": round(max_diff_contribution, 2),
    "contribution_sum_pre_reallocation_pct": round(100.0 * event_known_total / known, 2),
    "contribution_sum_post_reallocation_pct": 100.0,
}

# 2 chart total denominator ranking sensitivity (daytime)
def top5(rows, key_fn):
    return [{"code": r["code"], "label": r["label"], "value": round(float(key_fn(r)), 2)}
            for r in sorted(rows, key=key_fn, reverse=True)[:5]]

chart_denom = {}
for dim, rows in panels.items():
    eligible = [r for r in rows if i(r, "total") >= 100]
    xs = [f(r, "day_pct") for r in eligible]
    ys = [100.0 * i(r, "day_n") / i(r, "total") for r in eligible]
    sp = stats.spearmanr(xs, ys)
    t5k = top5(eligible, lambda r: f(r, "day_pct"))
    t5l = top5(eligible, lambda r: 100.0 * i(r, "day_n") / i(r, "total"))
    overlap = len(set(x["code"] for x in t5k) & set(x["code"] for x in t5l))
    chart_denom[dim] = {
        "n_groups_total100": len(eligible),
        "spearman_known_vs_chart_total": {"rho": round(float(sp.statistic), 4), "p": float(f"{sp.pvalue:.6g}")},
        "top5_known_daytime": t5k, "top5_chart_total_daytime_lower": t5l,
        "top5_overlap": overlap,
        "rows_with_denominators": [
            {"code": r["code"], "label": r["label"], "total": i(r, "total"), "time_known": i(r, "time_known"),
             "day_n": i(r, "day_n"), "pct_known_day": f(r, "day_pct"),
             "pct_chart_total_lower": round(100.0 * i(r, "day_n") / i(r, "total"), 2),
             "pct_chart_total_upper": round(100.0 * (i(r, "day_n") + i(r, "time_missing")) / i(r, "total"), 2)}
            for r in eligible
        ],
    }

# 3 exclude high-missing groups
def hetero_subset(rows):
    mat = [[i(r, t) for t in TIME_IDS] for r in rows]
    test = chi2_test(mat)
    return {"n_groups": len(rows), "n_known": test["n"], "test": test,
            "codes": [r["code"] for r in rows]}

excl = {}
ev_keep = [r for r in event if r["code"] not in ("7XXXXX", "5XXXXX")]
excl["event_remove_overexertion_and_exposure"] = {
    "removed": ["7XXXXX", "5XXXXX"], **hetero_subset(ev_keep)}
ev_m30 = [r for r in event if f(r, "missing_pct") <= 30]
excl["event_remove_missing_gt30"] = {
    "removed": [r["code"] for r in event if f(r, "missing_pct") > 30], **hetero_subset(ev_m30)}
occ_m30 = [r for r in occupation if f(r, "missing_pct") <= 30]
excl["occupation_remove_missing_gt30"] = {
    "removed": [r["code"] for r in occupation if f(r, "missing_pct") > 30], **hetero_subset(occ_m30)}
excl["industry_missing_gt30_count_total100"] = sum(
    1 for r in industry if i(r, "total") >= 100 and f(r, "missing_pct") > 30)
excl["industry_small_lt100_missing_gt30_groups"] = [
    {"code": r["code"], "label": r["label"], "total": i(r, "total"),
     "missing_pct": f(r, "missing_pct")}
    for r in industry if i(r, "total") < 100 and f(r, "missing_pct") > 30
]
excl["source_missing_gt30_count"] = sum(1 for r in source if f(r, "missing_pct") > 30)

# 4 merge small occupation groups
small_occ = [r for r in occupation if i(r, "total") < 200]
merged_bins = {t: sum(i(r, t) for r in small_occ) for t in TIME_IDS}
merged_total = sum(i(r, "total") for r in small_occ)
merged_known = sum(merged_bins.values())
merged_missing = merged_total - merged_known
merged_row = {
    "code": "OTHER_SMALL", "label": "Other small occupations (total <200)",
    "total": merged_total, "time_known": merged_known, "time_missing": merged_missing,
    "missing_pct": pct(merged_missing, merged_total),
    "day_n": merged_bins["I3X"] + merged_bins["I4X"],
    "day_pct": pct(merged_bins["I3X"] + merged_bins["I4X"], merged_known),
    "bins": merged_bins,
}
occ_merged = [r for r in occupation if i(r, "total") >= 200] + [merged_row]
merged_mat = [[i(r, t) for t in TIME_IDS] for r in occupation if i(r, "total") >= 200]
merged_mat.append([merged_bins[t] for t in TIME_IDS])
merged_test = chi2_test(merged_mat)
merge_small = {
    "threshold_total_lt": 200,
    "merged_codes": [r["code"] for r in small_occ],
    "merged_group": {k: v for k, v in merged_row.items() if k != "bins"},
    "n_groups_after": len(occ_merged),
    "n_known_after": merged_test["n"],
    "test": merged_test,
    "top5_daytime_after": top5(occ_merged, lambda r: f(r, "day_pct") if "day_pct" in r else merged_row["day_pct"]),
}
# top5 helper above expects row keys; ensure merged row has day_pct as numeric key
merged_row["day_pct"] = merged_row["day_pct"]
merge_small["top5_daytime_after"] = top5(occ_merged, lambda r: float(r["day_pct"]))
merge_small["merged_group"]["day_pct"] = float(merged_row["day_pct"])

# 5 sample thresholds
sample_thresholds = {}
for dim, rows in panels.items():
    sample_thresholds[dim] = {}
    prev_day_codes = None
    prev_miss_codes = None
    for th in (100, 500):
        eligible = [r for r in rows if i(r, "total") >= th]
        top_day = top5(eligible, lambda r: f(r, "day_pct"))
        top_miss = top5(eligible, lambda r: f(r, "missing_pct"))
        day_codes = [x["code"] for x in top_day]
        miss_codes = [x["code"] for x in top_miss]
        sample_thresholds[dim][str(th)] = {
            "n_eligible": len(eligible),
            "top5_daytime": top_day,
            "top5_missing": top_miss,
            "day_time_changed_vs_100": None if prev_day_codes is None else day_codes != prev_day_codes,
            "missing_changed_vs_100": None if prev_miss_codes is None else miss_codes != prev_miss_codes,
        }
        if prev_day_codes is None:
            prev_day_codes, prev_miss_codes = day_codes, miss_codes
    # fill first threshold change fields as False
    sample_thresholds[dim]["100"]["day_time_changed_vs_100"] = False
    sample_thresholds[dim]["100"]["missing_changed_vs_100"] = False

# 6 trend excluding 2020
def subset_by_years(years_set):
    return [r for r in annual if int(r["year"]) in years_set]

trend_windows = {
    "2011_2022": subset_by_years(set(range(2011, 2023))),
    "2011_2019": subset_by_years(set(range(2011, 2020))),
    "2011_2022_exclude_2020": subset_by_years(set(range(2011, 2023)) - {2020}),
    "2011_2019_plus_2021_2022": subset_by_years(set(range(2011, 2023)) - {2020}),
}
trends_excl2020 = {}
for name, rows in trend_windows.items():
    trends_excl2020[name] = {
        "n": len(rows),
        "daytime_share": ols_trend([int(r["year"]) for r in rows], [f(r, "day_pct") for r in rows]),
        "missing_share": ols_trend([int(r["year"]) for r in rows], [f(r, "missing_pct") for r in rows]),
    }

robustness = {
    "event_denominators": event_denominators,
    "chart_total_denominator_ranking": chart_denom,
    "exclude_high_missing": excl,
    "merge_small_occupations": merge_small,
    "sample_thresholds": sample_thresholds,
    "trend_excluding_2020": trends_excl2020,
    "key_bounds_summary": {
        "robust_above": [k for k, v in key_bounds.items() if v["robust_above_national"]],
        "robust_below": [k for k, v in key_bounds.items() if v["robust_below_national"]],
        "crosses_national": [k for k, v in key_bounds.items() if v["extreme_position"] == "crosses_national"],
    },
    "structural_limitations": {
        "event_x_industry_unavailable": True,
        "filter_chart_not_denominator": True,
        "T_I_filter_limits": ["E", "GI", "O", "PI", "SO"],
    },
    "delivered_scenarios": 8,
}
ck("robustness_event_reallocated_close",
   event_denominators["max_abs_diff_within_event_vs_reallocated_pp"] <= 1.0,
   event_denominators)
ck("robustness_hetero_event_after_excl", excl["event_remove_overexertion_and_exposure"]["test"]["p"] < 0.01)
ck("robustness_hetero_occ_after_excl", excl["occupation_remove_missing_gt30"]["test"]["p"] < 0.001)
ck("robustness_merge_small_occ_2_codes", len(merge_small["merged_codes"]) == 2,
   merge_small["merged_codes"])
ck("robustness_no_industry_missing_gt30_total100",
   excl["industry_missing_gt30_count_total100"] == 0)
ck("robustness_trend_excluding_2020", "2011_2022_exclude_2020" in trends_excl2020)

# ---------- external validation ----------
validation = json.load(open(os.path.join(STAGE1, "stage1_blsfw_validation.json"), encoding="utf-8"))
stage1_check = json.load(open(os.path.join(STAGE1, "stage1_blsfw_check.json"), encoding="utf-8"))
bls_pairs = []
for p in validation["external_anchors"]["bls_annual_pairs"]:
    y = str(p["year"])
    whc = int(meta["total"])  # placeholder only replaced below
    # read from annual panel to avoid relying on stage1 value
    row = next(r for r in annual if r["year"] == y)
    whc = i(row, "total")
    bls_pairs.append({"year": y, "niosh_whc": whc, "bls_published": p["bls_published"],
                      "match": whc == p["bls_published"]})
bls_annual = {"n_pairs": len(bls_pairs), "n_match": sum(1 for p in bls_pairs if p["match"]),
              "all_match": all(p["match"] for p in bls_pairs), "pairs": bls_pairs}
ck("external_bls_annual_12_of_12", bls_annual["n_match"] == 12 and bls_annual["all_match"])

event_expected = {
    "2016": {"1XXXXX": 866, "2XXXXX": 2083, "3XXXXX": 88, "4XXXXX": 849, "5XXXXX": 518, "6XXXXX": 761},
    "2017": {"1XXXXX": 807, "2XXXXX": 2077, "3XXXXX": 123, "4XXXXX": 887, "5XXXXX": 531, "6XXXXX": 695},
    "2019": {"1XXXXX": 761, "2XXXXX": 1904, "3XXXXX": 82, "4XXXXX": 870, "5XXXXX": 707, "6XXXXX": 703},
    "2020": {"1XXXXX": 705, "2XXXXX": 1778, "3XXXXX": 71, "4XXXXX": 805, "5XXXXX": 672, "6XXXXX": 716},
    "2021": {"1XXXXX": 761, "2XXXXX": 1982, "3XXXXX": 76, "4XXXXX": 850, "5XXXXX": 798, "6XXXXX": 705},
    "2022": {"1XXXXX": 849, "2XXXXX": 2066, "3XXXXX": 107, "4XXXXX": 865, "5XXXXX": 839, "6XXXXX": 738},
}
# For 2019 we do not have an external published anchor in stage1, so exclude it from the 30-item check.
event_anchor_years = ["2016", "2017", "2020", "2021", "2022"]
bls_event_checks = []
for y in event_anchor_years:
    actual = {t: raw_bins("time_event_" + t) for t in []}  # placeholder
    raw_event = raw_json("event_" + y)
    actual = {str(x.get("Id")): int(round(float(x.get("Value") or 0))) for x in raw_event.get("Series", [])}
    for code in ["1XXXXX", "2XXXXX", "3XXXXX", "4XXXXX", "5XXXXX", "6XXXXX"]:
        bls_event_checks.append({
            "year": y, "code": code,
            "whc": int(actual.get(code, 0)),
            "published": event_expected[y][code],
            "match": int(actual.get(code, 0)) == event_expected[y][code],
        })
bls_events = {"n_pairs": len(bls_event_checks),
              "n_match": sum(1 for p in bls_event_checks if p["match"]),
              "all_match": all(p["match"] for p in bls_event_checks),
              "pairs": bls_event_checks}
ck("external_bls_events_30_of_30", bls_events["n_match"] == 30 and bls_events["all_match"])

cpwr = validation["external_anchors"]["cpwr_bulletin"]
cpwr_path = os.path.join(ROOT, "论文流水线", "_src", "round019_blsfw", "_cache", "cpwr_march2024.pdf")
cpwr_sha = hashlib.sha256(open(cpwr_path, "rb").read()).hexdigest()
cpwr_compare = {
    "quote_chart9": cpwr["quote_chart9"],
    "quote_page4": cpwr["quote_page4"],
    "cpwr_file_sha256": cpwr_sha,
    "cpwr_file_sha_matches_stage1": cpwr_sha == cpwr["sha256"],
    "construction_industry_daytime_pct": key_bounds["construction_daytime"]["pct_known_window"],
    "construction_industry_daytime_bounds_all": [key_bounds["construction_daytime"]["pct_all_lower"],
                                                  key_bounds["construction_daytime"]["pct_all_upper"]],
    "falls_event_daytime_pct": key_bounds["falls_daytime"]["pct_known_window"],
    "falls_event_daytime_bounds_all": [key_bounds["falls_daytime"]["pct_all_lower"],
                                        key_bounds["falls_daytime"]["pct_all_upper"]],
    "national_daytime_pct": windows["daytime_0800_1559"]["pct_known"],
    "direction_consistent": (key_bounds["construction_daytime"]["pct_known_window"] > windows["daytime_0800_1559"]["pct_known"]
                             and key_bounds["falls_daytime"]["pct_known_window"] > windows["daytime_0800_1559"]["pct_known"]),
    "limitation": "CPWR reports a 10:00-12:59 peak from restricted-use CFOI. Public chart offers 4-hour bins only, so 10:00-12:59 cannot be isolated. Comparison is directional and uses construction industry (all events) and falls (all industries).",
}
ck("external_cpwr_sha_match", cpwr_compare["cpwr_file_sha_matches_stage1"])
ck("external_cpwr_direction", cpwr_compare["direction_consistent"])

refetch_path = os.path.join(STAGE2, "refetch_spotcheck.json")
refetch = json.load(open(refetch_path, encoding="utf-8")) if os.path.exists(refetch_path) else {"all_passed": False, "checks": []}
ck("external_refetch_all_passed", refetch.get("all_passed") is True)
external = {"bls_annual": bls_annual, "bls_events": bls_events, "cpwr": cpwr_compare, "refetch_spotcheck": refetch}

# final assertion summary
passed = sum(1 for a in assertions if a["pass"])
failed = sum(1 for a in assertions if not a["pass"])
print("assertions:", passed, "passed,", failed, "failed,", len(assertions), "total")
if failed:
    for a in assertions:
        if not a["pass"]:
            print("FAILED:", a)

results = {
    "generated": "2026-12-27",
    "task": "B-17 / round-019 候选 2 阶段 2 主分析",
    "source": "NIOSH WHC bls-fw (BLS CFOI 2011-2022)",
    "stage1_corrigenda": [
        {
            "issue": "2011-2019 pooled missing count and denominator in the Stage 1 brief",
            "stage1_value": "5,052 / 43,485 = 11.62%",
            "recomputed_value": "5,252 / 44,483 = 11.81%",
            "detail": "Summing the 2011-2019 annual rows gives 44,483 total deaths and 5,252 missing-time deaths. The 2020-2022 pooled figures (2,342 / 15,440 = 15.17%) are unchanged. Stage 1 main totals and the rest of the annual table are unaffected.",
        }
    ],
    "inputs": {"build_meta": "build_meta.json",
               "panels": [p["file"] for p in meta["panels"]],
               "raw_cache_extra": ["total_ind_*.json", "total_occ_*.json", "total_src_*.json",
                                   "event_2016/2017/2020/2021/2022.json", "ge_min_2020/2022.json",
                                   "year_2023_range.json", "year_2023_single.json", "time_2023_single.json"]},
    "integrity": integrity,
    "overall": overall,
    "heterogeneity": hetero,
    "missingness": missingness,
    "key_bounds": key_bounds,
    "bounds_summary": bounds_summary,
    "temporal": temporal,
    "measurement_audit": measurement_audit,
    "robustness": robustness,
    "external_validation": external,
    "assertions": {"total": len(assertions), "passed": passed, "failed": failed, "items": assertions},
}
out_path = os.path.join(STAGE2, "results_stage2.json")
with open(out_path, "w", encoding="utf-8") as fh:
    json.dump(results, fh, ensure_ascii=False, indent=1)
print("wrote", out_path, os.path.getsize(out_path), "bytes")
print("hetero:", {k: v["test"] for k, v in hetero.items()})
print("missing slope:", annual_slope, "period diff:", pm_diff)
print("key bounds:", {k: (v["pct_known_window"], v["pct_all_lower"], v["pct_all_upper"], v["extreme_position"])
                       for k, v in key_bounds.items()})
print("temporal:", {k: v["test"] if "test" in v else v for k, v in period_tests.items()})
print("filtered totals:", {k: v["diff_total"] for k, v in filtered_ge.items() if isinstance(v, dict) and "diff_total" in v})
if failed:
    raise SystemExit(1)
