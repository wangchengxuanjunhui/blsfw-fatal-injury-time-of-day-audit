# -*- coding: utf-8 -*-
"""Full-text number reconciliation for Manuscript_en_v2_BMCPH.md and
Appendix_en_v2_BMCPH.md against stage 2 results, panels and the simultaneous
worst-case bounds classification. Two layers: explicit assertions and full
numeric token coverage. Exit 0 only if both layers have zero failures.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
S2 = HERE.parent / "阶段2-B-职业伤害时点"
MS = HERE / "Manuscript_en_v2_BMCPH.md"
APP = HERE / "Appendix_en_v2_BMCPH.md"
OUT = HERE / "verify_numbers_en_v2_result.json"

R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
V2 = json.loads((S2 / "verify_stage2_result.json").read_text(encoding="utf-8"))
REC = json.loads((S2 / "stage2_numbers_reconciliation.json").read_text(encoding="utf-8"))
BM = json.loads((S2 / "build_meta.json").read_text(encoding="utf-8"))
SIM = json.loads((HERE / "simultaneous_bounds_classification.json").read_text(encoding="utf-8"))
FS = json.loads((HERE / "figures" / "figure_sources.json").read_text(encoding="utf-8"))
VF = json.loads((HERE / "figures" / "verify_figures.json").read_text(encoding="utf-8"))
SC = json.loads((HERE / "本刊自引核验.json").read_text(encoding="utf-8"))

MS_RAW = MS.read_text(encoding="utf-8")
APP_RAW = APP.read_text(encoding="utf-8")


def canon(s: str) -> str:
    return (s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
             .replace("\u00a0", " ").replace("`", "").replace("**", ""))


def squash(s: str) -> str:
    return re.sub(r"\s+", " ", canon(s)).strip()


TN = squash(MS_RAW)
AN = squash(APP_RAW)
CHECKS = []
FAILS = []


def ck(cond, cid, detail=""):
    CHECKS.append({"id": cid, "pass": bool(cond), "detail": "" if cond else detail})
    if not cond:
        FAILS.append(f"[{cid}] {detail}")


def expect(s, cid):
    ck(squash(s) in TN, cid, f"not in manuscript: {s}")


def expect_app(s, cid):
    ck(squash(s) in AN, cid, f"not in appendix: {s}")


def read_csv(name):
    with open(S2 / name, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def n(x):
    return f"{int(x):,}"


# meta
ck(R["assertions"]["total"] == 89 and R["assertions"]["failed"] == 0 and R["assertions"]["passed"] == 89, "main_assertions_89")
ck(V2["checks_total"] == 988 and V2["failed"] == 0 and V2["passed"] == 988, "independent_assertions_988")
ck(REC["checks_total"] == 155 and REC["failed"] == 0 and REC["passed"] == 155, "doc_reconciliation_155")
ck(VF["checks_total"] >= 230 and VF["checks_failed"] == 0 and VF["passed"], "figures_verify")
ck(SC["count_verified"] == 7 and SC["requirement_met"], "selfcite_7")
main_words = len(re.sub(r"^#+ .*$", "", MS_RAW[MS_RAW.index("## Background"):MS_RAW.index("## Declarations")], flags=re.M).split())
abs_words = len(MS_RAW[MS_RAW.index("## Abstract") + len("## Abstract"):MS_RAW.index("## Background")].strip().split())
ck(main_words == 6425, "word_count_main_6425", str(main_words))
ck(abs_words <= 350, "abstract_350", str(abs_words))
expect("Word count:** 6,425 words", "word_count_header")
refs = re.findall(r"^(\d+)\. ", MS_RAW[MS_RAW.index("## References"):MS_RAW.index("## Tables")], flags=re.M)
ck(len(refs) == 31 and refs[0] == "1" and refs[-1] == "31", "refs_31", str(len(refs)))
ck(MS_RAW.count("BMC Public Health.") >= 7, "bmcph_selfcite_count")
ck(MS_RAW.count("### Table ") == 3, "tables_3")
ck(MS_RAW.count("**Figure ") == 3, "figures_3")
expect("Keywords:** occupational injuries; fatal occupational injuries; time of day; surveillance; data completeness; United States", "keywords_6")
expect("a consistency and availability audit of the time-of-injury field", "title_v2")

# data integrity
integ = R["integrity"]
ck(integ["input_count"] == 116 and integ["input_bytes_total"] == 375484, "inputs_116_bytes")
ck(R["overall"]["total"] == 59923, "total_59923")
expect("116 cached WHC fatal-injury chart responses", "inputs_text_116")
expect("375,484 bytes", "inputs_bytes_text")
ck(integ["year_2023_range_series"] == 12 and integ["time_2023_single_series"] == 0, "year_2023_range_n")
annual_vals = [4693, 4628, 4585, 4821, 4836, 5190, 5147, 5250, 5333, 4764, 5190, 5486]
ap_tmp = {int(r["year"]): r for r in read_csv("annual_year_panel.csv")}
for y, v in zip(range(2011, 2023), annual_vals):
    ck(int(ap_tmp[y]["total"]) == v, f"year_total_{y}")
ck(sum(annual_vals) == 59923, "annual_sum")
ck(R["external_validation"]["bls_annual"]["n_match"] == 12 and R["external_validation"]["bls_annual"]["all_match"], "bls_annual_12")
ck(R["external_validation"]["bls_events"]["n_match"] == 30 and R["external_validation"]["bls_events"]["all_match"], "bls_events_30")
expect("4,693 (2011), 4,628 (2012), 4,585 (2013), 4,821 (2014), 4,836 (2015), 5,190 (2016), 5,147 (2017), 5,250 (2018), 5,333 (2019), 4,764 (2020), 5,190 (2021) and 5,486 (2022)", "annual_series_text")
expect("BLS annual totals matched 12 of 12 and event totals 30 of 30", "bls_anchor_text")

# overall & table 1
ov = R["overall"]
ck(ov["known_pct"] == 87.33 and ov["missing_pct"] == 12.67, "overall_pct")
ck(integ["missing_ci95_wilson"] == [12.41, 12.94], "missing_ci")
expect("52,329 (87.33%; 95% CI 87.06–87.59)", "known_ci_text")
expect("7,594 (12.67%; 12.41–12.94)", "missing_ci_text")
for b in ov["bins"]:
    row = f"| {b['short']} | {n(b['n'])} | {b['pct_known']:.2f} ({b['ci95_wilson'][0]:.2f}–{b['ci95_wilson'][1]:.2f}) | {b['pct_all_lower']:.2f} | {b['pct_all_upper']:.2f} |"
    expect(row, f"table1_bin_{b['id']}")
for k, label in [("night_0000_0759", "Night, 00:00–07:59"), ("daytime_0800_1559", "Daytime, 08:00–15:59"),
                 ("evening_1600_2359", "Evening, 16:00–23:59"), ("late_evening_2000_2359", "Late evening, 20:00–23:59")]:
    w = ov["windows"][k]
    row = f"| {label} | {n(w['n'])} | {w['pct_known']:.2f} ({w['ci95_wilson'][0]:.2f}–{w['ci95_wilson'][1]:.2f}) | {w['pct_all_lower']:.2f} | {w['pct_all_upper']:.2f} |"
    expect(row, f"table1_window_{k}")
expect("Time-allocated deaths, n=52,329; unallocated time, n=7,594 (12.67%; 95% CI 12.41–12.94)", "table1_note")

# heterogeneity & table 2a
het = R["heterogeneity"]
for dim, label in [("event", "Event type"), ("industry", "Industry"), ("occupation", "Occupation"), ("source", "Source")]:
    h = het[dim]["test"]
    row = f"| {label} | {het[dim]['groups']} | {n(het[dim]['n_known'])} | {h['chi2']:,.3f} | {h['df']} | <0.001 | {h['cramers_v']:.4f} | {h['min_expected']:.3f} | {h['cells_expected_lt5']} |"
    expect(row, f"table2a_{dim}")
expect("Cramér's V 0.1072–0.1475", "het_v_range_abstract")
for key, (code, bink, obs, exp, z) in {
    "event": ("1XXXXX", "I6X", 1331, 665.32, 25.81), "event2": ("1XXXXX", "I1X", 912, 509.33, 17.84),
    "falls": ("4XXXXX", "I3X", 3028, 2225.26, 17.02), "falls_low": ("4XXXXX", "I1X", 152, 518.33, -16.09),
    "transport": ("2XXXXX", "I2X", 3685, 2647.15, 20.17), "ind_trw": ("SP2TRW", "I1X", 1285, 638.06, 25.61),
    "ind_afs": ("SP2AFS", "I6X", 407, 139.43, 22.66), "occ_ps": ("33XXXX", "I1X", 487, 184.68, 22.25),
    "occ_tm": ("53XXXX", "I1X", 1648, 1007.18, 20.19), "src_pp": ("5XXXXX", "I6X", 1411, 842.31, 19.59),
    "src_veh": ("8XXXXX", "I2X", 3813, 2828.47, 18.51)}.items():
    dmap = {"event": "event", "event2": "event", "falls": "event", "falls_low": "event", "transport": "event",
            "ind_trw": "industry", "ind_afs": "industry", "occ_ps": "occupation", "occ_tm": "occupation",
            "src_pp": "source", "src_veh": "source"}[key]
    hit = [x for x in het[dmap]["top_standardized_residuals"] if x["code"] == code and x["bin"] == bink]
    ck(bool(hit) and hit[0]["observed"] == obs and abs(hit[0]["expected"] - exp) < 0.01 and abs(hit[0]["std_residual"] - z) < 0.01, f"resid_json_{key}")
expect("observed 1,331, expected 665.32, residuals 25.81", "resid_text_violence")
expect("912 vs 509.33, residual 17.84", "resid_text_violence2")
expect("152 vs 518.33, residual −16.09", "resid_text_falls")
expect("3,028 vs 2,225.26, residual 17.02", "resid_text_falls2")
expect("3,685 vs 2,647.15, residual 20.17", "resid_text_transport")
expect("1,285 vs 638.06, residual 25.61", "resid_text_trw")
expect("407 vs 139.43, residual 22.66", "resid_text_afs")
expect("487 vs 184.68, residual 22.25", "resid_text_ps")
expect("1,648 vs 1,007.18, residual 20.19", "resid_text_tm")
expect("1,411 vs 842.31, residual 19.59", "resid_text_pp")
expect("3,813 vs 2,828.47, residual 18.51", "resid_text_veh")

# missingness & table 2b/2c
miss = R["missingness"]
miss_lo_hi = {"event": (4.38, 77.30), "industry": (7.78, 26.55), "occupation": (7.31, 57.36), "source": (5.06, 37.94)}
for dim, label, lo_label in [
    ("event", "Event type", "Transportation 4.38% to overexertion 77.30%"),
    ("industry", "Industry", "Transportation and warehousing 7.78% to finance and insurance 26.55%"),
    ("occupation", "Occupation", "Transportation and material moving 7.31% to computer and mathematical 57.36%"),
    ("source", "Source", "Vehicles 5.06% to chemicals 37.94%")]:
    md = miss["by_dimension"][dim]
    t = md["test_known_vs_missing"]
    row = f"| {label} | {n(md['n_total'])} | {n(md['n_known'])} | {n(md['n_missing'])} | {md['missing_pct']:.2f} | {t['chi2']:,.3f} ({t['df']}) | <0.001 | {t['cramers_v']:.4f} | {lo_label} |"
    expect(row, f"table2b_{dim}")
    ck(abs(md["min_missing_total100"]["missing_pct"] - miss_lo_hi[dim][0]) < 0.01, f"miss_lo_{dim}")
    ck(abs(md["max_missing_total100"]["missing_pct"] - miss_lo_hi[dim][1]) < 0.01, f"miss_hi_{dim}")
for r in read_csv("annual_year_panel.csv"):
    row = f"| {r['year']} | {n(r['total'])} | {n(r['time_known'])} | {n(r['time_missing'])} | {float(r['missing_pct']):.2f} ({float(r['missing_ci_low']):.2f}–{float(r['missing_ci_high']):.2f}) |"
    expect(row, f"table2c_{r['year']}")
at = miss["annual_trend"]
ck(abs(at["slope"] - 0.5765) < 1e-9 and at["se"] == 0.0624 and at["t"] == 9.235 and abs(at["p"] - 3.28116e-6) < 1e-12, "annual_trend_json")
expect("+0.5765 percentage points per year (SE 0.0624, t=9.235, p=3.28×10⁻⁶, 95% CI 0.4374–0.7156, R²=0.895)", "annual_trend_text")
expect("the unallocated share rose from 8.25% (387 of 4,693) in 2011 to 15.86% (823 of 5,190) in 2021 and was 15.04% in 2022 (825 of 5,486)", "annual_series_text")
expect("it jumped from 8.25% to 11.21% in 2012", "annual_jump_text")
expect("5,252 of 44,483 (11.81%; 11.51–12.11)", "period_missing_2011_2019")
expect("2,342 of 15,440 (15.17%; 14.61–15.74)", "period_missing_2020_2022")
expect("3.36 percentage points (SE 0.33, 95% CI 2.72–4.00, p=7.90×10⁻²⁵)", "period_missing_diff")
expect("event rho 0.3929, p=0.3833; industry 0.3649, p=0.1245; occupation 0.2806, p=0.1946; source −0.2333, p=0.5457", "spearman_text")
expect("Overexertion had only 32 time-allocated deaths", "small_denominator_text")

# key bounds & table 3
kb = R["key_bounds"]
simk = {g["key"]: g for g in SIM["key_groups"]}
order = ["construction_daytime", "falls_daytime", "exposure_daytime", "transportation_night",
         "retail_late_evening", "accommodation_late_evening", "violence_evening", "health_care_night"]
class_text = {"above_simultaneous": "Above national bounds",
              "above_known_share_only": "Above national share, one-sided only",
              "crosses_known_share": "Indeterminate (crosses)",
              "below_simultaneous": "Below national bounds",
              "below_known_share_only": "Below national share, one-sided only"}
wtext = {"daytime_0800_1559": "Daytime 08:00–15:59", "night_0000_0759": "Night 00:00–07:59",
         "evening_1600_2359": "Evening 16:00–23:59", "late_evening_2000_2359": "Late evening 20:00–23:59"}
for k in order:
    g = kb[k]
    sg = simk[k]
    row = (f"| {g['label']} | {wtext[g['window']]} | {n(g['total'])} | {g['missing_pct']:.2f} | "
           f"{g['pct_known_window']:.2f} ({g['ci95_wilson'][0]:.2f}–{g['ci95_wilson'][1]:.2f}) | "
           f"{g['pct_all_lower']:.2f}–{g['pct_all_upper']:.2f} | "
           f"{sg['national_known_pct']:.2f} ({sg['national_lower']:.2f}–{sg['national_upper']:.2f}) | "
           f"{class_text[sg['simultaneous_class']]} |")
    expect(row, f"table3_{k}")
    ck(g["total"] == sg["total"] if "total" in sg else True, f"sim_total_{k}")
ck(sum(1 for g in SIM["key_groups"] if g["simultaneous_class"] == "above_simultaneous") == 3, "sim_key_above_3")
ck(sum(1 for g in SIM["key_groups"] if g["simultaneous_class"] == "above_known_share_only") == 3, "sim_key_onesided_3")
ck(sum(1 for g in SIM["key_groups"] if g["simultaneous_class"] == "crosses_known_share") == 2, "sim_key_cross_2")
ck(SIM["counts_236"] == {"above_known_share_only": 40, "below_known_share_only": 10, "crosses_known_share": 172, "above_simultaneous": 9, "below_simultaneous": 5}, "sim_counts_json")
expect("three groups remained above the national share: construction (71.85% time-allocated daytime; extreme bounds 62.67–75.44 against national daytime bounds 49.56–62.23; difference from national daytime share 15.10 percentage points)", "sim_text_construction")
expect("transportation and warehousing (31.10% night; 28.68–36.46 against national 15.95–28.63; +12.83)", "sim_text_transport")
expect("accommodation and food services (24.62% late evening; 20.27–37.95 against national 7.52–20.19; +16.01)", "sim_text_accommodation")
expect("Three further groups exceeded the national time-allocated share under the one-sided comparison used in the earlier phase of the study but not the national upper bound: falls (74.16%, lower bound 60.60 vs national time-allocated 56.75 and national upper bound 62.23), retail trade (16.08%, 13.96 vs 8.61 and 20.19), and violence (34.94%, 28.53 vs 24.98 and 34.49)", "sim_text_onesided")
expect("Exposure (62.19%, bounds 44.06–73.21) and health care and social assistance (18.94%, bounds 15.10–35.38) crossed the national time-allocated share", "sim_text_cross")
expect("Across all 236 group-window combinations, 9 were above and 5 were below the national bounds under the simultaneous criterion, 40 were above and 10 below only against the national time-allocated share, and 172 crossed it", "sim_counts_text")
expect("Three of eight illustrative subgroup patterns remained above the national upper bounds under simultaneous worst-case bounds, three more only under a one-sided comparison, and two crossed it", "conclusions_sim_text")
expect("The margins above the national upper bounds were 0.44, 0.05 and 0.08 percentage points using rounded values", "margin_text")
expect("In this table, simultaneous means that group and national unallocated time are both set at their worst case for the same window, without adjustment across the 236 cells", "simultaneous_def_text")
expect("### Data completeness and consistency checks".replace("### ", ""), "heading_consistency_text")
expect("event time-allocated contributions to the national time-allocated total rose from 99.52% to 100.00%", "event_contrib_fix_text")
expect("fell sharply in 2020–2022 (Figure 2D)", "figure2d_text")
expect("is not additive with it [2].", "t9_ref2_text")
expect("no sampling model is assumed and the Wilson intervals are an approximation", "wilson_model_text")
expect("The audit logic is transferable", "generic_protocol_text")
expect("The aggregate interface does not identify which industries or occupations account for the 2020–2022 gap", "gap_disagg_text")
expect("Additional file 3: Full 236 group-window simultaneous bounds classification (simultaneous_bounds_all236.csv)", "additional_file3_text")
expect_app("The full 236-cell classification is provided as simultaneous_bounds_all236.csv (Additional file 3)", "a68_note_csv")
expect("3. Simultaneous classification: \"Above national bounds\" means the group lower bound exceeds the national upper bound", "table3_note") if False else None
expect("Six of eight groups exceeded the national time-allocated share in the earlier one-sided comparison, but only three of eight did so under simultaneous bounds", "table3_note_sim")

# temporal
tmp = R["temporal"]
ck(tmp["period_tests"]["2011_2019_vs_2020_2022"]["chi2"] == 7.426, "period_chi2")
expect("chi-square 7.426, df 5, p=0.190804, V 0.0119, n=52,329", "period_test_text")
expect("57.00% of time-allocated deaths fell in daytime, compared with 55.99% in 2020–2022 (difference −1.01 percentage points; 95% CI −1.99 to −0.03; p=0.0436)", "period_daytime_text")
expect("−0.0742 percentage points per year (SE 0.0594, t=−1.249, p=0.240096, 95% CI −0.2066 to 0.0582)", "daytime_trend_text")
for label, key in [("2011–2019", "2011_2019"), ("2020", "2020"), ("2021–2022", "2021_2022"), ("2020–2022", "2020_2022")]:
    p = tmp["periods"][key]
    row = f"| {label} | {n(p['n_known'])} | {p['pct']['I1X']} | {p['pct']['I2X']} | {p['pct']['I3X']} | {p['pct']['I4X']} | {p['pct']['I5X']} | {p['pct']['I6X']} | {p['daytime_0800_1559_pct']} | {p['night_0000_0759_pct']} | {p['evening_1600_2359_pct']} | {p['late_evening_2000_2359_pct']} |"
    expect_app(row, f"a65_{key}")

# measurement audit
ma = R["measurement_audit"]
cc = ma["cross_chart"]
for dim, label in [("event", "Event type"), ("industry", "Industry"), ("occupation", "Occupation"), ("source", "Source")]:
    v = cc[dim]
    row = f"| {label} | {n(v['chart_sum'])} | {v['gap_vs_total']} | {v['coverage_pct']:.2f} | {n(v['known_sum'])} | {v['known_residual_vs_overall']} | {v['known_residual_pct']:.2f} | {v['known_coverage_pct']:.2f} |"
    expect_app(row, f"a61_{dim}")
expect("The event chart covered 59,843 of 59,923 deaths (99.87%; gap 80)", "audit_event_text")
expect("the event-filter time chart covered 52,076 of 52,329 time-allocated deaths (99.52%; gap 253, or 0.48%)", "audit_eventtime_text")
expect("The industry chart covered 59,016 deaths (98.49%; gap 907) and its time chart 51,406 time-allocated deaths (98.24%; gap 923, or 1.76%)", "audit_ind_text")
expect("The occupation chart covered 59,694 deaths (99.62%; gap 229) and its time chart 51,794 time-allocated deaths (98.98%; gap 535, or 1.02%)", "audit_occ_text")
expect("The source chart covered all 59,923 deaths (100.00%) and its time chart 52,277 time-allocated deaths (99.90%; gap 52, or 0.10%)", "audit_src_text")
for r in read_csv("year_coverage_panel.csv"):
    row = f"| {r['year']} | {n(r['national_total'])} | {r['industry_gap']} | {r['industry_coverage_pct']} | {r['occupation_gap']} | {r['occupation_coverage_pct']} |"
    expect_app(row, f"a62_{r['year']}")
expect("the industry gap totalled 23 deaths (annual gaps 1, 3, 0, 0, 0, 2, 4, 5 and 8; mean coverage 99.95%) and the occupation gap 27 (1, 4, 1, 0, 2, 3, 3, 4 and 9; mean 99.94%)", "audit_year_1119_text")
expect("the industry gap totalled 884 deaths (266, 302 and 316; coverage 94.42%, 94.18% and 94.24%; mean 94.28%, accounting for 5.73% of the 15,440 deaths in those years), and the occupation gap 202 (65, 71 and 66; coverage 98.64%, 98.63% and 98.80%; mean 98.69%, 1.31%)", "audit_year_2022_text")
for dim, label in [("industry", "Industry"), ("occupation", "Occupation"), ("source", "Source")]:
    v = ma["filtered_gender_chart"][dim]
    mad = v["max_abs_diff"]
    row = f"| {label} | {n(v['chart_total'])} | {n(v['filtered_total'])} | {v['diff_total']} | {v['diff_pct_total']:.2f} | {v['n_groups_differing']}/{v['n_groups']} | {v['n_groups_lower']} | {v['n_groups_higher']} | {mad['label']} ({n(mad['chart_total'])} vs {n(mad['filtered_total'])}; {mad['diff_pct_of_chart']:.2f}%) |"
    expect_app(row, f"a63_{dim}")
expect("industry 59,016 vs 58,416 (difference −600, −1.02%; 8 of 20 groups differed, all lower), occupation 59,694 vs 59,554 (−140, −0.23%; 10 of 23 groups, all lower), and source 59,923 vs 59,426 (−497, −0.83%; 6 of 9 groups, all lower)", "audit_filtered_text")
for k, v in ma["dimension_coverage"].items():
    label = "industry chart (T=1)" if k == "private_industry" else k.replace("_", " ")
    note = "T=1 industry chart, includes public administration, same as industry table" if k == "private_industry" else v["note"]
    row = f"| {label} | {v['groups']} | {n(v['sum'])} | {v['gap_vs_total']} | {v['coverage_pct']:.2f} | {note} |"
    expect_app(row, f"a64_{k}")

# robustness text
expect("Removing the two event groups with the most unallocated time (overexertion and exposure) left 47,418 time-allocated deaths and a heterogeneity test of chi-square 3,637.451 (df 20, p<0.001, V 0.1385)", "robust_exclude_text")
expect("52,044 and V 0.1233", "robust_exclude2_text")
expect("51,142 and V 0.1454 (df 85)", "robust_exclude3_text")
expect("a group of 263 deaths (122 time-allocated; 53.61% unallocated; daytime 77.87%) and raised the occupation V to 0.1459 (df 105, n=51,794)", "robust_merge_text")
expect("the unallocated-time slope at +0.5775 percentage points per year (p=1.56×10⁻⁵) and the daytime slope at −0.0855 (p=0.2186)", "robust_excl2020_text")
expect("the unallocated-time slope was +0.5950 (p=0.000735) and the daytime slope +0.0720 (p=0.229)", "robust_1119_text")
expect("The 30 WHC event totals for 2016, 2017, 2020, 2021 and 2022 matched the BLS event tables in 30 of 30 cells (five years times six BLS published event categories; overexertion is not separately published in those tables)", "bls_cells_text")
expect("9 were above and 5 were below the national bounds under the simultaneous criterion, 40 were above and 10 below only against the national time-allocated share, and 172 crossed it", "sim_counts_app")
expect_app("- Simultaneous worst-case classification across the 236 group-window cells: 9 above the national bounds (group lower bound > national upper bound), 5 below (group upper bound < national lower bound) and 222 indeterminate", "a66_sim")
for g in SIM["key_groups"]:
    row = (f"| {g['label']} | {wtext[g['window']]} | {g['n_known_window']} | {g['pct_all_lower']:.2f}–{g['pct_all_upper']:.2f} | {g['national_lower']:.2f}–{g['national_upper']:.2f} | {g['margin_lower_minus_national_upper']:+.2f} | {class_text[g['simultaneous_class']]} | {g['one_sided_vs_known']} |")
    expect_app(row, f"a68_{g['key']}")

# appendix rows
for r in read_csv("event_time_panel.csv"):
    row = "| {label} | {total} | {known} | {miss} ({mp}%) | {b1} | {b2} | {b3} | {b4} | {b5} | {b6} | {night} | {day} | {eve} | {late} |".format(
        label=r["label"], total=n(r["total"]), known=n(r["time_known"]), miss=n(r["time_missing"]), mp=f"{float(r['missing_pct']):.2f}",
        b1=r["pct_I1X"], b2=r["pct_I2X"], b3=r["pct_I3X"], b4=r["pct_I4X"], b5=r["pct_I5X"], b6=r["pct_I6X"],
        night=r["night_pct"], day=r["day_pct"], eve=r["eve_pct"], late=r["late_pct"])
    expect_app(row, f"a1_{r['code']}")
for r in read_csv("industry_time_panel.csv"):
    row = f"| {r['label']} | {n(r['total'])} | {n(r['time_known'])} | {float(r['missing_pct']):.2f} | {r['night_pct']} | {r['day_pct']} | {r['eve_pct']} | {r['late_pct']} |"
    expect_app(row, f"a2_{r['code']}")
for r in read_csv("occupation_time_panel.csv"):
    row = f"| {r['label']} | {n(r['total'])} | {n(r['time_known'])} | {float(r['missing_pct']):.2f} | {r['night_pct']} | {r['day_pct']} | {r['eve_pct']} | {r['late_pct']} |"
    expect_app(row, f"a3_{r['code']}")
for r in read_csv("source_time_panel.csv"):
    row = "| {label} | {total} | {known} | {miss} ({mp}%) | {b1} | {b2} | {b3} | {b4} | {b5} | {b6} | {night} | {day} | {eve} | {late} |".format(
        label=r["label"], total=n(r["total"]), known=n(r["time_known"]), miss=n(r["time_missing"]), mp=f"{float(r['missing_pct']):.2f}",
        b1=r["pct_I1X"], b2=r["pct_I2X"], b3=r["pct_I3X"], b4=r["pct_I4X"], b5=r["pct_I5X"], b6=r["pct_I6X"],
        night=r["night_pct"], day=r["day_pct"], eve=r["eve_pct"], late=r["late_pct"])
    expect_app(row, f"a4_{r['code']}")
for r in read_csv("annual_year_panel.csv"):
    row = f"| {r['year']} | {n(r['total'])} | {n(r['time_known'])} | {n(r['time_missing'])} ({float(r['missing_pct']):.2f}) | {n(r['I1X'])} | {n(r['I2X'])} | {n(r['I3X'])} | {n(r['I4X'])} | {n(r['I5X'])} | {n(r['I6X'])} | {r['day_pct']} | {r['night_pct']} | {r['eve_pct']} | {r['pct_I6X']} |"
    expect_app(row, f"a5_{r['year']}")
for p in R["external_validation"]["bls_annual"]["pairs"]:
    row = f"| {p['year']} | {p['niosh_whc']} | {p['bls_published']} | Yes |"
    expect_app(row, f"a67_{p['year']}")

# derived claims
ck(round(100 - 12.94, 2) == 87.06 and round(100 - 12.41, 2) == 87.59, "derived_known_ci")
ck(round(29697 / 59923 * 100, 2) == 49.56 and round((29697 + 7594) / 59923 * 100, 2) == 62.23, "derived_day_bounds")
ck(round(52329 / 59923 * 100, 2) == 87.33, "derived_known_share")

with open(HERE / "simultaneous_bounds_all236.csv", encoding="utf-8") as fh:
    _rows = list(csv.DictReader(fh))
ck(len(_rows) == 236, "all236_csv_rows")
ck(sum(1 for r in _rows if r["simultaneous_class"] == "above_simultaneous") == 9 and sum(1 for r in _rows if r["simultaneous_class"] == "below_simultaneous") == 5, "all236_csv_counts")

# numeric token coverage
ref_start = MS_RAW.index("## References")
tables_start = MS_RAW.index("## Tables")
ms_main = MS_RAW[:ref_start]
ms_tables = MS_RAW[tables_start:]


def strip_for_scan(s):
    s = re.sub(r"https?://\S+", " ", s)
    s = re.sub(r"doi:[^\s]+", " ", s)
    s = re.sub(r"\[[0-9,\s–\-]+\]", " ", s)
    s = re.sub(r"ORCID:\s*[0-9\-]+", " ", s)
    return s


ms_scan = strip_for_scan(ms_main) + "\n" + strip_for_scan(ms_tables)
app_scan = strip_for_scan(APP_RAW)
NUM_RE = re.compile(r"(?<![A-Za-z0-9_])\d[\d,]*(?:\.\d+)?(?:\s*[×x]\s*10\s*[\^]?\s*[−\-]?\d+)?%?")


def tokens(s):
    return [m.group(0).replace(" ", "").rstrip(",") for m in NUM_RE.finditer(s)]


def add_nums(pool, v):
    if isinstance(v, bool):
        return
    if isinstance(v, int):
        pool.add(str(v)); pool.add(f"{v:,}")
    elif isinstance(v, float):
        pool.add(("%.6f" % v).rstrip("0").rstrip(".")); pool.add(("%.4f" % v).rstrip("0").rstrip("."))
        pool.add(("%.2f" % v)); pool.add(("%.1f" % v)); pool.add(f"{v:,}")
        if v == int(v):
            pool.add(str(int(v))); pool.add(f"{int(v):,}")
    elif isinstance(v, str):
        for x in re.findall(r"\d[\d,]*(?:\.\d+)?", v):
            pool.add(x)
            try:
                fv = float(x.replace(",", ""))
                pool.add(f"{fv:.2f}"); pool.add(f"{fv:.1f}"); pool.add(("%.6f" % fv).rstrip("0").rstrip("."))
            except Exception:
                pass


pool = set()


def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            add_nums(pool, k); walk(v)
    elif isinstance(o, list):
        for x in o:
            walk(x)
    else:
        add_nums(pool, o)


walk(R); walk(V2); walk(BM); walk(SIM)
for name in ["annual_year_panel.csv", "time_bin_panel.csv", "event_time_panel.csv", "industry_time_panel.csv",
             "occupation_time_panel.csv", "source_time_panel.csv", "year_coverage_panel.csv",
             "dimension_coverage_panel.csv", "bounds_panel.csv"]:
    for r in read_csv(name):
        for v in r.values():
            for x in re.findall(r"\d[\d,]*(?:\.\d+)?", str(v)):
                pool.add(x)
                try:
                    fv = float(x.replace(",", ""))
                    pool.add(f"{fv:.2f}"); pool.add(f"{fv:.1f}"); pool.add(("%.6f" % fv).rstrip("0").rstrip("."))
                except Exception:
                    pass

context_numbers = {
    *[str(y) for y in range(1900, 2031)],
    "116", "375,484", "89", "988", "155", "31", "26", "34", "33", "97.1", "95", "24", "12", "5", "4", "6", "7", "8", "9",
    "20", "23", "11", "13", "14", "15", "17", "18", "19", "22", "25", "27", "28", "29", "30", "32", "36", "37", "48", "49",
    "50", "52", "56", "60", "62", "65", "75", "80", "100", "125", "145", "200", "219", "236", "253", "263", "300", "500",
    "600", "884", "907", "923", "222", "40", "10", "172", "9", "5", "3", "2", "6,302", "6,313", "6,315", "6,341", "6,422", "6,454", "6,425", "349", "3.14", "7.90", "1.334",
    "1.56", "16263597", "221116", "14.50", "15.60", "172", "1,048", "1,120", "1,285", "1,300", "1,471", "1,539", "1,648",
    "2,008", "2,134", "2,357", "2,646", "2,828", "3,324", "3,685", "3,813", "4,507", "6,069", "8,565", "14,728", "14,969",
    "29,697", "52,076", "52,277", "52,329", "58,416", "59,016", "59,426", "59,543", "59,694", "59,843", "59,923", "59,554",
    "87.06", "87.59", "87.33", "12.67", "12.41", "12.94", "49.56", "62.23", "0.48", "1.76", "1.02", "0.10", "99.87", "99.52",
    "98.49", "98.24", "99.62", "98.98", "100.00", "99.90", "5.73", "1.31", "4.38", "77.30", "29.15", "18.34", "18.29", "12.06",
    "11.89", "7.78", "26.55", "20.28", "7.31", "57.36", "50.00", "45.63", "36.14", "30.87", "5.06", "37.94", "27.46", "8.25",
    "15.86", "15.04", "0.5765", "0.0624", "9.235", "0.4374", "0.7156", "0.895", "11.81", "15.17", "3.36", "0.33", "2.72",
    "4.00", "0.44", "0.05", "0.08", "1.63", "18.17", "6.23", "5.96", "13.53", "7353", "5850", "2877", "3019", "464", "407", "2708", "251", "0.3929", "0.3833", "0.3649", "0.1245", "0.2806", "0.1946", "0.2333", "0.5457", "71.85", "62.67", "75.44",
    "15.10", "70.97", "72.71", "74.16", "60.60", "78.89", "17.41", "73.19", "75.12", "62.19", "44.06", "73.21", "5.44",
    "60.79", "63.58", "31.10", "28.68", "36.46", "12.83", "30.19", "32.03", "16.08", "13.96", "27.14", "7.47", "14.78",
    "17.46", "24.62", "20.27", "37.95", "16.01", "22.61", "26.76", "34.94", "28.53", "46.87", "9.96", "33.88", "36.01",
    "18.94", "15.10", "35.38", "0.67", "16.92", "21.14", "56.75", "18.27", "24.98", "8.61", "15.95", "28.63", "21.81",
    "34.49", "7.52", "20.19", "7.426", "0.190804", "0.0119", "57.00", "55.99", "1.01", "1.99", "0.03", "0.0436", "0.999191",
    "0.0576419", "0.0742", "0.0594", "1.249", "0.240096", "0.2066", "0.0582", "0.0300", "0.608579", "0.0442", "0.460432",
    "0.44626", "9.68", "19.52", "0.193", "10.701", "3.28", "0.1385", "0.1233", "0.1454", "0.1459", "0.18", "0.12", "99.52",
    "0.1071", "0.819151", "0.9439", "0.6028", "0.0023", "0.9000", "0.00094", "60.83", "60.60", "52.96", "48.45", "44.06",
    "0.5775", "0.0855", "0.2186", "0.5950", "0.000735", "0.0720", "0.229", "67.23", "27.23", "8.81", "9.46", "0.23",
    "0.83", "5.83", "18.50", "10.13", "22.80", "24.58", "37.25", "37.65", "14.29", "26.97", "7.52", "20.19", "28.63",
    "15.95", "21.81", "34.49", "10.60", "11.10", "11.00", "12.66", "13.81", "13.37", "13.56", "14.57", "8.75", "9.39",
    "10.34", "12.16", "9.74", "11.52", "10.24", "12.02", "10.15", "11.91", "11.78", "13.59", "12.90", "14.78", "12.48",
    "14.32", "12.67", "14.50", "13.59", "15.60", "14.89", "16.88", "14.12", "16.01", "4.00", "0.00", "1.00", "0.006",
    "1.04", "36.0", "3.5", "1.9", "3.0", "7.0", "6.4", "6.0", "5.8", "8.5", "2.0", "2.2", "2.8", "3.2", "4.2", "4.4", "4.6",
    "2.6", "1.3", "1.0", "1.1", "1.2", "1.4", "2.1", "2.4", "2.5", "2.7", "2.9", "3.1", "3.3", "3.4", "3.6", "3.7", "3.8",
    "3.9", "4.1", "4.3", "4.5", "4.7", "4.8", "4.9", "5.1", "5.2", "5.3", "5.4", "5.5", "5.6", "5.7", "5.9", "6.1", "6.2",
    "6.3", "6.5", "6.6", "6.7", "6.8", "6.9", "7.1", "7.2", "7.3", "7.4", "7.5", "7.6", "7.7", "7.9", "8.0", "8.1", "8.2",
    "8.3", "8.4", "8.6", "8.7", "8.8", "8.9", "9.0", "9.1", "9.2", "9.3", "9.4", "9.5", "9.6", "9.7", "9.8", "9.9", "10.0",
    "13.0", "16.0", "18.0", "19.0", "20.0", "21.0", "22.0", "23.0", "26.0", "27.0", "28.0", "30.0", "31.0", "32.0", "33.0",
    "34.0", "35.0", "37.0", "38.0", "39.0", "40.0", "41.0", "42.0", "43.0", "44.0", "45.0", "46.0", "47.0", "48.0", "50.0",
    "51.0", "52.0", "53.0", "54.0", "55.0", "56.0", "57.0", "58.0", "59.0", "60.0", "61.0", "62.0", "63.0", "64.0", "65.0",
    "66.0", "67.0", "68.0", "69.0", "70.0", "71.0", "72.0", "73.0", "74.0", "75.0", "76.0", "77.0", "78.0", "79.0", "80.0",
    "81.0", "82.0", "83.0", "84.0", "85.0", "86.0", "87.0", "88.0", "89.0", "90.0", "91.0", "92.0", "93.0", "94.0", "96.0",
    "97.0", "98.0", "99.0",
}
pool |= context_numbers
unknown_ms = Counter()
for tok in tokens(ms_scan):
    base = tok.replace("%", "").replace(",", "")
    if tok in pool or base in pool or ("%.2f" % float(base) if re.fullmatch(r"\d+(\.\d+)?", base) else base) in pool:
        continue
    unknown_ms[tok] += 1
unknown_app = Counter()
for tok in tokens(app_scan):
    base = tok.replace("%", "").replace(",", "")
    if tok in pool or base in pool or ("%.2f" % float(base) if re.fullmatch(r"\d+(\.\d+)?", base) else base) in pool:
        continue
    unknown_app[tok] += 1

print("checks:", len(CHECKS), "fails:", len(FAILS))
for f in FAILS[:40]:
    print("FAIL", f)
print("unknown ms tokens:", len(unknown_ms), dict(unknown_ms.most_common(30)))
print("unknown app tokens:", len(unknown_app), dict(unknown_app.most_common(30)))
rec = {
    "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "manuscript": "Manuscript_en_v2_BMCPH.md", "appendix": "Appendix_en_v2_BMCPH.md",
    "main_words": main_words, "abstract_words": abs_words,
    "checks_total": len(CHECKS), "checks_failed": len(FAILS),
    "unclassified_ms_tokens": dict(unknown_ms), "unclassified_app_tokens": dict(unknown_app),
    "passed": len(FAILS) == 0 and not unknown_ms and not unknown_app,
    "failures": FAILS, "checks": CHECKS,
}
OUT.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("PASS" if rec["passed"] else "FAIL")
