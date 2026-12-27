# -*- coding: utf-8 -*-
"""round-019 候选 2 阶段 1 分析：
从 stage1_blsfw_check.json 计算时间分布、异质性检验、缺失审计、缺失上下界与时期比较，导出 CSV 与 JSON。
"""
import json, os, sys, csv, math
import numpy as np
from scipy import stats
sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
OUTDIR = os.path.join(BASE, "阶段1-B-职业伤害时点")
check = json.load(open(os.path.join(OUTDIR, "stage1_blsfw_check.json"), encoding="utf-8"))
TIME_IDS = ["I1X", "I2X", "I3X", "I4X", "I5X", "I6X"]

def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return None
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(100 * (centre - half), 2), round(100 * (centre + half), 2)]

def chi2_test(rows, cols):
    mat = np.array(rows, dtype=float)
    # drop all-zero columns
    keep = mat.sum(axis=0) > 0
    mat = mat[:, keep]
    chi2, p, dof, exp = stats.chi2_contingency(mat, correction=False)
    n = mat.sum()
    v = math.sqrt(chi2 / (n * (min(mat.shape) - 1))) if n and min(mat.shape) > 1 else None
    return {"chi2": round(float(chi2), 3), "df": int(dof), "p": float(f"{p:.6g}"),
            "n": int(n), "cramers_v": round(float(v), 4) if v is not None else None,
            "min_expected": round(float(exp.min()), 3)}

def ols_slope(xs, ys):
    xs = np.array(xs, dtype=float)
    ys = np.array(ys, dtype=float)
    n = len(xs)
    xm, ym = xs.mean(), ys.mean()
    sxx = ((xs - xm) ** 2).sum()
    b = ((xs - xm) * (ys - ym)).sum() / sxx
    a = ym - b * xm
    resid = ys - (a + b * xs)
    sse = (resid ** 2).sum()
    se = math.sqrt(sse / (n - 2) / sxx)
    t = b / se
    p = 2 * (1 - stats.t.cdf(abs(t), n - 2))
    return {"slope": float(f"{b:.5g}"), "se": float(f"{se:.5g}"), "t": round(float(t), 3),
            "p": float(f"{p:.6g}"), "n": n}

t = check["totals"]
total = t["total_2011_2022"]
known = t["time_known"]
missing = t["time_missing"]

# ---------- overall ----------
overall = []
for r in check["time_bins"]:
    overall.append({
        "id": r["id"], "short": r["short"], "label": r["label"], "n": r["n"],
        "pct_of_known": r["pct_of_known"], "ci95_wilson": r["ci95_wilson"],
        "pct_lower_bound_of_all": round(100.0 * r["n"] / total, 2),
        "pct_upper_bound_of_all": round(100.0 * (r["n"] + missing) / total, 2),
    })
day_known = sum(r["n"] for r in check["time_bins"] if r["id"] in ("I3X", "I4X"))
night_known = sum(r["n"] for r in check["time_bins"] if r["id"] in ("I1X", "I2X"))
evening_known = sum(r["n"] for r in check["time_bins"] if r["id"] in ("I5X", "I6X"))
overall_summary = {
    "total": total, "time_known": known, "time_missing": missing,
    "known_pct": round(100.0 * known / total, 2), "missing_pct": round(100.0 * missing / total, 2),
    "daytime_0800_1559": {"n": day_known, "pct_known": round(100.0 * day_known / known, 2),
                          "ci95_wilson": wilson(day_known, known),
                          "pct_all_lower": round(100.0 * day_known / total, 2),
                          "pct_all_upper": round(100.0 * (day_known + missing) / total, 2)},
    "night_0000_0759": {"n": night_known, "pct_known": round(100.0 * night_known / known, 2),
                        "ci95_wilson": wilson(night_known, known)},
    "evening_1600_2359": {"n": evening_known, "pct_known": round(100.0 * evening_known / known, 2),
                          "ci95_wilson": wilson(evening_known, known)},
    "late_evening_2000_2359": {"n": check["time_bins"][5]["n"],
                               "pct_known": check["time_bins"][5]["pct_of_known"],
                               "ci95_wilson": check["time_bins"][5]["ci95_wilson"]},
}

