# -*- coding: utf-8 -*-
"""B-17 stage 2 independent verification.

Parses raw cached JSON responses directly. Does not import the main analysis
script, does not read derived CSV panels, and does not use intermediate values
from the main analysis for computation. Compares recomputed values with
results_stage2.json.
"""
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
CACHE = os.path.join(ROOT, "论文流水线", "_src", "round019_blsfw", "_cache", "api")
STAGE2 = os.path.join(ROOT, "论文流水线", "阶段2-B-职业伤害时点")
STAGE1 = os.path.join(ROOT, "论文流水线", "阶段1-B-职业伤害时点")
RESULTS = json.load(open(os.path.join(STAGE2, "results_stage2.json"), encoding="utf-8"))

TIME_IDS = ["I1X", "I2X", "I3X", "I4X", "I5X", "I6X"]
WINDOWS = {
    "night_0000_0759": ["I1X", "I2X"],
    "daytime_0800_1559": ["I3X", "I4X"],
    "evening_1600_2359": ["I5X", "I6X"],
    "late_evening_2000_2359": ["I6X"],
}
EVENTS = ["1XXXXX", "2XXXXX", "3XXXXX", "4XXXXX", "5XXXXX", "6XXXXX", "7XXXXX"]
INDUSTRIES = ["GP2AFH", "GP2MIN", "GP2CON", "GP2MFG", "SP2UTL", "SP2WHT", "SP2RET", "SP2TRW",
              "SP2INF", "SP2FIN", "SP2RRL", "SP2PST", "SP2MCE", "SP2ADW", "SP2EDS", "SP2HSA",
              "SP2AER", "SP2AFS", "SP2OTS", "SP2PAD"]
OCCUPATIONS = ["11XXXX", "13XXXX", "15XXXX", "17XXXX", "19XXXX", "21XXXX", "23XXXX", "25XXXX",
               "27XXXX", "29XXXX", "31XXXX", "33XXXX", "35XXXX", "37XXXX", "39XXXX", "41XXXX",
               "43XXXX", "45XXXX", "47XXXX", "49XXXX", "51XXXX", "53XXXX", "55XXXX"]
SOURCES = ["1XXXXX", "2XXXXX", "3XXXXX", "4XXXXX", "5XXXXX", "6XXXXX", "7XXXXX", "8XXXXX", "9XXXXX"]
CHECKS = []


def ck(cid, cond, detail=None):
    CHECKS.append({"id": cid, "pass": bool(cond), "detail": detail})
    if not cond:
        print("FAIL", cid, detail)


def eq(cid, got, exp, tol=0.0):
    if isinstance(got, (str, list)) or isinstance(exp, (str, list)):
        ok = got == exp
    elif exp is None or got is None:
        ok = got is exp
    elif isinstance(exp, int) and not isinstance(exp, bool):
        ok = int(round(float(got))) == exp
    else:
        ok = abs(float(got) - float(exp)) <= tol
    ck(cid, ok, {"got": got, "expected": exp})


def raw(name):
    with open(os.path.join(CACHE, name + ".json"), "rb") as fh:
        return json.loads(fh.read().decode("utf-8-sig"))


def iv(obj, key=None):
    if key is None:
        return int(round(float(obj)))
    return int(round(float(obj.get(key) or 0)))


def smap(obj):
    return {str(x.get("Id")): x.get("Value") for x in obj.get("Series", [])}


def ibins(name):
    m = smap(raw(name))
    return {t: int(round(float(m.get(t) or 0))) for t in TIME_IDS}


def wilson(k, n):
    z = 1.959963984540054
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(100 * (c - h), 2), round(100 * (c + h), 2)]


def chi(mat):
    chi2, p, dof, exp = stats.chi2_contingency(np.array(mat, float), correction=False)
    n = float(np.array(mat, float).sum())
    v = math.sqrt(chi2 / (n * (min(np.array(mat).shape) - 1)))
    return {"chi2": round(float(chi2), 3), "df": int(dof), "p": float(p),
            "n": int(n), "v": round(float(v), 4)}


def ols(xs, ys):
    xs = np.array(xs, float)
    ys = np.array(ys, float)
    res = stats.linregress(xs, ys)
    n = len(xs)
    se = float(res.stderr)
    t = float(res.slope / se)
    p = float(2 * stats.t.sf(abs(t), n - 2))
    tc = float(stats.t.ppf(0.975, n - 2))
    return {"slope": round(float(res.slope), 4), "se": round(se, 4), "t": round(t, 3),
            "p": p, "ci": [round(float(res.slope - tc * se), 4),
                           round(float(res.slope + tc * se), 4)], "r2": round(float(res.rvalue ** 2), 4),
            "n": n}


