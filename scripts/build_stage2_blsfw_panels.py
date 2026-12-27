# -*- coding: utf-8 -*-
"""阶段 2 派生面板构建：美国致命职业伤害发生时点（NIOSH WHC bls-fw，2011-2022）。

从原始缓存 API JSON 独立读取，生成 9 个 CSV 与 build_meta.json。
不导入阶段 1 脚本，不人工誊写数值。
"""
import csv
import hashlib
import json
import math
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
CACHE = os.path.join(ROOT, "论文流水线", "_src", "round019_blsfw", "_cache", "api")
OUT = os.path.join(ROOT, "论文流水线", "阶段2-B-职业伤害时点")
os.makedirs(OUT, exist_ok=True)

ENDPOINT = "https://wwwn.cdc.gov/NIOSH-WHC/chart/bls-fw/injury?"
GENERATED = "2026-12-27"
YEARS = [str(y) for y in range(2011, 2023)]
TIME_IDS = ["I1X", "I2X", "I3X", "I4X", "I5X", "I6X"]
TIME_SHORT = {
    "I1X": "00:00-03:59", "I2X": "04:00-07:59", "I3X": "08:00-11:59",
    "I4X": "12:00-15:59", "I5X": "16:00-19:59", "I6X": "20:00-23:59",
}
TIME_LABEL = {
    "I1X": "12:00 midnight - 3:59 a.m.", "I2X": "4:00 a.m. - 7:59 a.m.",
    "I3X": "8:00 a.m. - 11:59 a.m.", "I4X": "12:00 noon - 3:59 p.m.",
    "I5X": "4:00 p.m. - 7:59 p.m.", "I6X": "8:00 p.m. - 11:59 p.m.",
}
WINDOWS = {
    "night_0000_0759": ["I1X", "I2X"],
    "daytime_0800_1559": ["I3X", "I4X"],
    "evening_1600_2359": ["I5X", "I6X"],
    "late_evening_2000_2359": ["I6X"],
}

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

INPUTS = {}


def params_for_file(name):
    """Reconstruct the query parameter string for a cached file name."""
    if name == "year_all":
        return "T=ZY&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00"
    if name == "year_2023_range":
        return "T=ZY&V=C&D=RANGE&Y1=2011&Y2=2023&S=N00"
    if name == "year_2023_single":
        return "T=ZY&V=C&D=RANGE&Y1=2023&Y2=2023&S=N00"
    if name == "time_all":
        return "T=I&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00"
    if name == "time_dist":
        return "T=I&V=D&D=RANGE&Y1=2011&Y2=2022&S=N00"
    if name == "time_2023_single":
        return "T=I&V=C&D=RANGE&Y1=2023&Y2=2023&S=N00"
    if name.startswith("time_") and name[5:].isdigit() and len(name) == 9:
        y = name[5:]
        return f"T=I&V=C&D=RANGE&Y1={y}&Y2={y}&S=N00"
    if name == "event_all":
        return "T=E&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00"
    if name.startswith("event_") and name[6:].isdigit():
        y = name[6:]
        return f"T=E&V=C&D=RANGE&Y1={y}&Y2={y}&S=N00"
    if name.startswith("time_event_"):
        code = name[len("time_event_"):]
        return f"T=I&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&E={code}"
    if name == "chart_T_1":
        return "T=1&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00"
    if name.startswith("t1_") and name[3:].isdigit():
        y = name[3:]
        return f"T=1&V=C&D=RANGE&Y1={y}&Y2={y}&S=N00"
    if name.startswith("time_ind_"):
        code = name[len("time_ind_"):]
        return f"T=I&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&GI={code}"
    if name.startswith("total_ind_"):
        code = name[len("total_ind_"):]
        return f"T=GE&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&GI={code}"
    if name == "chart_T_O":
        return "T=O&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00"
    if name.startswith("to_") and name[3:].isdigit():
        y = name[3:]
        return f"T=O&V=C&D=RANGE&Y1={y}&Y2={y}&S=N00"
    if name.startswith("time_occ_"):
        code = name[len("time_occ_"):]
        return f"T=I&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&O={code}"
    if name.startswith("total_occ_"):
        code = name[len("total_occ_"):]
        return f"T=GE&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&O={code}"
    if name == "chart_T_S":
        return "T=S&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00"
    if name.startswith("time_src_"):
        code = name[len("time_src_"):]
        return f"T=I&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&SO={code}"
    if name.startswith("total_src_"):
        code = name[len("total_src_"):]
        return f"T=GE&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00&SO={code}"
    if name.startswith("dim_"):
        tail = name[4:]
        mapping = {
            "sex": "T=GE", "age": "T=A", "worker_status": "T=W",
            "worker_activity": "T=X", "worker_location": "T=Y", "race": "T=R",
            "ownership": "T=H", "nature": "T=N", "part_of_body": "T=PA",
            "source_all": "T=S", "private_industry": "T=1",
            "government_industry": "T=9", "occupation_all": "T=O",
        }
        return f"{mapping[tail]}&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00"
    if name in ("ge_min_2020", "ge_min_2022"):
        y = name.split("_")[-1]
        return f"T=GE&V=C&D=RANGE&Y1={y}&Y2={y}&S=N00&GI=GP2MIN"
    raise KeyError("no params rule for " + name)