# ---------- heterogeneity ----------
hetero = {}
for name, key in [("event", "event_table"), ("industry", "industry_table"),
                  ("occupation", "occupation_table"), ("source", "source_table")]:
    rows = check[key]
    mat = [[r["bins"][t] for t in TIME_IDS] for r in rows if r["time_known"] > 0]
    n = sum(sum(x) for x in mat)
    hetero[name] = {"n_known": n, "groups": len(mat), "test": chi2_test(mat, TIME_IDS)}
    # per-group daytime windows
    g = []
    for r in rows:
        if r["time_known"] == 0:
            continue
        g.append({
            "code": r["code"], "label": r["label"], "total": r["total"], "known": r["time_known"],
            "missing": r["time_missing"], "missing_pct": r["missing_pct"],
            "share_0000_0759_pct": r["share_0000_0759_pct"],
            "share_0800_1559_pct": r["share_0800_1559_pct"],
            "share_1600_2359_pct": r["share_1600_2359_pct"],
            "bins_pct_known": r["bins_pct_known"],
            "ci95_daytime_0800_1559": wilson(r["bins"]["I3X"] + r["bins"]["I4X"], r["time_known"]),
        })
    hetero[name]["groups_detail"] = g

missing_tests = {}
for name, key in [("event", "event_table"), ("industry", "industry_table"),
                  ("occupation", "occupation_table"), ("source", "source_table")]:
    rows = check[key]
    mat = [[r["time_known"], r["time_missing"]] for r in rows if r["total"] > 0]
    missing_tests[name] = {"test_known_vs_missing": chi2_test(mat, ["known", "missing"]),
                           "n_total": sum(r["total"] for r in rows),
                           "n_known": sum(r["time_known"] for r in rows),
                           "n_missing": sum(r["time_missing"] for r in rows),
                           "missing_pct": round(100.0 * sum(r["time_missing"] for r in rows) / sum(r["total"] for r in rows), 2)}
# missing by year
yr_rows = check["year_table"]
missing_tests["year"] = {"test_known_vs_missing": chi2_test([[r["time_known"], r["time_missing"]] for r in yr_rows], ["known", "missing"])}

# key subgroup bounds
def bounds(row, windows):
    out = {}
    for wn, ids in windows.items():
        k = sum(row["bins"][i] for i in ids)
        out[wn] = {
            "n_known": k, "total": row["total"],
            "pct_known": round(100.0 * k / row["time_known"], 2) if row["time_known"] else None,
            "pct_lower_all": round(100.0 * k / row["total"], 2) if row["total"] else None,
            "pct_upper_all": round(100.0 * (k + row["time_missing"]) / row["total"], 2) if row["total"] else None,
            "pct_range_from_known_if_missing_uniform": round(100.0 * k / row["time_known"], 2) if row["time_known"] else None,
        }
    return out

WINDOWS = {"night_0000_0759": ["I1X", "I2X"], "daytime_0800_1559": ["I3X", "I4X"],
           "evening_1600_2359": ["I5X", "I6X"], "late_evening_2000_2359": ["I6X"]}
key_bounds = {}
for name, key, target_code, win in [
    ("construction_daytime", "industry_table", "GP2CON", "daytime_0800_1559"),
    ("transportation_night", "industry_table", "SP2TRW", "night_0000_0759"),
    ("retail_late_evening", "industry_table", "SP2RET", "late_evening_2000_2359"),
    ("violence_evening", "event_table", "1XXXXX", "evening_1600_2359"),
    ("falls_daytime", "event_table", "4XXXXX", "daytime_0800_1559"),
    ("exposure_daytime", "event_table", "5XXXXX", "daytime_0800_1559"),
]:
    row = [r for r in check[key] if r["code"] == target_code][0]
    key_bounds[name] = {"code": target_code, "label": row["label"], **bounds(row, WINDOWS)[win],
                        "missing_pct": row["missing_pct"], "total": row["total"]}

# ---------- temporal stability ----------
years = [r["year"] for r in yr_rows]
day_share = [r["daytime_08_16_pct"] for r in yr_rows]
miss_share = [r["missing_pct"] for r in yr_rows]
slope_day = ols_slope(years, day_share)
slope_miss = ols_slope(years, miss_share)
year_bins_counts = {r["year"]: r["bins"] for r in yr_rows}
def period_counts(ys):
    return {t: sum(year_bins_counts[y][t] for y in ys) for t in TIME_IDS}
p_11_19 = period_counts([str(y) for y in range(2011, 2020)])
p_20 = period_counts(["2020"])
p_21_22 = period_counts(["2021", "2022"])
p_20_22 = period_counts(["2020", "2021", "2022"])

def dist_test(a, b):
    mat = [[a[t] for t in TIME_IDS], [b[t] for t in TIME_IDS]]
    return chi2_test(mat, TIME_IDS)

period_tests = {
    "2011_2019_vs_2020_2022": dist_test(p_11_19, p_20_22),
    "2011_2019_vs_2020": dist_test(p_11_19, p_20),
    "2011_2019_vs_2021_2022": dist_test(p_11_19, p_21_22),
}
def period_summary(p):
    n = sum(p.values())
    return {"n_known": n, "bins": p, "pct": {t: round(100.0 * p[t] / n, 2) for t in TIME_IDS},
            "daytime_0800_1559_pct": round(100.0 * (p["I3X"] + p["I4X"]) / n, 2),
            "night_0000_0759_pct": round(100.0 * (p["I1X"] + p["I2X"]) / n, 2)}
