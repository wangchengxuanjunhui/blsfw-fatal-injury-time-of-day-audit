# -*- coding: utf-8 -*-
"""Build Appendix_en_v1_BMCPH.md from stage 2 panels and results JSON."""
from __future__ import annotations

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent.parent.parent / "阶段3-B-职业伤害时点"
S2 = HERE.parent / "阶段2-B-职业伤害时点"
R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))


def read_csv(name):
    with open(S2 / name, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def n(x):
    return f"{int(x):,}"


lines = []
A = lines.append

A("# Appendix: supplementary tables for the consistency and availability audit of time of day of fatal occupational injuries, United States, 2011–2022")
A("")
A("Additional file 1 for Manuscript_en_v2_BMCPH.md. Tables A1–A6 are derived from the 116 cached NIOSH Worker Health Charts responses, the stage 2 analysis panels (stage 2-B occupational injury time-of-day panels), results_stage2.json and simultaneous_bounds_classification.json. The residual total minus the six time bins is called unallocated time of injury; it may reflect true missing time, small-cell suppression or chart construction. Percentages in the six bins and four windows use time-allocated deaths in the same group as the denominator.")
A("")

# ---------------- Table A1 event
A("## Table A1. Time-of-day distribution by event type, 2011–2022")
A("")
A("| Event type | Total | Time allocated | Unallocated time (%) | 00:00–03:59 % | 04:00–07:59 % | 08:00–11:59 % | 12:00–15:59 % | 16:00–19:59 % | 20:00–23:59 % | Night % | Daytime % | Evening % | Late evening % |")
A("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for r in read_csv("event_time_panel.csv"):
    A("| {label} | {total} | {known} | {miss} ({mp}%) | {b1} | {b2} | {b3} | {b4} | {b5} | {b6} | {night} | {day} | {eve} | {late} |".format(
        label=r["label"], total=n(r["total"]), known=n(r["time_known"]), miss=n(r["time_missing"]), mp=f"{float(r['missing_pct']):.2f}",
        b1=r["pct_I1X"], b2=r["pct_I2X"], b3=r["pct_I3X"], b4=r["pct_I4X"], b5=r["pct_I5X"], b6=r["pct_I6X"],
        night=r["night_pct"], day=r["day_pct"], eve=r["eve_pct"], late=r["late_pct"]))
A("")
A("Note. Percentages are of time-allocated deaths within each event group. Total deaths in the event chart sum to 59,843 (99.87% of the national total). The national chart total is 59,923, time-allocated 52,329.")
A("")

# ---------------- Table A2 industry
A("## Table A2. Time-of-day distribution by industry, 2011–2022")
A("")
A("| Industry | Total | Time allocated | Unallocated time (%) | Night % | Daytime % | Evening % | Late evening % |")
A("|---|---:|---:|---:|---:|---:|---:|---:|")
for r in read_csv("industry_time_panel.csv"):
    A(f"| {r['label']} | {n(r['total'])} | {n(r['time_known'])} | {float(r['missing_pct']):.2f} | {r['night_pct']} | {r['day_pct']} | {r['eve_pct']} | {r['late_pct']} |")
A("")
A("Note. Percentages are of time-allocated deaths within each industry group. Total deaths in the industry chart sum to 59,016 (98.49% of the national total), time-allocated deaths 51,406 (98.24% of 52,329). Industry codes follow the WHC T=1 chart.")
A("")

# ---------------- Table A3 occupation
A("## Table A3. Time-of-day distribution by occupation, 2011–2022")
A("")
A("| Occupation | Total | Time allocated | Unallocated time (%) | Night % | Daytime % | Evening % | Late evening % |")
A("|---|---:|---:|---:|---:|---:|---:|---:|")
for r in read_csv("occupation_time_panel.csv"):
    A(f"| {r['label']} | {n(r['total'])} | {n(r['time_known'])} | {float(r['missing_pct']):.2f} | {r['night_pct']} | {r['day_pct']} | {r['eve_pct']} | {r['late_pct']} |")
A("")
A("Note. Percentages are of time-allocated deaths within each occupation group. Total deaths in the occupation chart sum to 59,694 (99.62% of the national total), time-allocated deaths 51,794 (98.98% of 52,329). Occupation codes follow the WHC T=O chart.")
A("")

# ---------------- Table A4 source
A("## Table A4. Time-of-day distribution by source of injury, 2011–2022")
A("")
A("| Source of injury | Total | Time allocated | Unallocated time (%) | 00:00–03:59 % | 04:00–07:59 % | 08:00–11:59 % | 12:00–15:59 % | 16:00–19:59 % | 20:00–23:59 % | Night % | Daytime % | Evening % | Late evening % |")
A("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for r in read_csv("source_time_panel.csv"):
    A("| {label} | {total} | {known} | {miss} ({mp}%) | {b1} | {b2} | {b3} | {b4} | {b5} | {b6} | {night} | {day} | {eve} | {late} |".format(
        label=r["label"], total=n(r["total"]), known=n(r["time_known"]), miss=n(r["time_missing"]), mp=f"{float(r['missing_pct']):.2f}",
        b1=r["pct_I1X"], b2=r["pct_I2X"], b3=r["pct_I3X"], b4=r["pct_I4X"], b5=r["pct_I5X"], b6=r["pct_I6X"],
        night=r["night_pct"], day=r["day_pct"], eve=r["eve_pct"], late=r["late_pct"]))
A("")
A("Note. Percentages are of time-allocated deaths within each source group. Total deaths in the source chart sum to 59,923 (100.00% of the national total), time-allocated deaths 52,277 (99.90% of 52,329). Source codes follow the WHC T=S chart.")
A("")

# ---------------- Table A5 annual
A("## Table A5. Annual time-of-day series, 2011–2022")
A("")
A("| Year | Total | Time allocated | Unallocated time (%) | 00:00–03:59 | 04:00–07:59 | 08:00–11:59 | 12:00–15:59 | 16:00–19:59 | 20:00–23:59 | Daytime % | Night % | Evening % | Late evening % |")
A("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for r in read_csv("annual_year_panel.csv"):
    A(f"| {r['year']} | {n(r['total'])} | {n(r['time_known'])} | {n(r['time_missing'])} ({float(r['missing_pct']):.2f}) | {n(r['I1X'])} | {n(r['I2X'])} | {n(r['I3X'])} | {n(r['I4X'])} | {n(r['I5X'])} | {n(r['I6X'])} | {r['day_pct']} | {r['night_pct']} | {r['eve_pct']} | {r['pct_I6X']} |")
A("")
A("Note. Bins show counts; window columns show percentages of time-allocated deaths in that year. Unallocated time is shown as count (%). Annual unallocated share rose by 0.5765 percentage points per year (SE 0.0624; t=9.235; p=3.28×10⁻⁶; 95% CI 0.4374–0.7156; R²=0.895).")
A("")

# ---------------- Table A6 measurement audit
ma = R["measurement_audit"]
cc = ma["cross_chart"]
A("## Table A6. Consistency audit of public charts")
A("")
A("### A6.1. Cross-chart totals relative to the national total, 2011–2022")
A("")
A("| Dimension | Chart total | Gap vs national total | Coverage % | Time-allocated total | Gap vs national time chart | % of time-allocated total | Time-allocated coverage % |")
A("|---|---:|---:|---:|---:|---:|---:|---:|")
names = {"event": "Event type", "industry": "Industry", "occupation": "Occupation", "source": "Source"}
for k in ["event", "industry", "occupation", "source"]:
    v = cc[k]
    A(f"| {names[k]} | {n(v['chart_sum'])} | {v['gap_vs_total']} | {v['coverage_pct']:.2f} | {n(v['known_sum'])} | {v['known_residual_vs_overall']} | {v['known_residual_pct']:.2f} | {v['known_coverage_pct']:.2f} |")
A("")
A("Note. The national total is 59,923 deaths. The national time chart is 52,329 time-allocated deaths. Gaps are chart sum minus the national figure. Coverage is chart sum divided by the national figure.")
A("")
A("### A6.2. Annual coverage of industry and occupation charts")
A("")
A("| Year | National total | Industry gap | Industry coverage % | Occupation gap | Occupation coverage % |")
A("|---|---:|---:|---:|---:|---:|")
for r in read_csv("year_coverage_panel.csv"):
    A(f"| {r['year']} | {n(r['national_total'])} | {r['industry_gap']} | {r['industry_coverage_pct']} | {r['occupation_gap']} | {r['occupation_coverage_pct']} |")
A("")
yc = ma["year_coverage"]
A("Note. In 2011–2019, industry gaps were 1, 3, 0, 0, 0, 2, 4, 5 and 8 (total 23; mean coverage 99.95%), and occupation gaps were 1, 4, 1, 0, 2, 3, 3, 4 and 9 (total 27; mean 99.94%). In 2020–2022, industry gaps were 266, 302 and 316 (total 884; mean 94.28%; 5.73% of 15,440 deaths), and occupation gaps were 65, 71 and 66 (total 202; mean 98.69%; 1.31%).")
A("")
A("### A6.3. Filtered sex chart (T=GE) versus main charts")
A("")
A("| Dimension | Main chart total | Filtered sex chart total | Difference | Difference % | Groups differing | Groups lower | Groups higher | Largest group difference |")
A("|---|---:|---:|---:|---:|---:|---:|---:|---|")
fg = ma["filtered_gender_chart"]
for k in ["industry", "occupation", "source"]:
    v = fg[k]
    mad = v["max_abs_diff"]
    A(f"| {names[k]} | {n(v['chart_total'])} | {n(v['filtered_total'])} | {v['diff_total']} | {v['diff_pct_total']:.2f} | {v['n_groups_differing']}/{v['n_groups']} | {v['n_groups_lower']} | {v['n_groups_higher']} | {mad['label']} ({n(mad['chart_total'])} vs {n(mad['filtered_total'])}; {mad['diff_pct_of_chart']:.2f}%) |")
A("")
A("Note. The filtered sex chart (T=GE) returned lower totals than the main chart in every group where it differed and was not used as a denominator. The mining filtered series was empty in 2020 and 2022.")
A("")
A("### A6.4. Coverage of other chart dimensions, 2011–2022")
A("")
A("| Dimension | Groups | Sum | Gap vs national total | Coverage % | Chart code |")
A("|---|---:|---:|---:|---:|---|")
label_map = {"private_industry": "industry chart (T=1)"}
note_map = {"private_industry": "T=1 industry chart, includes public administration, same as industry table"}
for k in ["sex", "age", "worker_status", "worker_activity", "worker_location", "race", "ownership", "nature", "part_of_body", "government_industry", "private_industry"]:
    v = ma["dimension_coverage"][k]
    label = label_map.get(k, k.replace("_", " "))
    note = note_map.get(k, v["note"])
    A(f"| {label} | {v['groups']} | {n(v['sum'])} | {v['gap_vs_total']} | {v['coverage_pct']:.2f} | {note} |")
A("")
A("Note. Worker activity, worker location and nature of injury have coverage below 91% and were not used for time stratification. Government industry coverage is 7.44% and is not additive with the T=1 industry chart.")
A("")
A("### A6.5. Temporal composition by period")
A("")
A("| Period | Time-allocated deaths | 00:00–03:59 % | 04:00–07:59 % | 08:00–11:59 % | 12:00–15:59 % | 16:00–19:59 % | 20:00–23:59 % | Daytime % | Night % | Evening % | Late evening % |")
A("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
per = R["temporal"]["periods"]
for label, key in [("2011–2019", "2011_2019"), ("2020", "2020"), ("2021–2022", "2021_2022"), ("2020–2022", "2020_2022")]:
    p = per[key]
    A(f"| {label} | {n(p['n_known'])} | {p['pct']['I1X']} | {p['pct']['I2X']} | {p['pct']['I3X']} | {p['pct']['I4X']} | {p['pct']['I5X']} | {p['pct']['I6X']} | {p['daytime_0800_1559_pct']} | {p['night_0000_0759_pct']} | {p['evening_1600_2359_pct']} | {p['late_evening_2000_2359_pct']} |")
A("")
A("Note. Six-bin composition did not differ between 2011–2019 and 2020–2022 (chi-square 7.426, df 5, p=0.190804, V 0.0119, n=52,329).")
A("")
A("### A6.6. Robustness analyses")
A("")
rob = R["robustness"]
A("- Event-chart residual reallocation: the 253 time-allocated deaths absent from the event-filter time chart were reallocated in proportion to each event's time-allocated count and then to the national six-bin shares. The maximum change in within-event window share was 0.18 percentage points, the maximum change in overall contribution share was 0.12 percentage points, and event contributions summed to 100.00% after reallocation (99.52% before).")
A(f"- Excluding overexertion and exposure: n={n(rob['exclude_high_missing']['event_remove_overexertion_and_exposure']['n_known'])}, chi-square {rob['exclude_high_missing']['event_remove_overexertion_and_exposure']['test']['chi2']:.3f}, df {rob['exclude_high_missing']['event_remove_overexertion_and_exposure']['test']['df']}, Cramér's V {rob['exclude_high_missing']['event_remove_overexertion_and_exposure']['test']['cramers_v']:.4f}. Excluding only overexertion: chi-square {rob['exclude_high_missing']['event_remove_missing_gt30']['test']['chi2']:.3f}, df {rob['exclude_high_missing']['event_remove_missing_gt30']['test']['df']}, V {rob['exclude_high_missing']['event_remove_missing_gt30']['test']['cramers_v']:.4f}. Excluding five high-unallocated occupation groups (n={n(rob['exclude_high_missing']['occupation_remove_missing_gt30']['n_known'])}): V {rob['exclude_high_missing']['occupation_remove_missing_gt30']['test']['cramers_v']:.4f}.")
A(f"- Merging occupations with fewer than 200 total deaths (computer and mathematical 129; legal 134) gave an 'other small occupations' group of 263 deaths (122 time-allocated, 141 unallocated, 53.61% unallocated, 77.87% daytime), with 22 groups and V {rob['merge_small_occupations']['test']['cramers_v']:.4f} (df {rob['merge_small_occupations']['test']['df']}, n={n(rob['merge_small_occupations']['n_known_after'])}).")
A("- Raising the minimum group size from 100 to 500 changed the top-five daytime and unallocated-time lists for events, industries and occupations, while source rankings were unchanged because all nine source groups had at least 987 deaths.")
A("- Excluding 2020 from the annual trend: unallocated-time slope +0.5775 percentage points per year (p=1.56×10⁻⁵), daytime slope −0.0855 (p=0.2186). In 2011–2019: unallocated-time +0.5950 (p=0.000735), daytime +0.0720 (p=0.229).")
A("- Simultaneous worst-case classification across the 236 group-window cells: 9 above the national bounds (group lower bound > national upper bound), 5 below (group upper bound < national lower bound) and 222 indeterminate. Under the one-sided comparison against the national time-allocated share, 49 were above, 15 below and 172 crossed it. Among the eight illustrative groups, 3 were above simultaneous bounds (construction daytime, transportation and warehousing night, accommodation and food services late evening), 3 exceeded the national time-allocated share only (falls daytime, retail trade late evening, violence evening) and 2 crossed it (exposure daytime, health care and social assistance night). See A6.8.")
A("")

# ---------------- External validation details
A("### A6.7. External anchors")
A("")
ev = R["external_validation"]
A("| Year | WHC annual total | BLS published total | Match |")
A("|---|---:|---:|---|")
for p in ev["bls_annual"]["pairs"]:
    A(f"| {p['year']} | {p['niosh_whc']} | {p['bls_published']} | {'Yes' if p['match'] else 'No'} |")
A("")
A("Note. Event-type totals for 2016, 2017, 2020, 2021 and 2022 matched in 30 of 30 cells (five years times six BLS published event categories; overexertion is not separately published in those tables). The CPWR March 2024 bulletin reported the largest number of construction fatal falls per hour in 10:00–12:59 (38.3 per hour in 2022); our construction daytime share was 71.85% (bounds 62.67–75.44) and falls daytime share 74.16% (60.60–78.89), compared with a national daytime share of 56.75%.")
A("")

_bp = {(r["dimension"], r["code"], r["window"]): r for r in read_csv("bounds_panel.csv")}
BOUNDS_LOOKUP = {}
for _g in json.loads((HERE / "simultaneous_bounds_classification.json").read_text(encoding="utf-8"))["key_groups"]:
    _key = _g["key"]
    _dim = {"construction_daytime":"industry","falls_daytime":"event","exposure_daytime":"event","transportation_night":"industry","retail_late_evening":"industry","accommodation_late_evening":"industry","violence_evening":"event","health_care_night":"industry"}[_key]
    _code = {"construction_daytime":"GP2CON","falls_daytime":"4XXXXX","exposure_daytime":"5XXXXX","transportation_night":"SP2TRW","retail_late_evening":"SP2RET","accommodation_late_evening":"SP2AFS","violence_evening":"1XXXXX","health_care_night":"SP2HSA"}[_key]
    BOUNDS_LOOKUP[_key] = {"nwin": int(_bp[(_dim, _code, _g["window"])]["n_known"])}
A("### A6.8. Simultaneous worst-case bounds classification for the eight illustrative groups")
A("")
sim = json.loads((HERE / "simultaneous_bounds_classification.json").read_text(encoding="utf-8"))
A("| Group | Window | Allocated in window (n) | Group bounds (%) | National bounds (%) | Lower minus national upper (pp) | Simultaneous class | One-sided vs national share |")
A("|---|---|---:|---|---|---:|---|---|")
for g in sim["key_groups"]:
    wl = {'daytime_0800_1559': 'Daytime 08:00–15:59', 'night_0000_0759': 'Night 00:00–07:59', 'evening_1600_2359': 'Evening 16:00–23:59', 'late_evening_2000_2359': 'Late evening 20:00–23:59'}.get(g['window'], g['window'])
    cl = {'above_simultaneous': 'Above national bounds', 'above_known_share_only': 'Above national share, one-sided only', 'crosses_known_share': 'Indeterminate (crosses)', 'below_simultaneous': 'Below national bounds', 'below_known_share_only': 'Below national share, one-sided only'}.get(g['simultaneous_class'], g['simultaneous_class'])
    os_ = {'above': 'above', 'below': 'below', 'crosses': 'crosses'}.get(g['one_sided_vs_known'], g['one_sided_vs_known'])
    bp = BOUNDS_LOOKUP[(g["key"])] if "BOUNDS_LOOKUP" in globals() else None
    nwin = bp["nwin"] if bp else ""
    margin = f"{g['pct_all_lower'] - g['national_upper']:+.2f}"
    A(f"| {g['label']} | {wl} | {nwin} | {g['pct_all_lower']:.2f}–{g['pct_all_upper']:.2f} | {g['national_lower']:.2f}–{g['national_upper']:.2f} | {margin} | {cl} | {os_} |")
A("")
A("Note. Above simultaneous: group lower bound exceeds the national upper bound in the same window. Above known-share only: group lower bound exceeds the national time-allocated percentage but not the national upper bound. Crosses: group bounds span the national time-allocated percentage. Across all 236 group-window cells, the simultaneous classes were 9 above, 5 below and 222 indeterminate. The full 236-cell classification is provided as simultaneous_bounds_all236.csv (Additional file 3).")
A("")

out = HERE / "Appendix_en_v2_BMCPH.md"
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("wrote", out, out.stat().st_size, "bytes", len(lines), "lines")