def cmp_p(cid, got, exp):
    if exp == 0:
        ck(cid, got < 1e-250, {"got": got, "expected": exp})
    else:
        ok = abs(got - exp) <= max(1e-9, abs(exp) * 1e-4)
        ck(cid, ok, {"got": got, "expected": exp})


# ---------- raw base ----------
YM = {str(y): iv(smap(raw("year_all"))[str(y)]) for y in range(2011, 2023)}
TOTAL = sum(YM.values())
TB = ibins("time_all")
KNOWN = sum(TB.values())
MISSING = TOTAL - KNOWN
ck("base_years_12", len(YM) == 12)
eq("base_total", TOTAL, 59923)
eq("base_known", KNOWN, 52329)
eq("base_missing", MISSING, 7594)
eq("base_known_plus_missing", KNOWN + MISSING, TOTAL)

# compare yearly totals and all 6 bins per year
for idx, y in enumerate([str(v) for v in range(2011, 2023)]):
    eq(f"year_total_{y}", YM[y], RESULTS["temporal"]["yearly"][idx]["total"])
    yb = ibins("time_" + y)
    for t in TIME_IDS:
        eq(f"year_bin_{y}_{t}", yb[t], RESULTS["temporal"]["yearly"][idx]["bins"][t])
    eq(f"year_known_{y}", sum(yb.values()), RESULTS["temporal"]["yearly"][idx]["time_known"])
    eq(f"year_missing_{y}", YM[y] - sum(yb.values()), RESULTS["temporal"]["yearly"][idx]["time_missing"])

for r in RESULTS["overall"]["bins"]:
    eq("overall_bin_" + r["id"], TB[r["id"]], r["n"])
    eq("overall_bin_pct_" + r["id"], round(100 * TB[r["id"]] / KNOWN, 2), r["pct_known"], 0.011)
    eq("overall_bin_ci_low_" + r["id"], wilson(TB[r["id"]], KNOWN)[0], r["ci95_wilson"][0], 0.011)
    eq("overall_bin_ci_high_" + r["id"], wilson(TB[r["id"]], KNOWN)[1], r["ci95_wilson"][1], 0.011)

# overall windows
for wn, ids in WINDOWS.items():
    n = sum(TB[t] for t in ids)
    eq("overall_window_n_" + wn, n, RESULTS["overall"]["windows"][wn]["n"])
    eq("overall_window_pct_" + wn, round(100 * n / KNOWN, 2), RESULTS["overall"]["windows"][wn]["pct_known"], 0.011)
    eq("overall_window_lo_" + wn, round(100 * n / TOTAL, 2), RESULTS["overall"]["windows"][wn]["pct_all_lower"], 0.011)
    eq("overall_window_hi_" + wn, round(100 * (n + MISSING) / TOTAL, 2),
       RESULTS["overall"]["windows"][wn]["pct_all_upper"], 0.011)

# ---------- dimension raw rows ----------
def build_rows(chart_file, time_prefix, codes):
    chart = {str(k): int(round(float(v or 0))) for k, v in smap(raw(chart_file)).items()}
    rows = []
    for c in codes:
        b = ibins(time_prefix + c)
        tot = int(chart.get(c, 0))
        k = sum(b.values())
        rows.append({"code": c, "total": tot, "known": k, "missing": tot - k,
                     "missing_pct": round(100 * (tot - k) / tot, 2) if tot else None,
                     "bins": b})
    return rows

ROWS = {
    "event": build_rows("event_all", "time_event_", EVENTS),
    "industry": build_rows("chart_T_1", "time_ind_", INDUSTRIES),
    "occupation": build_rows("chart_T_O", "time_occ_", OCCUPATIONS),
    "source": build_rows("chart_T_S", "time_src_", SOURCES),
}

# compare every group total/known/missing/missing_pct against results detail
for dim, rows in ROWS.items():
    detail = {d["code"]: d for d in RESULTS["missingness"]["by_dimension"][dim]["groups_detail"]}
    for r in rows:
        eq(f"{dim}_total_{r['code']}", r["total"], detail[r["code"]]["total"])
        eq(f"{dim}_known_{r['code']}", r["known"], detail[r["code"]]["time_known"])
        eq(f"{dim}_missing_{r['code']}", r["missing"], detail[r["code"]]["time_missing"])
        eq(f"{dim}_missing_pct_{r['code']}", r["missing_pct"], detail[r["code"]]["missing_pct"], 0.011)