temporal = {
    "daytime_share_linear_trend": slope_day,
    "missing_share_linear_trend": slope_miss,
    "periods": {"2011_2019": period_summary(p_11_19), "2020": period_summary(p_20),
                "2021_2022": period_summary(p_21_22)},
    "period_tests": period_tests,
}

# ---------- top subgroup highlights ----------
def rank_table(key, metric, n_min=100, top=8):
    rows = [r for r in check[key] if r["total"] >= n_min and r["time_known"] > 0]
    rows = sorted(rows, key=lambda r: r[metric], reverse=True)
    return [{"code": r["code"], "label": r["label"], "total": r["total"], "time_known": r["time_known"],
             "missing_pct": r["missing_pct"], metric: r[metric]} for r in rows[:top]]
highlights = {
    "industry_daytime_top": rank_table("industry_table", "share_0800_1559_pct"),
    "industry_night_top": rank_table("industry_table", "share_0000_0759_pct"),
    "industry_late_evening_top": rank_table("industry_table", "share_2000_2359_pct") if False else
        [{"code": r["code"], "label": r["label"], "total": r["total"], "time_known": r["time_known"],
          "missing_pct": r["missing_pct"], "share_2000_2359_pct": r["bins_pct_known"]["I6X"]}
         for r in sorted([r for r in check["industry_table"] if r["total"] >= 100 and r["time_known"] > 0],
                         key=lambda r: r["bins_pct_known"]["I6X"], reverse=True)[:8]],
    "occupation_daytime_top": rank_table("occupation_table", "share_0800_1559_pct"),
    "occupation_night_top": rank_table("occupation_table", "share_0000_0759_pct"),
    "missing_industry_top": sorted([r for r in check["industry_table"] if r["total"] >= 100],
                                   key=lambda r: r["missing_pct"], reverse=True)[:8],
    "missing_occupation_top": sorted([r for r in check["occupation_table"] if r["total"] >= 100],
                                     key=lambda r: r["missing_pct"], reverse=True)[:8],
}

# ---------- external ----------
ext = check["external_validation"]
external_summary = {
    "bls_annual_totals_match": ext["bls_annual_totals"]["annual_match_all"],
    "bls_annual_pairs_match": sum(1 for p in ext["bls_annual_totals"]["pairs"] if p["match"]),
    "bls_events_2020_match": (check["year_events"]["2020"]["2XXXXX"] == 1778 and check["year_events"]["2020"]["1XXXXX"] == 705),
    "bls_events_2021_match": (check["year_events"]["2021"]["2XXXXX"] == 1982 and check["year_events"]["2021"]["1XXXXX"] == 761),
    "bls_events_2022_match": (check["year_events"]["2022"]["2XXXXX"] == 2066 and check["year_events"]["2022"]["1XXXXX"] == 849),
    "cpwr_anchor": ext["cpwr_2024_data_bulletin"]["quote_chart9"],
    "coverage_gaps_2011_2019": {
        "industry": {r["year"]: r["gap"] for r in check["industry_year_coverage"] if int(r["year"]) <= 2019},
        "occupation": {r["year"]: r["gap"] for r in check["occupation_year_coverage"] if int(r["year"]) <= 2019},
    },
    "coverage_gaps_2020_2022": {
        "industry": {r["year"]: r["gap"] for r in check["industry_year_coverage"] if int(r["year"]) >= 2020},
        "occupation": {r["year"]: r["gap"] for r in check["occupation_year_coverage"] if int(r["year"]) >= 2020},
    },
}

out = {
    "generated": "2026-12-27", "task": "B-16 / round-019 候选 2 阶段 1 分析",
    "inputs": "stage1_blsfw_check.json",
    "overall": overall_summary, "overall_bins": overall,
    "heterogeneity": hetero, "missingness_tests": missing_tests,
    "key_subgroup_bounds": key_bounds, "temporal": temporal,
    "highlights": highlights, "external_summary": external_summary,
    "caveats": [
        "All shares are counts among known-time deaths; no exposure denominator (worker-hours by time of day) is available, so shares are not risk rates.",
        "Time of incident is available only in six 4-hour bins and missing for 7,594 of 59,923 deaths (12.67%); missingness is strongly patterned (event missing 4.38%-77.30%).",
        "The public chart API shows cross-chart inconsistencies: event-filtered time counts sum 52,076 vs 52,329 overall known-time; industry categories sum 59,016 vs 59,923; filtered T=GE does not reproduce T=1 industry totals (mining 1,120 vs 1,539). Stage 2 must report these and use chart totals as denominators with sensitivity.",
        "Industry/occupation category coverage drops sharply in 2020-2022 (industry gap 266/302/316 vs <=8 in 2011-2019; occupation gap 65/71/66 vs <=9), coincident with CFOI disclosure methodology modernization starting 2019 (per BLS 2022 release technical notes); causal attribution is not possible from these aggregates.",
        "NIOSH WHC bls-fw covers 2011-2022 only; 2023+ not available in this interface.",
    ],
}