def load(name):
    path = os.path.join(CACHE, name + ".json")
    raw = open(path, "rb").read()
    data = json.loads(raw.decode("utf-8-sig"))
    params = params_for_file(name)
    url = ENDPOINT + params + "&DLF=data.json&chk_codes=False"
    INPUTS[name] = {
        "file": os.path.relpath(path, ROOT).replace("\\", "/"),
        "params": params,
        "url": url,
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }
    return data


def smap(obj):
    return {str(x.get("Id")): x.get("Value") for x in obj.get("Series", [])}


def intmap(obj):
    out = {}
    for k, v in smap(obj).items():
        try:
            out[k] = int(round(float(v or 0)))
        except (TypeError, ValueError):
            out[k] = 0
    return out


def bins(obj):
    m = intmap(obj)
    return {t: int(m.get(t, 0) or 0) for t in TIME_IDS}


def wilson(k, n, z=1.959963984540054):
    if n <= 0:
        return [None, None]
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(100 * (centre - half), 2), round(100 * (centre + half), 2)]


def pct(a, b, nd=2):
    return round(100.0 * a / b, nd) if b else None


def write_csv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    return {"file": name, "rows": len(rows), "bytes": os.path.getsize(path),
            "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest()}


def group_rows(chart_obj, time_loader, group_list):
    chart = intmap(chart_obj)
    rows = []
    for code, label in group_list:
        b = bins(time_loader(code))
        tot = int(chart.get(code, 0) or 0)
        known = sum(b.values())
        miss = tot - known
        row = {
            "code": code, "label": label, "total": tot, "time_known": known,
            "time_missing": miss, "missing_pct": pct(miss, tot),
            "bins": b,
            "pct_known": {t: pct(b[t], known) for t in TIME_IDS},
            "windows": {},
        }
        for wn, ids in WINDOWS.items():
            n = sum(b[t] for t in ids)
            row["windows"][wn] = {
                "n": n, "pct_known": pct(n, known),
                "ci": wilson(n, known),
                "lower_all": pct(n, tot), "upper_all": pct(n + miss, tot),
            }
        rows.append(row)
    return rows


def main():
    year_obj = load("year_all")
    year_map = intmap(year_obj)
    years = [str(y) for y in range(2011, 2023)]
    assert list(year_map.keys()) == years, list(year_map.keys())
    total = sum(year_map.values())
    assert total == 59923

    time_all = load("time_all")
    time_dist = load("time_dist")
    overall_bins = bins(time_all)
    known = sum(overall_bins.values())
    missing = total - known
    assert known == 52329 and missing == 7594

    # optional boundary checks for 2023 coverage
    load("year_2023_range"); load("year_2023_single"); load("time_2023_single")

    # ---------- annual_year_panel ----------
    annual = []
    year_time = {}
    for y in years:
        b = bins(load("time_" + y))
        year_time[y] = b
        tot = int(year_map[y])
        k = sum(b.values())
        miss = tot - k
        day = b["I3X"] + b["I4X"]
        night = b["I1X"] + b["I2X"]
        eve = b["I5X"] + b["I6X"]
        mc = wilson(miss, tot)
        annual.append({
            "year": y, "total": tot, "time_known": k, "time_missing": miss,
            "missing_pct": pct(miss, tot), "missing_ci_low": mc[0], "missing_ci_high": mc[1],
            "bins": b, "pct": {t: pct(b[t], k) for t in TIME_IDS},
            "day_n": day, "day_pct": pct(day, k), "night_n": night, "night_pct": pct(night, k),
            "eve_n": eve, "eve_pct": pct(eve, k),
        })
    assert sum(r["time_known"] for r in annual) == known
    assert all(r["time_missing"] >= 0 for r in annual)
    hdr = ["year", "total", "time_known", "time_missing", "missing_pct", "missing_ci_low", "missing_ci_high"]
    hdr += TIME_IDS + ["pct_" + t for t in TIME_IDS]
    hdr += ["day_n", "day_pct", "night_n", "night_pct", "eve_n", "eve_pct"]
    rows = [[r["year"], r["total"], r["time_known"], r["time_missing"], r["missing_pct"],
             r["missing_ci_low"], r["missing_ci_high"]]
            + [r["bins"][t] for t in TIME_IDS] + [r["pct"][t] for t in TIME_IDS]
            + [r["day_n"], r["day_pct"], r["night_n"], r["night_pct"], r["eve_n"], r["eve_pct"]]
            for r in annual]
    meta_panels = [write_csv("annual_year_panel.csv", hdr, rows)]

    # ---------- time_bin_panel ----------
    trows = []
    for t in TIME_IDS:
        n = overall_bins[t]
        ci = wilson(n, known)
        trows.append([t, TIME_SHORT[t], TIME_LABEL[t], n, pct(n, known), ci[0], ci[1],
                      pct(n, total), pct(n + missing, total)])
    meta_panels.append(write_csv(
        "time_bin_panel.csv",
        ["id", "short", "label", "n", "pct_known", "ci_low", "ci_high", "pct_all_lower", "pct_all_upper"],
        trows))

    # ---------- event / industry / occupation / source panels ----------
    event_rows = group_rows(load("event_all"), lambda c: load("time_event_" + c), EVENTS)
    industry_rows = group_rows(load("chart_T_1"), lambda c: load("time_ind_" + c), INDUSTRIES)
    occ_rows = group_rows(load("chart_T_O"), lambda c: load("time_occ_" + c), OCCUPATIONS)
    source_rows = group_rows(load("chart_T_S"), lambda c: load("time_src_" + c), SOURCES)

    assert sum(r["total"] for r in event_rows) == 59843
    assert sum(r["time_known"] for r in event_rows) == 52076
    assert sum(r["total"] for r in industry_rows) == 59016
    assert sum(r["time_known"] for r in industry_rows) == 51406
    assert sum(r["total"] for r in occ_rows) == 59694
    assert sum(r["time_known"] for r in occ_rows) == 51794
    assert sum(r["total"] for r in source_rows) == 59923
    assert sum(r["time_known"] for r in source_rows) == 52277

    gp_hdr = ["code", "label", "total", "time_known", "time_missing", "missing_pct"]
    gp_hdr += TIME_IDS + ["pct_" + t for t in TIME_IDS]
    gp_hdr += ["night_n", "night_pct", "night_ci_low", "night_ci_high",
               "day_n", "day_pct", "day_ci_low", "day_ci_high",
               "eve_n", "eve_pct", "eve_ci_low", "eve_ci_high",
               "late_n", "late_pct", "late_ci_low", "late_ci_high"]

    def gp_rows(rows):
        out = []
        for r in rows:
            w = r["windows"]
            out.append(
                [r["code"], r["label"], r["total"], r["time_known"], r["time_missing"], r["missing_pct"]]
                + [r["bins"][t] for t in TIME_IDS] + [r["pct_known"][t] for t in TIME_IDS]
                + [w["night_0000_0759"]["n"], w["night_0000_0759"]["pct_known"],
                   w["night_0000_0759"]["ci"][0], w["night_0000_0759"]["ci"][1],
                   w["daytime_0800_1559"]["n"], w["daytime_0800_1559"]["pct_known"],
                   w["daytime_0800_1559"]["ci"][0], w["daytime_0800_1559"]["ci"][1],
                   w["evening_1600_2359"]["n"], w["evening_1600_2359"]["pct_known"],
                   w["evening_1600_2359"]["ci"][0], w["evening_1600_2359"]["ci"][1],
                   w["late_evening_2000_2359"]["n"], w["late_evening_2000_2359"]["pct_known"],
                   w["late_evening_2000_2359"]["ci"][0], w["late_evening_2000_2359"]["ci"][1]])
        return out

    meta_panels.append(write_csv("event_time_panel.csv", gp_hdr, gp_rows(event_rows)))
    meta_panels.append(write_csv("industry_time_panel.csv", gp_hdr, gp_rows(industry_rows)))
    meta_panels.append(write_csv("occupation_time_panel.csv", gp_hdr, gp_rows(occ_rows)))
    meta_panels.append(write_csv("source_time_panel.csv", gp_hdr, gp_rows(source_rows)))

    # ---------- year_coverage_panel ----------
    cov_rows = []
    for y in years:
        ind = intmap(load("t1_" + y))
        occ = intmap(load("to_" + y))
        ind_s = sum(ind.values())
        occ_s = sum(occ.values())
        nat = int(year_map[y])
        cov_rows.append([y, nat, ind_s, nat - ind_s, round(100.0 * ind_s / nat, 2),
                         occ_s, nat - occ_s, round(100.0 * occ_s / nat, 2)])
    meta_panels.append(write_csv(
        "year_coverage_panel.csv",
        ["year", "national_total", "industry_sum", "industry_gap", "industry_coverage_pct",
         "occupation_sum", "occupation_gap", "occupation_coverage_pct"], cov_rows))

    # ---------- dimension_coverage_panel ----------
    dim_names = [
        ("sex", "dim_sex", "T=GE sex"),
        ("age", "dim_age", "T=A age"),
        ("worker_status", "dim_worker_status", "T=W worker status"),
        ("worker_activity", "dim_worker_activity", "T=X worker activity"),
        ("worker_location", "dim_worker_location", "T=Y worker location"),
        ("race", "dim_race", "T=R race"),
        ("ownership", "dim_ownership", "T=H ownership"),
        ("nature", "dim_nature", "T=N nature of injury"),
        ("part_of_body", "dim_part_of_body", "T=PA part of body"),
        ("government_industry", "dim_government_industry", "T=9 government industry, not additive with T=1"),
        ("private_industry", "dim_private_industry", "T=1 private industry chart, same as industry table"),
    ]
    dim_rows = []
    dim_integrity = {}
    for label, fname, note in dim_names:
        m = intmap(load(fname))
        s = sum(m.values())
        dim_integrity[label] = {"groups": len(m), "sum": s, "gap": total - s,
                                "coverage_pct": round(100.0 * s / total, 2)}
        dim_rows.append([label, len(m), s, total - s, round(100.0 * s / total, 2), note])
    meta_panels.append(write_csv(
        "dimension_coverage_panel.csv",
        ["dimension", "groups", "sum", "gap_vs_total", "coverage_pct", "note"], dim_rows))

    # ---------- bounds_panel ----------
    nat_window = {}
    for wn, ids in WINDOWS.items():
        n = sum(overall_bins[t] for t in ids)
        nat_window[wn] = {"n": n, "pct": pct(n, known), "lower_all": pct(n, total),
                          "upper_all": pct(n + missing, total)}
    b_hdr = ["dimension", "code", "label", "total", "time_known", "time_missing", "missing_pct",
             "window", "n_known", "pct_known", "ci_low", "ci_high", "pct_all_lower", "pct_all_upper",
             "national_pct_known", "diff_vs_national_pp", "extreme_position"]
    b_rows = []
    for dim, rows in [("event", event_rows), ("industry", industry_rows),
                      ("occupation", occ_rows), ("source", source_rows)]:
        for r in rows:
            for wn in WINDOWS:
                w = r["windows"][wn]
                natp = nat_window[wn]["pct"]
                diff = round(w["pct_known"] - natp, 2) if w["pct_known"] is not None else None
                if w["lower_all"] is None:
                    pos = "unknown"
                elif w["lower_all"] > natp:
                    pos = "above_robust"
                elif w["upper_all"] < natp:
                    pos = "below_robust"
                else:
                    pos = "crosses_national"
                b_rows.append([dim, r["code"], r["label"], r["total"], r["time_known"], r["time_missing"],
                               r["missing_pct"], wn, w["n"], w["pct_known"],
                               w["ci"][0], w["ci"][1], w["lower_all"], w["upper_all"],
                               natp, diff, pos])
    meta_panels.append(write_csv("bounds_panel.csv", b_hdr, b_rows))
    assert len(b_rows) == (7 + 20 + 23 + 9) * 4

    meta = {
        "generated": GENERATED,
        "task": "B-17 / round-019 候选 2 阶段 2 派生面板",
        "source": "NIOSH Worker Health Charts, Fatal Injuries (BLS CFOI), chart bls-fw",
        "endpoint": ENDPOINT,
        "years": years,
        "total": total,
        "time_known": known,
        "time_missing": missing,
        "panels": meta_panels,
        "inputs": INPUTS,
        "row_counts": {
            "annual_year_panel": len(annual),
            "time_bin_panel": len(trows),
            "event_time_panel": len(event_rows),
            "industry_time_panel": len(industry_rows),
            "occupation_time_panel": len(occ_rows),
            "source_time_panel": len(source_rows),
            "year_coverage_panel": len(cov_rows),
            "dimension_coverage_panel": len(dim_rows),
            "bounds_panel": len(b_rows),
        },
        "dimension_integrity": dim_integrity,
        "national_window_shares": nat_window,
        "checks": {
            "year_sum_59923": total == 59923,
            "known_time_52329": known == 52329,
            "missing_time_7594": missing == 7594,
            "event_chart_sum_59843": sum(r["total"] for r in event_rows) == 59843,
            "event_known_sum_52076": sum(r["time_known"] for r in event_rows) == 52076,
            "industry_chart_sum_59016": sum(r["total"] for r in industry_rows) == 59016,
            "industry_known_sum_51406": sum(r["time_known"] for r in industry_rows) == 51406,
            "occupation_chart_sum_59694": sum(r["total"] for r in occ_rows) == 59694,
            "occupation_known_sum_51794": sum(r["time_known"] for r in occ_rows) == 51794,
            "source_chart_sum_59923": sum(r["total"] for r in source_rows) == 59923,
            "source_known_sum_52277": sum(r["time_known"] for r in source_rows) == 52277,
        },
    }
    assert all(meta["checks"].values())
    with open(os.path.join(OUT, "build_meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)

    print("wrote panels to", OUT)
    for p in meta_panels:
        print(" ", p["file"], p["rows"], "rows", p["bytes"], "bytes", p["sha256"][:12])
    print("inputs:", len(INPUTS), "total bytes:", sum(v["bytes"] for v in INPUTS.values()))
    print("national window shares:", nat_window)


if __name__ == "__main__":
    main()