# ---------- heterogeneity ----------
for dim, rows in ROWS.items():
    mat = [[r["bins"][t] for t in TIME_IDS] for r in rows]
    h = chi(mat)
    expect = RESULTS["heterogeneity"][dim]["test"]
    eq(f"hetero_{dim}_n", h["n"], expect["n"])
    eq(f"hetero_{dim}_chi2", h["chi2"], expect["chi2"], 0.011)
    eq(f"hetero_{dim}_df", h["df"], expect["df"])
    eq(f"hetero_{dim}_v", h["v"], expect["cramers_v"], 0.0002)
    cmp_p(f"hetero_{dim}_p", h["p"], expect["p"])

# ---------- missingness tests ----------
for dim, rows in ROWS.items():
    mat = [[r["known"], r["missing"]] for r in rows]
    h = chi(mat)
    expect = RESULTS["missingness"]["by_dimension"][dim]["test_known_vs_missing"]
    eq(f"missing_test_{dim}_chi2", h["chi2"], expect["chi2"], 0.011)
    eq(f"missing_test_{dim}_df", h["df"], expect["df"])
    eq(f"missing_test_{dim}_v", h["v"], expect["cramers_v"], 0.0002)
    cmp_p(f"missing_test_{dim}_p", h["p"], expect["p"])
    eq(f"missing_test_{dim}_n", h["n"], expect["n"])

# annual missing slope
years_num = [2011 + k for k in range(12)]
miss_pct = [round(100 * (YM[str(y)] - sum(ibins("time_" + str(y)).values())) / YM[str(y)], 2)
            for y in years_num]
sl = ols(years_num, miss_pct)
expect_sl = RESULTS["missingness"]["annual_trend"]
eq("missing_slope", sl["slope"], expect_sl["slope"], 0.0002)
eq("missing_slope_se", sl["se"], expect_sl["se"], 0.0002)
eq("missing_slope_t", sl["t"], expect_sl["t"], 0.001)
eq("missing_slope_ci_low", sl["ci"][0], expect_sl["ci95"][0], 0.0002)
eq("missing_slope_ci_high", sl["ci"][1], expect_sl["ci95"][1], 0.0002)
eq("missing_slope_r2", sl["r2"], expect_sl["r2"], 0.0002)
cmp_p("missing_slope_p", sl["p"], expect_sl["p"])

pre_tot = sum(YM[str(y)] for y in range(2011, 2020))
pre_known = sum(sum(ibins("time_" + str(y)).values()) for y in range(2011, 2020))
post_tot = sum(YM[str(y)] for y in range(2020, 2023))
post_known = sum(sum(ibins("time_" + str(y)).values()) for y in range(2020, 2023))
eq("missing_pre_total", pre_tot, RESULTS["missingness"]["period_2011_2019"]["total"])
eq("missing_pre_known", pre_known, RESULTS["missingness"]["period_2011_2019"]["time_known"])
eq("missing_pre_missing", pre_tot - pre_known, RESULTS["missingness"]["period_2011_2019"]["time_missing"])
eq("missing_pre_pct", round(100 * (pre_tot - pre_known) / pre_tot, 2),
   RESULTS["missingness"]["period_2011_2019"]["missing_pct"], 0.011)
eq("missing_post_total", post_tot, RESULTS["missingness"]["period_2020_2022"]["total"])
eq("missing_post_known", post_known, RESULTS["missingness"]["period_2020_2022"]["time_known"])
eq("missing_post_missing", post_tot - post_known, RESULTS["missingness"]["period_2020_2022"]["time_missing"])
eq("missing_post_pct", round(100 * (post_tot - post_known) / post_tot, 2),
   RESULTS["missingness"]["period_2020_2022"]["missing_pct"], 0.011)
p1 = (post_tot - post_known) / post_tot
p2 = (pre_tot - pre_known) / pre_tot
diff = 100 * (p1 - p2)
eq("missing_period_diff", round(diff, 2),
   RESULTS["missingness"]["period_diff_2020_2022_minus_2011_2019"]["diff_pp"], 0.011)

