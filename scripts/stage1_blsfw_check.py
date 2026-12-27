# -*- coding: utf-8 -*-
"""round-019 候选 2 阶段 1 数据核对：
美国致命职业伤害发生时点（NIOSH Worker Health Charts, BLS CFOI 2011-2022, chart bls-fw）。
只读公开接口，缓存到 _src/round019_blsfw/_cache/api/，输出阶段 1 核对 JSON。
"""
import urllib.request, json, os, sys, hashlib, math
sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
CACHE = os.path.join(HERE, "_cache", "api")
OUTDIR = os.path.join(BASE, "阶段1-B-职业伤害时点")
os.makedirs(CACHE, exist_ok=True)
os.makedirs(OUTDIR, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126 Safari/537.36"}
TODAY = "2026-12-27"
ENDPOINT = "https://wwwn.cdc.gov/NIOSH-WHC/chart/bls-fw/injury?"

TIME_IDS = ["I1X", "I2X", "I3X", "I4X", "I5X", "I6X"]
TIME_SHORT = {"I1X": "00:00-03:59", "I2X": "04:00-07:59", "I3X": "08:00-11:59",
              "I4X": "12:00-15:59", "I5X": "16:00-19:59", "I6X": "20:00-23:59"}
TIME_LABEL = {"I1X": "12:00 midnight - 3:59 a.m.", "I2X": "4:00 a.m. - 7:59 a.m.",
              "I3X": "8:00 a.m. - 11:59 a.m.", "I4X": "12:00 noon - 3:59 p.m.",
              "I5X": "4:00 p.m. - 7:59 p.m.", "I6X": "8:00 p.m. - 11:59 p.m."}

EVENTS = [
    ("1XXXXX", "Violence and other injuries by persons or animals"),
    ("2XXXXX", "Transportation incidents"),
    ("3XXXXX", "Fires and explosions"),
    ("4XXXXX", "Falls, slips, trips"),
    ("5XXXXX", "Exposure to harmful substances or environments"),
    ("6XXXXX", "Contact with objects and equipment"),
    ("7XXXXX", "Overexertion and bodily reaction"),
]
INDUSTRIES = [
    ("GP2AFH", "Agriculture, forestry, fishing and hunting"), ("GP2MIN", "Mining"),
    ("GP2CON", "Construction"), ("GP2MFG", "Manufacturing"), ("SP2UTL", "Utilities"),
    ("SP2WHT", "Wholesale trade"), ("SP2RET", "Retail trade"),
    ("SP2TRW", "Transportation and warehousing"), ("SP2INF", "Information"),
    ("SP2FIN", "Finance and insurance"), ("SP2RRL", "Real estate and rental and leasing"),
    ("SP2PST", "Professional and technical services"),
    ("SP2MCE", "Management of companies and enterprises"),
    ("SP2ADW", "Administrative and waste services"), ("SP2EDS", "Educational services"),
    ("SP2HSA", "Health care and social assistance"),
    ("SP2AER", "Arts, entertainment, and recreation"),
    ("SP2AFS", "Accommodation and food services"), ("SP2OTS", "Other services"),
    ("SP2PAD", "Public administration"),
]
OCCUPATIONS = [
    ("11XXXX", "Management"), ("13XXXX", "Business and financial operations"),
    ("15XXXX", "Computer and mathematical"), ("17XXXX", "Architecture and engineering"),
    ("19XXXX", "Life, physical, and social science"),
    ("21XXXX", "Community and social services"), ("23XXXX", "Legal"),
    ("25XXXX", "Education, training, and library"),
    ("27XXXX", "Arts, design, entertainment, sports, and media"),
    ("29XXXX", "Healthcare practitioners and technical"),
    ("31XXXX", "Healthcare support"), ("33XXXX", "Protective service"),
    ("35XXXX", "Food preparation and serving related"),
    ("37XXXX", "Building and grounds cleaning and maintenance"),
    ("39XXXX", "Personal care and service"), ("41XXXX", "Sales and related"),
    ("43XXXX", "Office and administrative support"),
    ("45XXXX", "Farming, fishing, and forestry"),
    ("47XXXX", "Construction and extraction"),
    ("49XXXX", "Installation, maintenance, and repair"), ("51XXXX", "Production"),
    ("53XXXX", "Transportation and material moving"), ("55XXXX", "Military specific"),
]
SOURCES = [
    ("1XXXXX", "Chemicals and chemical products"),
    ("2XXXXX", "Containers, furniture, and fixtures"), ("3XXXXX", "Machinery"),
    ("4XXXXX", "Parts and materials"), ("5XXXXX", "Persons, plants, animals, and minerals"),
    ("6XXXXX", "Structures and surfaces"), ("7XXXXX", "Tools, instruments, and equipment"),
    ("8XXXXX", "Vehicles"), ("9XXXXX", "Other sources"),
]

QUERIES = {}

def api(params, key, timeout=90):
    if key in QUERIES:
        return QUERIES[key]["_data"]
    p = os.path.join(CACHE, key + ".json")
    url = ENDPOINT + params + "&DLF=data.json&chk_codes=False"
    if os.path.exists(p) and os.path.getsize(p) > 0:
        b = open(p, "rb").read()
    else:
        b = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()
        open(p, "wb").write(b)
    d = json.loads(b.decode("utf-8"))
    QUERIES[key] = {"url": url, "params": params, "bytes": len(b),
                    "sha256": hashlib.sha256(b).hexdigest(), "_data": d}
    return d

def series_map(d):
    return {x.get("Id"): x.get("Value") for x in d.get("Series", [])}

def series_list(d):
    return [(x.get("Id"), x.get("Label"), x.get("Value")) for x in d.get("Series", [])]

def time_bins(d):
    m = series_map(d)
    return {t: int(m.get(t, 0) or 0) for t in TIME_IDS}

def pct(a, b):
    return round(100.0 * a / b, 2) if b else None

def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return None
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(100 * (centre - half), 2), round(100 * (centre + half), 2)]