jp = os.path.join(OUTDIR, "stage1_blsfw_analysis.json")
open(jp, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))

# ---------- CSV exports ----------
def write_csv(path, header, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)

write_csv(os.path.join(OUTDIR, "blsfw_time_bins.csv"),
          ["id", "short", "label", "n", "pct_of_known", "ci_low", "ci_high", "pct_all_lower", "pct_all_upper"],
          [[r["id"], r["short"], r["label"], r["n"], r["pct_of_known"],
            r["ci95_wilson"][0], r["ci95_wilson"][1], r["pct_lower_bound_of_all"], r["pct_upper_bound_of_all"]] for r in overall])

write_csv(os.path.join(OUTDIR, "blsfw_annual_series.csv"),
          ["year", "total", "time_known", "time_missing", "missing_pct", "I1X", "I2X", "I3X", "I4X", "I5X", "I6X",
           "daytime_0800_1559", "daytime_0800_1559_pct"],
          [[r["year"], r["total"], r["time_known"], r["time_missing"], r["missing_pct"],
            r["bins"]["I1X"], r["bins"]["I2X"], r["bins"]["I3X"], r["bins"]["I4X"], r["bins"]["I5X"], r["bins"]["I6X"],
            r["daytime_08_16"], r["daytime_08_16_pct"]] for r in yr_rows])

for fn, key in [("blsfw_event_time.csv", "event_table"), ("blsfw_industry_time.csv", "industry_table"),
                ("blsfw_occupation_time.csv", "occupation_table"), ("blsfw_source_time.csv", "source_table")]:
    rows = []
    for r in check[key]:
        rows.append([r["code"], r["label"], r["total"], r["time_known"], r["time_missing"], r["missing_pct"],
                     r["bins"]["I1X"], r["bins"]["I2X"], r["bins"]["I3X"], r["bins"]["I4X"], r["bins"]["I5X"], r["bins"]["I6X"],
                     r["bins_pct_known"]["I1X"], r["bins_pct_known"]["I2X"], r["bins_pct_known"]["I3X"],
                     r["bins_pct_known"]["I4X"], r["bins_pct_known"]["I5X"], r["bins_pct_known"]["I6X"],
                     r["share_0000_0759_pct"], r["share_0800_1559_pct"], r["share_1600_2359_pct"]])
    write_csv(os.path.join(OUTDIR, fn),
              ["code", "label", "total", "time_known", "time_missing", "missing_pct", "I1X", "I2X", "I3X", "I4X", "I5X", "I6X",
               "pct_I1X", "pct_I2X", "pct_I3X", "pct_I4X", "pct_I5X", "pct_I6X",
               "share_0000_0759_pct", "share_0800_1559_pct", "share_1600_2359_pct"], rows)

print("wrote", jp, os.path.getsize(jp), "bytes")
print("overall daytime pct", overall_summary["daytime_0800_1559"]["pct_known"],
      "bounds all", overall_summary["daytime_0800_1559"]["pct_all_lower"], overall_summary["daytime_0800_1559"]["pct_all_upper"])
print("hetero event", hetero["event"]["test"])
print("hetero industry", hetero["industry"]["test"])
print("hetero occupation", hetero["occupation"]["test"])
print("hetero source", hetero["source"]["test"])
print("missing event test", missing_tests["event"]["test_known_vs_missing"])
print("missing year test", missing_tests["year"]["test_known_vs_missing"])
print("day trend", slope_day, "missing trend", slope_miss)
print("key bounds construction", key_bounds["construction_daytime"])
print("key bounds transportation", key_bounds["transportation_night"])
print("key bounds violence", key_bounds["violence_evening"])
print("period tests", period_tests)
print("top industry daytime", [(x["label"][:30], x["share_0800_1559_pct"]) for x in highlights["industry_daytime_top"][:5]])
print("top ind night", [(x["label"][:30], x["share_0000_0759_pct"]) for x in highlights["industry_night_top"][:5]])
print("top occ daytime", [(x["label"][:30], x["share_0800_1559_pct"]) for x in highlights["occupation_daytime_top"][:5]])
print("missing ind top", [(x["label"][:25], x["missing_pct"]) for x in highlights["missing_industry_top"][:5]])
print("missing occ top", [(x["label"][:25], x["missing_pct"]) for x in highlights["missing_occupation_top"][:5]])