# ---------- key bounds ----------
WIN_COL = {
    "night_0000_0759": ("night_n", "night_pct", "night_ci_low", "night_ci_high"),
    "daytime_0800_1559": ("day_n", "day_pct", "day_ci_low", "day_ci_high"),
    "evening_1600_2359": ("eve_n", "eve_pct", "eve_ci_low", "eve_ci_high"),
    "late_evening_2000_2359": ("late_n", "late_pct", "late_ci_low", "late_ci_high"),
}
KEY = {
    "construction_daytime": ("industry", "GP2CON", "daytime_0800_1559"),
    "falls_daytime": ("event", "4XXXXX", "daytime_0800_1559"),
    "exposure_daytime": ("event", "5XXXXX", "daytime_0800_1559"),
    "transportation_night": ("industry", "SP2TRW", "night_0000_0759"),
    "retail_late_evening": ("industry", "SP2RET", "late_evening_2000_2359"),
    "accommodation_late_evening": ("industry", "SP2AFS", "late_evening_2000_2359"),
    "violence_evening": ("event", "1XXXXX", "evening_1600_2359"),
    "health_care_night": ("industry", "SP2HSA", "night_0000_0759"),
}
NAT = {wn: round(100 * sum(TB[t] for t in ids) / KNOWN, 2) for wn, ids in WINDOWS.items()}
for name, (dim, code, wn) in KEY.items():
    r = next(x for x in ROWS[dim] if x["code"] == code)
    ids = WINDOWS[wn]
    n = sum(r["bins"][t] for t in ids)
    lo = round(100 * n / r["total"], 2)
    hi = round(100 * (n + r["missing"]) / r["total"], 2)
    if lo > NAT[wn]:
        pos = "above_robust"
    elif hi < NAT[wn]:
        pos = "below_robust"
    else:
        pos = "crosses_national"
    e = RESULTS["key_bounds"][name]
    eq("key_" + name + "_total", r["total"], e["total"])
    eq("key_" + name + "_known", r["known"], e["time_known"])
    eq("key_" + name + "_missing", r["missing"], e["time_missing"])
    eq("key_" + name + "_n", n, e["n_known_window"])
    eq("key_" + name + "_pct", round(100 * n / r["known"], 2), e["pct_known_window"], 0.011)
    eq("key_" + name + "_ci_lo", wilson(n, r["known"])[0], e["ci95_wilson"][0], 0.011)
    eq("key_" + name + "_ci_hi", wilson(n, r["known"])[1], e["ci95_wilson"][1], 0.011)
    eq("key_" + name + "_lower_all", lo, e["pct_all_lower"], 0.011)
    eq("key_" + name + "_upper_all", hi, e["pct_all_upper"], 0.011)
    eq("key_" + name + "_diff", round(round(100 * n / r["known"], 2) - NAT[wn], 2),
       e["diff_vs_national_pp"], 0.011)
    eq("key_" + name + "_position", pos, e["extreme_position"])

# ---------- temporal ----------
def pstats(years_):
    bins = {t: sum(ibins("time_" + str(y))[t] for y in years_) for t in TIME_IDS}
    n = sum(bins.values())
    return {"n": n, "bins": bins,
            "pct": {t: round(100 * bins[t] / n, 2) for t in TIME_IDS},
            "day": round(100 * (bins["I3X"] + bins["I4X"]) / n, 2),
            "night": round(100 * (bins["I1X"] + bins["I2X"]) / n, 2),
            "eve": round(100 * (bins["I5X"] + bins["I6X"]) / n, 2)}

periods = {
    "2011_2019": pstats(range(2011, 2020)),
    "2020": pstats([2020]),
    "2021_2022": pstats([2021, 2022]),
    "2020_2022": pstats([2020, 2021, 2022]),
}
for name, p in periods.items():
    e = RESULTS["temporal"]["periods"][name]
    eq("period_" + name + "_n", p["n"], e["n_known"])
    for t in TIME_IDS:
        eq("period_" + name + "_bin_" + t, p["bins"][t], e["bins"][t])
        eq("period_" + name + "_pct_" + t, p["pct"][t], e["pct"][t], 0.011)
    eq("period_" + name + "_day", p["day"], e["daytime_0800_1559_pct"], 0.011)
    eq("period_" + name + "_night", p["night"], e["night_0000_0759_pct"], 0.011)
    eq("period_" + name + "_eve", p["eve"], e["evening_1600_2359_pct"], 0.011)

def dtest(a, b):
    return chi([[a["bins"][t] for t in TIME_IDS], [b["bins"][t] for t in TIME_IDS]])

for test_name, a, b in [
    ("2011_2019_vs_2020_2022", periods["2011_2019"], periods["2020_2022"]),
    ("2011_2019_vs_2020", periods["2011_2019"], periods["2020"]),
    ("2011_2019_vs_2021_2022", periods["2011_2019"], periods["2021_2022"]),
]:
    h = dtest(a, b)
    e = RESULTS["temporal"]["period_tests"][test_name]
    eq("period_test_" + test_name + "_chi2", h["chi2"], e["chi2"], 0.011)
    eq("period_test_" + test_name + "_df", h["df"], e["df"])
    eq("period_test_" + test_name + "_v", h["v"], e["cramers_v"], 0.0002)
    cmp_p("period_test_" + test_name + "_p", h["p"], e["p"])