checks = []
def check(cid, ok, detail):
    checks.append({"id": cid, "pass": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + cid + " | " + str(detail)[:220])

def summarize_bins(tmap, total, k):
    return {
        "total": total, "time_known": k, "time_missing": total - k,
        "known_pct_of_total": round(100.0 * k / total, 2) if total else None,
        "missing_pct": round(100.0 * (total - k) / total, 2) if total else None,
        "bins": tmap,
        "bins_pct_known": {t: round(100.0 * tmap[t] / k, 2) if k else None for t in TIME_IDS},
        "share_0000_0759_pct": round(100.0 * (tmap["I1X"] + tmap["I2X"]) / k, 2) if k else None,
        "share_0800_1559_pct": round(100.0 * (tmap["I3X"] + tmap["I4X"]) / k, 2) if k else None,
        "share_1600_2359_pct": round(100.0 * (tmap["I5X"] + tmap["I6X"]) / k, 2) if k else None,
    }

# ---------------- basic ----------------
year_all = api("T=ZY&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00", "year_all")
year_2023 = api("T=ZY&V=C&D=RANGE&Y1=2011&Y2=2023&S=N00", "year_2023_range")
year_2023s = api("T=ZY&V=C&D=RANGE&Y1=2023&Y2=2023&S=N00", "year_2023_single")
time_all = api("T=I&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00", "time_all")
time_dist = api("T=I&V=D&D=RANGE&Y1=2011&Y2=2022&S=N00", "time_dist")
time_2023s = api("T=I&V=C&D=RANGE&Y1=2023&Y2=2023&S=N00", "time_2023_single")

years = {x.get("Id"): x.get("Value") for x in year_all.get("Series", [])}
check("year_count_12", len(years) == 12 and list(years.keys()) == [str(y) for y in range(2011, 2023)],
      {"n": len(years), "years": list(years.keys())})
total_2011_2022 = sum(v or 0 for v in years.values())
check("year_total_sum_59923", total_2011_2022 == 59923, total_2011_2022)
check("year_2023_query_returns_only_12",
      len(year_2023.get("Series", [])) == 12 and len(year_2023s.get("Series", [])) == 12,
      {"range_2011_2023_n": len(year_2023.get("Series", [])), "single_2023_n": len(year_2023s.get("Series", []))})
check("time_2023_empty", len(time_2023s.get("Series", [])) == 0, {"n": len(time_2023s.get("Series", []))})

t_all = time_bins(time_all)
known_time = sum(t_all.values())
missing_time = total_2011_2022 - known_time
check("known_time_52329", known_time == 52329, known_time)
check("missing_time_7594", missing_time == 7594, missing_time)
check("known_plus_missing_total", known_time + missing_time == total_2011_2022, [known_time, missing_time, total_2011_2022])
dist_api = series_map(time_dist)
dist_ok = True
max_diff = 0.0
for t in TIME_IDS:
    calc = 100.0 * t_all[t] / known_time
    diff = abs(calc - float(dist_api.get(t, 0)))
    max_diff = max(max_diff, diff)
    if diff > 0.01:
        dist_ok = False
check("time_dist_pct_matches_counts", dist_ok, {"max_diff_pp": round(max_diff, 5), "api_sum": round(sum(float(v) for v in dist_api.values()), 4)})

time_rows = []
for t in TIME_IDS:
    n = t_all[t]
    time_rows.append({
        "id": t, "label": TIME_LABEL[t], "short": TIME_SHORT[t], "n": n,
        "pct_of_known": round(100.0 * n / known_time, 2),
        "pct_api": round(float(dist_api.get(t, 0)), 4),
        "ci95_wilson": wilson(n, known_time),
    })

# ---------------- year x time ----------------
year_time = {}
for y in range(2011, 2023):
    year_time[str(y)] = time_bins(api(f"T=I&V=C&D=RANGE&Y1={y}&Y2={y}&S=N00", f"time_{y}"))
year_rows = []
for y in range(2011, 2023):
    ys = str(y)
    total = int(years.get(ys, 0) or 0)
    k = sum(year_time[ys].values())
    miss = total - k
    year_rows.append({
        "year": ys, "total": total, "time_known": k, "time_missing": miss,
        "missing_pct": round(100.0 * miss / total, 2),
        "bins": year_time[ys],
        "bins_pct_known": {t: round(100.0 * year_time[ys][t] / k, 2) for t in TIME_IDS},
        "daytime_08_16": year_time[ys]["I3X"] + year_time[ys]["I4X"],
        "daytime_08_16_pct": round(100.0 * (year_time[ys]["I3X"] + year_time[ys]["I4X"]) / k, 2),
    })
check("year_time_sum_52329", sum(r["time_known"] for r in year_rows) == 52329, sum(r["time_known"] for r in year_rows))
check("year_time_each_le_total", all(r["time_known"] <= r["total"] for r in year_rows), True)
check("year_missing_nonnegative", all(r["time_missing"] >= 0 for r in year_rows),
      {r["year"]: r["time_missing"] for r in year_rows})

# ---------------- event ----------------
ev_all = api("T=E&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00", "event_all")
ev_totals = {x[0]: x[2] for x in series_list(ev_all)}
event_rows = []
for code, label in EVENTS:
    tmap = time_bins(api(f"T=I&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&E={code}", f"time_event_{code}"))
    tot_e = int(ev_totals.get(code, 0) or 0)
    k = sum(tmap.values())
    row = {"code": code, "label": label}
    row.update(summarize_bins(tmap, tot_e, k))
    event_rows.append(row)
check("event_T_E_sum_59843", sum(ev_totals.values()) == 59843,
      {"sum": sum(ev_totals.values()), "gap_vs_total": total_2011_2022 - sum(ev_totals.values())})
check("event_time_known_sum_le_known_total",
      sum(r["time_known"] for r in event_rows) <= known_time,
      {"event_known_sum": sum(r["time_known"] for r in event_rows), "overall_known": known_time,
       "residual": known_time - sum(r["time_known"] for r in event_rows)})
check("event_missing_nonnegative", all(r["time_missing"] >= 0 for r in event_rows),
      {r["code"]: r["time_missing"] for r in event_rows})

# ---------------- industry (chart T=1 denominators; time via T=I&GI) ----------------
ind_chart = series_map(api("T=1&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00", "chart_T_1"))
ind_year_chart = {}
for y in range(2011, 2023):
    ind_year_chart[str(y)] = series_map(api(f"T=1&V=C&D=RANGE&Y1={y}&Y2={y}&S=N00", f"t1_{y}"))
ind_rows = []
for code, label in INDUSTRIES:
    tmap = time_bins(api(f"T=I&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&GI={code}", f"time_ind_{code}"))
    tot = int(ind_chart.get(code, 0) or 0)
    k = sum(tmap.values())
    row = {"code": code, "label": label}
    row.update(summarize_bins(tmap, tot, k))
    ind_rows.append(row)
ind_total_sum = sum(r["total"] for r in ind_rows)
ind_known_sum = sum(r["time_known"] for r in ind_rows)
check("industry_chart_total_sum_59016", ind_total_sum == 59016, ind_total_sum)
check("industry_known_sum_le_known", ind_known_sum <= known_time,
      {"sum": ind_known_sum, "gap": known_time - ind_known_sum})
check("industry_missing_nonnegative", all(r["time_missing"] >= 0 for r in ind_rows),
      [r["code"] for r in ind_rows if r["time_missing"] < 0])
ind_year_cov = []
for y in range(2011, 2023):
    ys = str(y)
    s = sum(int(v or 0) for v in ind_year_chart[ys].values())
    ind_year_cov.append({"year": ys, "industry_categories_sum": s, "national_total": years[ys],
                         "gap": years[ys] - s, "coverage_pct": round(100.0 * s / years[ys], 2)})

# ---------------- occupation (chart T=O denominators; time via T=I&O) ----------------
occ_chart = series_map(api("T=O&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00", "chart_T_O"))
occ_year_chart = {}
for y in range(2011, 2023):
    occ_year_chart[str(y)] = series_map(api(f"T=O&V=C&D=RANGE&Y1={y}&Y2={y}&S=N00", f"to_{y}"))
occ_rows = []
for code, label in OCCUPATIONS:
    tmap = time_bins(api(f"T=I&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&O={code}", f"time_occ_{code}"))
    tot = int(occ_chart.get(code, 0) or 0)
    k = sum(tmap.values())
    row = {"code": code, "label": label}
    row.update(summarize_bins(tmap, tot, k))
    occ_rows.append(row)
occ_total_sum = sum(r["total"] for r in occ_rows)
occ_known_sum = sum(r["time_known"] for r in occ_rows)
check("occupation_chart_total_sum_59694", occ_total_sum == 59694, occ_total_sum)
check("occupation_known_sum_le_known", occ_known_sum <= known_time,
      {"sum": occ_known_sum, "gap": known_time - occ_known_sum})
check("occupation_missing_nonnegative", all(r["time_missing"] >= 0 for r in occ_rows),
      [r["code"] for r in occ_rows if r["time_missing"] < 0])
occ_year_cov = []
for y in range(2011, 2023):
    ys = str(y)
    s = sum(int(v or 0) for v in occ_year_chart[ys].values())
    occ_year_cov.append({"year": ys, "occupation_categories_sum": s, "national_total": years[ys],
                         "gap": years[ys] - s, "coverage_pct": round(100.0 * s / years[ys], 2)})

# ---------------- source (chart T=S denominators; time via T=I&SO) ----------------
src_chart = series_map(api("T=S&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00", "chart_T_S"))
src_rows = []
for code, label in SOURCES:
    tmap = time_bins(api(f"T=I&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&SO={code}", f"time_src_{code}"))
    tot = int(src_chart.get(code, 0) or 0)
    k = sum(tmap.values())
    row = {"code": code, "label": label}
    row.update(summarize_bins(tmap, tot, k))
    src_rows.append(row)
src_total_sum = sum(r["total"] for r in src_rows)
src_known_sum = sum(r["time_known"] for r in src_rows)
check("source_chart_total_sum_59923", src_total_sum == 59923, src_total_sum)
check("source_known_sum_le_known", src_known_sum <= known_time,
      {"sum": src_known_sum, "gap": known_time - src_known_sum})
check("source_missing_nonnegative", all(r["time_missing"] >= 0 for r in src_rows),
      [r["code"] for r in src_rows if r["time_missing"] < 0])

# ---------------- overall dimension totals ----------------
dim_queries = {
    "sex": "T=GE&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "age": "T=A&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "worker_status": "T=W&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "worker_activity": "T=X&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "worker_location": "T=Y&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "race": "T=R&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "ownership": "T=H&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "nature": "T=N&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "part_of_body": "T=PA&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "source_all": "T=S&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "private_industry": "T=1&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "government_industry": "T=9&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
    "occupation_all": "T=O&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00",
}
dim_totals = {}
for name, params in dim_queries.items():
    sm = series_map(api(params, "dim_" + name))
    dim_totals[name] = {"sum": sum(int(v or 0) for v in sm.values()), "n_groups": len(sm),
                        "items": {k: v for k, v in sm.items()}}
check("sex_total_59921", dim_totals["sex"]["sum"] == 59921, dim_totals["sex"]["sum"])
check("age_total_59907_documented", dim_totals["age"]["sum"] == 59907, dim_totals["age"]["sum"])
check("worker_status_total_59923", dim_totals["worker_status"]["sum"] == 59923, dim_totals["worker_status"]["sum"])
check("worker_activity_coverage_documented", dim_totals["worker_activity"]["sum"] == 54358,
      {"sum": dim_totals["worker_activity"]["sum"], "gap": 59923 - dim_totals["worker_activity"]["sum"]})
check("worker_location_coverage_documented", dim_totals["worker_location"]["sum"] == 52134,
      {"sum": dim_totals["worker_location"]["sum"], "gap": 59923 - dim_totals["worker_location"]["sum"]})

# ---------------- filtered T=GE discrepancy example (documented issue) ----------------
ge_min = series_map(api("T=GE&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&GI=GP2MIN", "total_ind_GP2MIN"))
ge_min_sum = sum(int(v or 0) for v in ge_min.values())
ge_min_2020 = api("T=GE&V=C&D=RANGE&Y1=2020&Y2=2020&S=N00&GI=GP2MIN", "ge_min_2020")
ge_min_2022 = api("T=GE&V=C&D=RANGE&Y1=2022&Y2=2022&S=N00&GI=GP2MIN", "ge_min_2022")
check("filtered_GE_discrepancy_recorded",
      ge_min_sum == 1120 and ind_chart.get("GP2MIN") == 1539,
      {"T_GE_GI_mining_sum": ge_min_sum, "T_1_mining": ind_chart.get("GP2MIN"),
       "empty_years": [y for y, d in [("2020", ge_min_2020), ("2022", ge_min_2022)] if len(d.get("Series", [])) == 0]})

# ---------------- year-specific event totals (external anchor) ----------------
year_events = {}
for y in [2016, 2017, 2019, 2020, 2021, 2022]:
    sm = series_map(api(f"T=E&V=C&D=RANGE&Y1={y}&Y2={y}&S=N00", f"event_{y}"))
    year_events[str(y)] = {k: int(v or 0) for k, v in sm.items()}
    year_events[str(y)]["_sum"] = sum(int(v or 0) for v in sm.values())
check("year_events_2020_matches_bls",
      year_events["2020"].get("2XXXXX") == 1778 and year_events["2020"].get("1XXXXX") == 705
      and year_events["2020"].get("6XXXXX") == 716 and year_events["2020"].get("4XXXXX") == 805
      and year_events["2020"].get("5XXXXX") == 672 and year_events["2020"].get("3XXXXX") == 71,
      {k: year_events["2020"].get(k) for k in ["1XXXXX", "2XXXXX", "3XXXXX", "4XXXXX", "5XXXXX", "6XXXXX", "7XXXXX"]})
check("year_events_2021_matches_bls",
      year_events["2021"].get("2XXXXX") == 1982 and year_events["2021"].get("1XXXXX") == 761
      and year_events["2021"].get("6XXXXX") == 705 and year_events["2021"].get("4XXXXX") == 850
      and year_events["2021"].get("5XXXXX") == 798 and year_events["2021"].get("3XXXXX") == 76,
      {k: year_events["2021"].get(k) for k in ["1XXXXX", "2XXXXX", "3XXXXX", "4XXXXX", "5XXXXX", "6XXXXX", "7XXXXX"]})
check("year_events_2022_matches_bls",
      year_events["2022"].get("2XXXXX") == 2066 and year_events["2022"].get("1XXXXX") == 849
      and year_events["2022"].get("6XXXXX") == 738 and year_events["2022"].get("4XXXXX") == 865
      and year_events["2022"].get("5XXXXX") == 839 and year_events["2022"].get("3XXXXX") == 107,
      {k: year_events["2022"].get(k) for k in ["1XXXXX", "2XXXXX", "3XXXXX", "4XXXXX", "5XXXXX", "6XXXXX", "7XXXXX"]})
check("year_events_2016_2017_match_bls",
      year_events["2016"].get("1XXXXX") == 866 and year_events["2016"].get("2XXXXX") == 2083
      and year_events["2016"].get("4XXXXX") == 849 and year_events["2016"].get("6XXXXX") == 761
      and year_events["2016"].get("5XXXXX") == 518 and year_events["2016"].get("3XXXXX") == 88
      and year_events["2017"].get("1XXXXX") == 807 and year_events["2017"].get("2XXXXX") == 2077
      and year_events["2017"].get("4XXXXX") == 887 and year_events["2017"].get("6XXXXX") == 695
      and year_events["2017"].get("5XXXXX") == 531 and year_events["2017"].get("3XXXXX") == 123,
      {"2016": {k: year_events["2016"].get(k) for k in ["1XXXXX", "2XXXXX", "3XXXXX", "4XXXXX", "5XXXXX", "6XXXXX"]},
       "2017": {k: year_events["2017"].get(k) for k in ["1XXXXX", "2XXXXX", "3XXXXX", "4XXXXX", "5XXXXX", "6XXXXX"]}})

# ---------------- external anchors ----------------
BLS_ANCHOR = {
    "annual_totals_2011_2022": {
        "2011": 4693, "2012": 4628, "2013": 4585, "2014": 4821, "2015": 4836, "2016": 5190,
        "2017": 5147, "2018": 5250, "2019": 5333, "2020": 4764, "2021": 5190, "2022": 5486,
    },
    "sources": [
        "BLS CFOI News Release 2022 (2023-12-19), https://www.bls.gov/news.release/archives/cfoi_12192023.htm, Table 1 (2018-2022 totals) and text",
        "BLS CFOI News Release 2017 (2017-12-19), https://www.bls.gov/news.release/archives/cfoi_12192017.htm, Table 2 (2011-2016 totals)",
        "BLS CFOI News Release 2020 (2021-12-16), https://www.bls.gov/news.release/archives/cfoi_12162021.htm (2020=4,764; 2019=5,333)",
        "BLS CFOI chart data 2017, https://blsmon1.bls.gov/iif/fatal-injuries-tables/archive/fatal-occupational-injuries-chart-data-2017.htm (2016/2017 event counts)",
        "BLS CFOI Table A-7 2020, https://blsmon1.bls.gov/iif/fatal-injuries-tables/archive/fatal-occupational-injuries-table-a-7-2020.htm",
        "BLS CFOI Table A-7 2021, https://www.bls.gov/iif/fatal-injuries-tables/fatal-occupational-injuries-table-a-7-2021.htm",
        "New Jersey Department of Health OHI #3, annual US fatal work-related injuries 2013-2017 = 4,585/4,821/4,836/5,190/5,147 (search snippet)",
        "BLS CFOI chart cfch0012 (1992-2013), 2011=4,693, 2012=4,628, 2013=4,585 (search snippet)",
    ],
}
anchor_pairs = [{"year": y, "niosh_whc": years.get(y), "bls_published": v, "match": years.get(y) == v}
                for y, v in BLS_ANCHOR["annual_totals_2011_2022"].items()]
BLS_ANCHOR["annual_match_all"] = all(p["match"] for p in anchor_pairs)
BLS_ANCHOR["pairs"] = anchor_pairs
check("external_bls_annual_totals_all_match", BLS_ANCHOR["annual_match_all"],
      [p for p in anchor_pairs if not p["match"]] or "12/12 match")

external = {
    "bls_annual_totals": BLS_ANCHOR,
    "bls_2020_table_a7_events": {"total": 4764, "transportation": 1778, "violence": 705, "contact": 716,
                                  "falls": 805, "exposure": 672, "fires": 71,
                                  "url": "https://blsmon1.bls.gov/iif/fatal-injuries-tables/archive/fatal-occupational-injuries-table-a-7-2020.htm"},
    "bls_2021_table_a7_events": {"total": 5190, "transportation": 1982, "violence": 761, "contact": 705,
                                  "falls": 850, "exposure": 798, "fires": 76,
                                  "url": "https://www.bls.gov/iif/fatal-injuries-tables/fatal-occupational-injuries-table-a-7-2021.htm"},
    "bls_2022_release_events": {"total": 5486, "transportation": 2066, "violence": 849, "contact": 738,
                                 "falls": 865, "exposure": 839, "fires": 107,
                                 "url": "https://www.bls.gov/news.release/archives/cfoi_12192023.htm"},
    "bls_2016_2017_chart_events": {
        "2016": {"transportation": 2083, "violence": 866, "contact": 761, "falls": 849, "exposure": 518, "fires": 88, "total": 5190},
        "2017": {"transportation": 2077, "violence": 807, "contact": 695, "falls": 887, "exposure": 531, "fires": 123, "total": 5147},
        "url": "https://blsmon1.bls.gov/iif/fatal-injuries-tables/archive/fatal-occupational-injuries-chart-data-2017.htm"},
    "cpwr_2024_data_bulletin": {
        "file": "cpwr_march2024.pdf (DataBulletin-March2024.pdf)",
        "sha256": hashlib.sha256(open(os.path.join(HERE, "_cache", "cpwr_march2024.pdf"), "rb").read()).hexdigest(),
        "url": "https://www.cpwr.com/wp-content/uploads/DataBulletin-March2024.pdf",
        "title": "Fatal and Nonfatal Falls in the U.S. Construction Industry, 2011-2022, CPWR Data Bulletin March 2024",
        "quote_chart9": "Most fatal falls occurred from 10 a.m. to 12:59 p.m., with an average of 38.3 fatal falls per hour in 2022.",
        "quote_page4": "Across all years, the period with the largest number of fatal falls per hour was 10 a.m. to 12:59 p.m., with 38.3 fatal falls on average for each hour in 2022 during that period. This is consistent with a prior study that found half of construction worker fatalities occurred from 10 a.m. to 3 p.m.",
        "source_note": "Source: U.S. Bureau of Labor Statistics, 2011-2022 Census of Fatal Occupational Injuries Restricted Use Data. Chart only shows injuries with reported data.",
    },
    "notes": [
        "NIOSH WHC bls-fw is a public aggregated chart interface to BLS CFOI 2011-2022; BLS direct pages returned 403 via urllib but web search snippets and one web_fetch page were readable.",
        "BLS 2022 release technical notes state: Starting with the reference year 2019, CFOI modernized its disclosure methodology further strengthening its protection of confidential data.",
    ],
}

# ---------------- issues / notes ----------------
issues = [
    f"event categories (T=E) sum to {sum(ev_totals.values())}, {total_2011_2022 - sum(ev_totals.values())} deaths unclassified by event",
    f"event-filtered time counts sum to {sum(r['time_known'] for r in event_rows)} vs overall known-time {known_time}, residual {known_time - sum(r['time_known'] for r in event_rows)} (cross-chart difference 0.48%)",
    f"20 industry categories (T=1) sum to {ind_total_sum}, gap {total_2011_2022 - ind_total_sum} vs national total; time-known in industries {ind_known_sum} vs {known_time} (residual {known_time - ind_known_sum})",
    f"23 occupation categories (T=O) sum to {occ_total_sum}, gap {total_2011_2022 - occ_total_sum}; time-known in occupations {occ_known_sum} vs {known_time} (residual {known_time - occ_known_sum})",
    f"9 source categories (T=S) sum to {src_total_sum}; time-known in sources {src_known_sum} vs {known_time} (residual {known_time - src_known_sum})",
    "T=GE with GI= filter does not reproduce T=1 industry totals (mining 1,120 vs 1,539) and returns empty series for mining in 2020 and 2022; filtered sex totals are therefore not used as denominators (stage 2 must use chart totals and record this API inconsistency)",
    f"sex categories sum to {dim_totals['sex']['sum']} (2 missing); age {dim_totals['age']['sum']} (16 missing); activity {dim_totals['worker_activity']['sum']} ({59923 - dim_totals['worker_activity']['sum']} not in displayed categories); location {dim_totals['worker_location']['sum']} ({59923 - dim_totals['worker_location']['sum']} not in displayed categories); ownership {dim_totals['ownership']['sum']}; nature {dim_totals['nature']['sum']}",
    "NIOSH WHC chart offers 2011-2022 only; 2023 single-year query returns empty series",
    "Filter capability on T=I limited to EventCase (E), GIndustryCase (GI), OccupationCase (O), PIndustryCase (PI), SourceCase (SO); sex/age/status/activity/location filters are excluded by the chart topic and did not change T=I results when tested",
    "Event/industry filters cannot be combined (E=...&GI=... returns empty) so event-by-industry crosses are unavailable in the public chart API",
]

result = {
    "generated": TODAY, "lane": "论文流水线 B 车道",
    "task": "B-16 / round-019 候选 2 阶段 1 数据核对",
    "source": "NIOSH Worker Health Charts, Fatal Injuries (BLS CFOI), chart bls-fw, https://wwwn.cdc.gov/NIOSH-WHC/chart/bls-fw/injury",
    "endpoint": ENDPOINT, "accessed": TODAY, "years": list(years.keys()),
    "totals": {"total_2011_2022": total_2011_2022, "time_known": known_time, "time_missing": missing_time,
               "time_known_pct": round(100.0 * known_time / total_2011_2022, 2),
               "time_missing_pct": round(100.0 * missing_time / total_2011_2022, 2)},
    "time_bins": time_rows, "year_table": year_rows, "event_table": event_rows,
    "industry_table": ind_rows, "industry_year_coverage": ind_year_cov,
    "occupation_table": occ_rows, "occupation_year_coverage": occ_year_cov,
    "source_table": src_rows, "dimension_totals": dim_totals, "year_events": year_events,
    "external_validation": external, "consistency_checks": checks, "issues": issues,
    "query_manifest": {k: {kk: vv for kk, vv in v.items() if kk != "_data"} for k, v in QUERIES.items()},
}
mp = os.path.join(OUTDIR, "stage1_blsfw_check.json")
open(mp, "w", encoding="utf-8").write(json.dumps(result, ensure_ascii=False, indent=1))
print("wrote", mp, os.path.getsize(mp), "bytes; checks pass", sum(1 for c in checks if c["pass"]), "/", len(checks))
print("issues", len(issues))
for i in issues:
    print(" -", i)
# print key summary
print("year missing pct:", {r["year"]: r["missing_pct"] for r in year_rows})
print("event missing pct:", {r["label"][:18]: r["missing_pct"] for r in event_rows})
print("industry coverage gap:", {r["year"]: r["gap"] for r in ind_year_cov})
print("occupation coverage gap:", {r["year"]: r["gap"] for r in occ_year_cov})