day_years = [round(100 * (ibins("time_" + str(y))["I3X"] + ibins("time_" + str(y))["I4X"])
                   / sum(ibins("time_" + str(y)).values()), 2) for y in years_num]
day_sl = ols(years_num, day_years)
e = RESULTS["temporal"]["annual_trends"]["daytime_share"]
eq("trend_day_slope", day_sl["slope"], e["slope"], 0.0002)
eq("trend_day_se", day_sl["se"], e["se"], 0.0002)
eq("trend_day_ci_lo", day_sl["ci"][0], e["ci95"][0], 0.0002)
eq("trend_day_ci_hi", day_sl["ci"][1], e["ci95"][1], 0.0002)
cmp_p("trend_day_p", day_sl["p"], e["p"])

# trend excluding 2020
for name, ys in [
    ("2011_2022", years_num),
    ("2011_2019", list(range(2011, 2020))),
    ("2011_2022_exclude_2020", [y for y in years_num if y != 2020]),
    ("2011_2019_plus_2021_2022", [y for y in years_num if y != 2020]),
]:
    d = [round(100 * (ibins("time_" + str(y))["I3X"] + ibins("time_" + str(y))["I4X"])
               / sum(ibins("time_" + str(y)).values()), 2) for y in ys]
    m = [round(100 * (YM[str(y)] - sum(ibins("time_" + str(y)).values())) / YM[str(y)], 2) for y in ys]
    dsl, msl = ols(ys, d), ols(ys, m)
    e = RESULTS["robustness"]["trend_excluding_2020"][name]
    eq("trend_excl_" + name + "_n", len(ys), e["n"])
    eq("trend_excl_" + name + "_day_slope", dsl["slope"], e["daytime_share"]["slope"], 0.0002)
    eq("trend_excl_" + name + "_day_p", dsl["p"], e["daytime_share"]["p"], max(1e-9, abs(e["daytime_share"]["p"]) * 1e-4))
    eq("trend_excl_" + name + "_miss_slope", msl["slope"], e["missing_share"]["slope"], 0.0002)
    eq("trend_excl_" + name + "_miss_p", msl["p"], e["missing_share"]["p"], max(1e-9, abs(e["missing_share"]["p"]) * 1e-4))

# ---------- measurement audit ----------
for dim, rows in ROWS.items():
    e = RESULTS["measurement_audit"]["cross_chart"][dim]
    eq("cross_" + dim + "_chart_sum", sum(r["total"] for r in rows), e["chart_sum"])
    eq("cross_" + dim + "_gap", TOTAL - sum(r["total"] for r in rows), e["gap_vs_total"])
    eq("cross_" + dim + "_known_sum", sum(r["known"] for r in rows), e["known_sum"])
    eq("cross_" + dim + "_known_residual", KNOWN - sum(r["known"] for r in rows), e["known_residual_vs_overall"])

# year coverage from raw
ind_year = {stra: sum(int(round(float(v or 0))) for v in smap(raw("t1_" + stra)).values())
            for stra in [str(y) for y in years_num]}
occ_year = {stra: sum(int(round(float(v or 0))) for v in smap(raw("to_" + stra)).values())
            for stra in [str(y) for y in years_num]}
for y in [str(v) for v in years_num]:
    e = next(x for x in RESULTS["measurement_audit"]["year_coverage"]["2011_2019"]["industry"]["gap_by_year"].items()
             if x[0] == y) if int(y) <= 2019 else None
    eq("year_cov_ind_" + y, YM[y] - ind_year[y],
       RESULTS["measurement_audit"]["year_coverage"]["2011_2019" if int(y) <= 2019 else "2020_2022"]["industry"]["gap_by_year"][y])
    eq("year_cov_occ_" + y, YM[y] - occ_year[y],
       RESULTS["measurement_audit"]["year_coverage"]["2011_2019" if int(y) <= 2019 else "2020_2022"]["occupation"]["gap_by_year"][y])
eq("year_cov_ind_pre_total", sum(YM[str(y)] - ind_year[str(y)] for y in range(2011, 2020)),
   RESULTS["measurement_audit"]["year_coverage"]["2011_2019"]["industry"]["gap_total"])
eq("year_cov_occ_pre_total", sum(YM[str(y)] - occ_year[str(y)] for y in range(2011, 2020)),
   RESULTS["measurement_audit"]["year_coverage"]["2011_2019"]["occupation"]["gap_total"])
eq("year_cov_ind_post_total", sum(YM[str(y)] - ind_year[str(y)] for y in range(2020, 2023)),
   RESULTS["measurement_audit"]["year_coverage"]["2020_2022"]["industry"]["gap_total"])
eq("year_cov_occ_post_total", sum(YM[str(y)] - occ_year[str(y)] for y in range(2020, 2023)),
   RESULTS["measurement_audit"]["year_coverage"]["2020_2022"]["occupation"]["gap_total"])

# filtered GE: compare each detail row
for dim, prefix, codes in [("industry", "total_ind_", INDUSTRIES),
                           ("occupation", "total_occ_", OCCUPATIONS),
                           ("source", "total_src_", SOURCES)]:
    detail = {d["code"]: d for d in RESULTS["measurement_audit"]["filtered_gender_chart"][dim]["detail"]}
    for c in codes:
        flt = sum(int(round(float(x.get("Value") or 0))) for x in raw(prefix + c).get("Series", []))
        eq("filt_" + dim + "_" + c + "_sum", flt, detail[c]["filtered_total"])
        eq("filt_" + dim + "_" + c + "_diff", flt - detail[c]["chart_total"], detail[c]["diff"])
    e = RESULTS["measurement_audit"]["filtered_gender_chart"][dim]
    eq("filt_" + dim + "_total_diff", sum(detail[c]["filtered_total"] - detail[c]["chart_total"] for c in codes), e["diff_total"])
    eq("filt_" + dim + "_n_diff", sum(1 for c in codes if detail[c]["diff"] != 0), e["n_groups_differing"])
eq("filt_mining_2020_empty", len(raw("ge_min_2020").get("Series", [])), 0)
eq("filt_mining_2022_empty", len(raw("ge_min_2022").get("Series", [])), 0)

# dimension coverage from raw
dim_map = {
    "sex": "dim_sex", "age": "dim_age", "worker_status": "dim_worker_status",
    "worker_activity": "dim_worker_activity", "worker_location": "dim_worker_location",
    "race": "dim_race", "ownership": "dim_ownership", "nature": "dim_nature",
    "part_of_body": "dim_part_of_body", "government_industry": "dim_government_industry",
    "private_industry": "dim_private_industry",
}
for dim, fname in dim_map.items():
    m = smap(raw(fname))
    s = sum(int(round(float(v or 0))) for v in m.values())
    e = RESULTS["measurement_audit"]["dimension_coverage"][dim]
    eq("dimcov_" + dim + "_sum", s, e["sum"])
    eq("dimcov_" + dim + "_gap", TOTAL - s, e["gap_vs_total"])
    eq("dimcov_" + dim + "_groups", len(m), e["groups"])

# ---------- robustness: event denominators ----------
ek_total = sum(sum(r["bins"].values()) for r in ROWS["event"])
resid = KNOWN - ek_total
bin_share = {t: TB[t] / KNOWN for t in TIME_IDS}
for r in ROWS["event"]:
    e = next(x for x in RESULTS["robustness"]["event_denominators"]["rows"] if x["code"] == r["code"])
    ek = r["known"]
    extra = resid * ek / ek_total
    for wn, ids in WINDOWS.items():
        n = sum(r["bins"][t] for t in ids)
        extra_w = extra * sum(bin_share[t] for t in ids)
        eq("eventden_" + r["code"] + "_" + wn + "_within", round(100 * n / ek, 2),
           e["windows"][wn]["pct_event_known_within_event"], 0.011)
        eq("eventden_" + r["code"] + "_" + wn + "_realloc", round(100 * (n + extra_w) / (ek + extra), 2),
           e["windows"][wn]["pct_reallocated_within_event"], 0.011)
eq("eventden_max_realloc", round(max(abs(
    e["windows"][wn]["pct_event_known_within_event"] - e["windows"][wn]["pct_reallocated_within_event"])
    for e in RESULTS["robustness"]["event_denominators"]["rows"] for wn in WINDOWS), 2),
   RESULTS["robustness"]["event_denominators"]["max_abs_diff_within_event_vs_reallocated_pp"], 0.011)
eq("eventden_contrib_pre", round(100 * ek_total / KNOWN, 2),
   RESULTS["robustness"]["event_denominators"]["contribution_sum_pre_reallocation_pct"], 0.011)

# ---------- robustness: chart-total denominator ranking ----------
for dim, rows in ROWS.items():
    elig = [r for r in rows if r["total"] >= 100]
    xs = [round(100 * (r["bins"]["I3X"] + r["bins"]["I4X"]) / r["known"], 2) for r in elig]
    ys = [100 * (r["bins"]["I3X"] + r["bins"]["I4X"]) / r["total"] for r in elig]
    rho = float(stats.spearmanr(xs, ys).statistic)
    e = RESULTS["robustness"]["chart_total_denominator_ranking"][dim]
    eq("chartden_" + dim + "_rho", round(rho, 4), e["spearman_known_vs_chart_total"]["rho"], 0.0002)
    topk = [x["code"] for x in sorted(elig, key=lambda r: 100 * (r["bins"]["I3X"] + r["bins"]["I4X"]) / r["known"],
                                      reverse=True)[:5]]
    topl = [x["code"] for x in sorted(elig, key=lambda r: 100 * (r["bins"]["I3X"] + r["bins"]["I4X"]) / r["total"],
                                      reverse=True)[:5]]
    eq("chartden_" + dim + "_top5_known", topk,
       [x["code"] for x in e["top5_known_daytime"]])
    eq("chartden_" + dim + "_top5_lower", topl,
       [x["code"] for x in e["top5_chart_total_daytime_lower"]])
    eq("chartden_" + dim + "_overlap", len(set(topk) & set(topl)), e["top5_overlap"])

# ---------- robustness: exclude high missing / merge / thresholds ----------
def test_codes(dim, codes):
    rows = [r for r in ROWS[dim] if r["code"] in codes]
    h = chi([[r["bins"][t] for t in TIME_IDS] for r in rows])
    return h
ev_keep = [c for c in EVENTS if c not in ("7XXXXX", "5XXXXX")]
h = test_codes("event", ev_keep)
e = RESULTS["robustness"]["exclude_high_missing"]["event_remove_overexertion_and_exposure"]
eq("excl_ev_chi2", h["chi2"], e["test"]["chi2"], 0.011)
eq("excl_ev_v", h["v"], e["test"]["cramers_v"], 0.0002)
eq("excl_ev_df", h["df"], e["test"]["df"])
eq("excl_ev_n", h["n"], e["n_known"])
ev_m30 = [r["code"] for r in ROWS["event"] if r["missing_pct"] <= 30]
h = test_codes("event", ev_m30)
e = RESULTS["robustness"]["exclude_high_missing"]["event_remove_missing_gt30"]
eq("excl_ev30_chi2", h["chi2"], e["test"]["chi2"], 0.011)
eq("excl_ev30_v", h["v"], e["test"]["cramers_v"], 0.0002)
eq("excl_ev30_n", h["n"], e["n_known"])
occ_m30 = [r["code"] for r in ROWS["occupation"] if r["missing_pct"] <= 30]
h = test_codes("occupation", occ_m30)
e = RESULTS["robustness"]["exclude_high_missing"]["occupation_remove_missing_gt30"]
eq("excl_occ_chi2", h["chi2"], e["test"]["chi2"], 0.011)
eq("excl_occ_v", h["v"], e["test"]["cramers_v"], 0.0002)
eq("excl_occ_n", h["n"], e["n_known"])

# merge small occupations
small = [r for r in ROWS["occupation"] if r["total"] < 200]
mb = {t: sum(r["bins"][t] for r in small) for t in TIME_IDS}
mt = sum(r["total"] for r in small)
mk = sum(r["known"] for r in small)
eq("merge_total", mt, RESULTS["robustness"]["merge_small_occupations"]["merged_group"]["total"])
eq("merge_known", mk, RESULTS["robustness"]["merge_small_occupations"]["merged_group"]["time_known"])
eq("merge_missing", mt - mk, RESULTS["robustness"]["merge_small_occupations"]["merged_group"]["time_missing"])
eq("merge_day_pct", round(100 * (mb["I3X"] + mb["I4X"]) / mk, 2),
   RESULTS["robustness"]["merge_small_occupations"]["merged_group"]["day_pct"], 0.011)
eq("merge_n_groups", len([r for r in ROWS["occupation"] if r["total"] >= 200]) + 1,
   RESULTS["robustness"]["merge_small_occupations"]["n_groups_after"])
merged_mat = [[r["bins"][t] for t in TIME_IDS] for r in ROWS["occupation"] if r["total"] >= 200] + [[mb[t] for t in TIME_IDS]]
hm = chi(merged_mat)
eq("merge_chi2", hm["chi2"], RESULTS["robustness"]["merge_small_occupations"]["test"]["chi2"], 0.011)
eq("merge_v", hm["v"], RESULTS["robustness"]["merge_small_occupations"]["test"]["cramers_v"], 0.0002)

# sample thresholds top5 codes
for dim, rows in ROWS.items():
    for th in (100, 500):
        elig = [r for r in rows if r["total"] >= th]
        day = [r["code"] for r in sorted(elig, key=lambda r: 100 * (r["bins"]["I3X"] + r["bins"]["I4X"]) / r["known"],
                                         reverse=True)[:5]]
        miss = [r["code"] for r in sorted(elig, key=lambda r: r["missing_pct"], reverse=True)[:5]]
        e = RESULTS["robustness"]["sample_thresholds"][dim][str(th)]
        eq(f"threshold_{dim}_{th}_day", day, [x["code"] for x in e["top5_daytime"]])
        eq(f"threshold_{dim}_{th}_miss", miss, [x["code"] for x in e["top5_missing"]])
        eq(f"threshold_{dim}_{th}_n", len(elig), e["n_eligible"])

# ---------- external anchors ----------
val = json.load(open(os.path.join(STAGE1, "stage1_blsfw_validation.json"), encoding="utf-8"))
s1chk = json.load(open(os.path.join(STAGE1, "stage1_blsfw_check.json"), encoding="utf-8"))
bls_ok = 0
for p in val["external_anchors"]["bls_annual_pairs"]:
    y = str(p["year"])
    eq("external_annual_" + y, YM[y], p["bls_published"])
    bls_ok += int(YM[y] == p["bls_published"])
eq("external_annual_match_count", bls_ok, 12)

event_totals_raw = {y: {str(x.get("Id")): int(round(float(x.get("Value") or 0)))
                        for x in raw("event_" + y).get("Series", [])}
                    for y in ["2016", "2017", "2020", "2021", "2022"]}
ext = s1chk["external_validation"]
exp_map = {
    "2016": ext["bls_2016_2017_chart_events"]["2016"],
    "2017": ext["bls_2016_2017_chart_events"]["2017"],
    "2020": ext["bls_2020_table_a7_events"],
    "2021": ext["bls_2021_table_a7_events"],
    "2022": ext["bls_2022_release_events"],
}
key_map = {"1XXXXX": "violence", "2XXXXX": "transportation", "3XXXXX": "fires",
           "4XXXXX": "falls", "5XXXXX": "exposure", "6XXXXX": "contact"}
ext_ok = 0
for y in ["2016", "2017", "2020", "2021", "2022"]:
    for code, ek in key_map.items():
        eq(f"external_event_{y}_{code}", event_totals_raw[y].get(code, 0), exp_map[y][ek])
        ext_ok += int(event_totals_raw[y].get(code, 0) == exp_map[y][ek])
eq("external_event_match_count", ext_ok, 30)

cpwr_path = os.path.join(ROOT, "论文流水线", "_src", "round019_blsfw", "_cache", "cpwr_march2024.pdf")
cpwr_sha = hashlib.sha256(open(cpwr_path, "rb").read()).hexdigest()
eq("external_cpwr_sha", cpwr_sha, val["external_anchors"]["cpwr_bulletin"]["sha256"])
con = next(r for r in ROWS["industry"] if r["code"] == "GP2CON")
falls = next(r for r in ROWS["event"] if r["code"] == "4XXXXX")
con_day = round(100 * (con["bins"]["I3X"] + con["bins"]["I4X"]) / con["known"], 2)
falls_day = round(100 * (falls["bins"]["I3X"] + falls["bins"]["I4X"]) / falls["known"], 2)
eq("external_cpwr_construction_day", con_day, 71.85, 0.011)
eq("external_cpwr_falls_day", falls_day, 74.16, 0.011)

# refetch
rf = json.load(open(os.path.join(STAGE2, "refetch_spotcheck.json"), encoding="utf-8"))
eq("refetch_all_passed", rf.get("all_passed"), True)
for entry in rf.get("checks", []):
    eq("refetch_" + entry["name"] + "_counts", entry.get("counts_identical"), True)

# summary
passed = sum(1 for c in CHECKS if c["pass"])
failed = sum(1 for c in CHECKS if not c["pass"])
print("independent checks:", passed, "passed,", failed, "failed,", len(CHECKS), "total")
if failed:
    for c in CHECKS:
        if not c["pass"]:
            print("FAILED", c["id"], c["detail"])
out = {
    "generated": "2026-12-27",
    "task": "B-17 / round-019 候选 2 阶段 2 独立复核",
    "method": "Independent parser over raw cached JSON responses; no derived panels and no main analysis imports.",
    "checks_total": len(CHECKS), "passed": passed, "failed": failed,
    "checks": CHECKS,
}
path = os.path.join(STAGE2, "verify_stage2_result.json")
with open(path, "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print("wrote", path, os.path.getsize(path), "bytes")
if failed or len(CHECKS) < 350:
    raise SystemExit(1)
