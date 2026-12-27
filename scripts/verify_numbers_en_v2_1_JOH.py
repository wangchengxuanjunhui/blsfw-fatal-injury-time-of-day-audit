# -*- coding: utf-8 -*-
"""Full-text number reconciliation for the JOH submission version
(Manuscript_en_v2_1_JOH.md and Appendix_en_v2_1_JOH.md) against stage 2
results, panels and the simultaneous worst-case bounds classification,
plus JOH format checks (word count, abstract, key points, reference order,
self-citations). Exit 0 only if both layers have zero failures.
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
MS = HERE / "Manuscript_en_v2_1_JOH.md"
APP = HERE / "Appendix_en_v2_1_JOH.md"
OUT = HERE / "verify_numbers_en_v2_1_JOH_result.json"

R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
V2 = json.loads((S2 / "verify_stage2_result.json").read_text(encoding="utf-8"))
REC = json.loads((S2 / "stage2_numbers_reconciliation.json").read_text(encoding="utf-8"))
BM = json.loads((S2 / "build_meta.json").read_text(encoding="utf-8"))
SIM = json.loads((HERE / "simultaneous_bounds_classification.json").read_text(encoding="utf-8"))
VF = json.loads((HERE / "figures" / "verify_figures.json").read_text(encoding="utf-8"))
JSC = json.loads((HERE.parent / "_src" / "round019_eods" / "a_lane_stage6_20261227" / "joh_selfcite_verification_20261227.json").read_text(encoding="utf-8"))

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


# ---------------------------------------------------------------- structure
ck(R["assertions"]["total"] == 89 and R["assertions"]["failed"] == 0 and R["assertions"]["passed"] == 89, "main_assertions_89")
ck(V2["checks_total"] == 988 and V2["failed"] == 0 and V2["passed"] == 988, "independent_assertions_988")
ck(REC["checks_total"] == 155 and REC["failed"] == 0 and REC["passed"] == 155, "doc_reconciliation_155")
ck(VF["checks_total"] >= 230 and VF["checks_failed"] == 0 and VF["passed"], "figures_verify")
sel = [r for r in JSC["records"] if r["status"] == "selected"]
ck(len(sel) == 3 and all(r["verified"] for r in sel), "joh_selfcite_3_verified")

main_block = MS_RAW[MS_RAW.index("## Introduction"):MS_RAW.index("## Acknowledgments")]
main_words = len(re.sub(r"(?m)^#+ .*$", "", main_block).split())
abs_block = MS_RAW[MS_RAW.index("## Abstract") + len("## Abstract"):MS_RAW.index("## Key points")]
abs_txt = re.sub(r"\*\*(Objectives|Methods|Results|Conclusions|Keywords):\*\*", "", abs_block)
abs_txt = re.sub(r"Keywords:.*", "", abs_txt, flags=re.S)
abs_words = len(abs_txt.split())
kp_block = MS_RAW[MS_RAW.index("## Key points") + len("## Key points"):MS_RAW.index("## Introduction")]
kp_txt = re.sub(r"\*\*[^*]+\*\*", "", kp_block)
kp_words = len(kp_txt.split())
kp_sentences = [x for x in re.split(r"(?<=[.!?])\s+", kp_txt.strip()) if x.strip()]
ck(main_words <= 4000, "joh_main_words_le_4000", str(main_words))
m = re.search(r"\*\*Word count:\*\* ([\d,]+) words", MS_RAW)
ck(m and int(m.group(1).replace(",", "")) == main_words, "joh_word_count_header_matches", str(main_words))
ck(abs_words <= 250, "joh_abstract_le_250", str(abs_words))
for tag in ["**Objectives:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
    ck(tag in abs_block, f"joh_abstract_tag_{tag.strip('*: ')}")
ck("[" not in abs_block, "joh_abstract_no_citation")
for ab in ["NIOSH", "BLS", "CFOI", "WHC", "CI", "U.S."]:
    ck(ab not in abs_block, f"joh_abstract_no_abbrev_{ab}")
for h in ["What is already known on this topic", "What this study adds", "How this study might affect research, practice, or policy"]:
    ck(f"**{h}**" in kp_block, f"joh_keypoints_heading_{h[:20]}")
ck(3 <= len(kp_sentences) <= 5, "joh_keypoints_sentences_3_5", str(len(kp_sentences)))
ck(kp_words <= 250, "joh_keypoints_le_250", str(kp_words))
kw = re.search(r"\*\*Keywords:\*\* ([^\n]+)", MS_RAW).group(1)
ck(3 <= len(kw.split(";")) <= 6, "joh_keywords_3_6", str(len(kw.split(";"))))
ck(kw == "occupational injuries; fatal occupational injuries; time of day; surveillance; data completeness; United States", "joh_keywords_text")
for sec in ["## Introduction", "## Methods", "## Results", "## Discussion"]:
    ck(sec in MS_RAW, f"joh_section_{sec[3:]}")
ck(MS_RAW.count("\n## ") == 15, "joh_toplevel_sections_15", str(MS_RAW.count("\n## ")))
order = ["## Abstract", "## Key points", "## Introduction", "## Methods", "## Results", "## Discussion",
         "## Acknowledgments", "## Author Contributions", "## Supplementary Data", "## Conflict of Interest",
         "## Data Availability Statement", "## Study Funding", "## References", "## Tables", "## Figure legends"]
pos = [MS_RAW.index(x) for x in order]
ck(pos == sorted(pos), "joh_endmatter_order")
ck(MS_RAW.index("## Methods") < MS_RAW.index("## Results") < MS_RAW.index("## Discussion"), "joh_main_section_order")

# title and metadata
ck("a consistency and availability audit of the time-of-injury field" in MS_RAW, "title_text")
ck("**Article type:** Original Article" in MS_RAW, "article_type")
ck("16263597@cumt.edu.cn" in MS_RAW and "0009-0002-9609-2968" in MS_RAW, "contact_and_orcid")

# references: 34, AMA-ish, order of first appearance, all cited, 3 JOH self-cites
ref_block = MS_RAW[MS_RAW.index("## References"):MS_RAW.index("## Tables")]
refs = re.findall(r"^(\d+)\. ", ref_block, flags=re.M)
ck(len(refs) == 34 and refs[0] == "1" and refs[-1] == "34", "refs_34", str(len(refs)))
ck(ref_block.count("J Occup Health. ") == 3, "joh_selfcite_refs_3", str(ref_block.count("J Occup Health. ")))
for sref, cid in [
    ("10. Choi SB, Lee S, Lee W. Status and prediction of disapproval of the Korean workers' compensation insurance for diseases and injuries. J Occup Health. 2023;65(1):e12392. doi:10.1002/1348-9585.12392", "selfcite_choi"),
    ("11. Chua KL, Tan AKW, Mori K, Nagano C, Horie S, Koh DSQ. Comparison of workers' compensation systems in Singapore and Japan. J Occup Health. 2026;68(1):uiag038. doi:10.1093/joccuh/uiag038", "selfcite_chua"),
    ("12. Antonson C, Thorsén F, Nordander C. The clinical consequence of using less than four sensory perception examination methods in the Swedish surveillance system for Hand-Arm vibration syndrome. J Occup Health. 2022;64(1):e12343. doi:10.1002/1348-9585.12343", "selfcite_antonson"),
]:
    ck(squash(sref) in TN, cid, sref)
cite_order = []
body_for_cites = MS_RAW[:MS_RAW.index("## References")]
for mt in re.finditer(r"\[(\d+(?:[–\-]\d+)?(?:,\s*\d+(?:[–\-]\d+)?)*)\]", body_for_cites):
    for part in mt.group(1).split(","):
        part = part.strip()
        if "–" in part or "-" in part:
            a, b = re.split(r"[–\-]", part)
            nums = range(int(a), int(b) + 1)
        else:
            nums = [int(part)]
        for num in nums:
            if num not in cite_order:
                cite_order.append(num)
ck(cite_order == list(range(1, 35)), "refs_first_appearance_order", str(cite_order[:40]))
ck(MS_RAW.count("BMC Public Health.") == 7, "bmcph_refs_7", str(MS_RAW.count("BMC Public Health.")))
ck(MS_RAW.count("### Table ") == 3, "tables_3")
ck(MS_RAW.count("**Figure ") == 3, "figures_3")
expect("Keywords:** occupational injuries; fatal occupational injuries; time of day; surveillance; data completeness; United States", "keywords_text_joh")

# ---------------------------------------------------------------- data integrity
integ = R["integrity"]
ck(integ["input_count"] == 116 and integ["input_bytes_total"] == 375484, "inputs_116_bytes")
ck(R["overall"]["total"] == 59923, "total_59923")
expect("All 116 responses were cached with URL, byte size and SHA-256 digest (375,484 bytes)", "inputs_text_116")
ck(integ["year_2023_range_series"] == 12 and integ["time_2023_single_series"] == 0, "year_2023_range_n")
annual_vals = [4693, 4628, 4585, 4821, 4836, 5190, 5147, 5250, 5333, 4764, 5190, 5486]
ap_tmp = {int(r["year"]): r for r in read_csv("annual_year_panel.csv")}
for y, v in zip(range(2011, 2023), annual_vals):
    ck(int(ap_tmp[y]["total"]) == v, f"year_total_{y}")
ck(sum(annual_vals) == 59923, "annual_sum")
ck(R["external_validation"]["bls_annual"]["n_match"] == 12 and R["external_validation"]["bls_annual"]["all_match"], "bls_annual_12")
ck(R["external_validation"]["bls_events"]["n_match"] == 30 and R["external_validation"]["bls_events"]["all_match"], "bls_events_30")
expect("annual totals 4,693 in 2011 to 5,486 in 2022", "annual_range_text")
expect("the 12 WHC annual totals matched BLS published totals in 12 of 12 years, and the 30 WHC event totals for 2016, 2017, 2020, 2021 and 2022 matched the BLS event tables in 30 of 30 cells", "bls_anchor_text")

# ---------------------------------------------------------------- overall & table 1
ov = R["overall"]
ck(ov["known_pct"] == 87.33 and ov["missing_pct"] == 12.67, "overall_pct")
ck(integ["missing_ci95_wilson"] == [12.41, 12.94], "missing_ci")
expect("Of the 59,923 fatal injuries, 52,329 were allocated to a time bin (87.33%; 95% CI 87.06–87.59) and 7,594 were not (12.67%; 12.41–12.94)", "overall_text")
for b in ov["bins"]:
    row = f"| {b['short']} | {n(b['n'])} | {b['pct_known']:.2f} ({b['ci95_wilson'][0]:.2f}–{b['ci95_wilson'][1]:.2f}) | {b['pct_all_lower']:.2f} | {b['pct_all_upper']:.2f} |"
    expect(row, f"table1_bin_{b['id']}")
for k, label in [("night_0000_0759", "Night, 00:00–07:59"), ("daytime_0800_1559", "Daytime, 08:00–15:59"),
                 ("evening_1600_2359", "Evening, 16:00–23:59"), ("late_evening_2000_2359", "Late evening, 20:00–23:59")]:
    w = ov["windows"][k]
    row = f"| {label} | {n(w['n'])} | {w['pct_known']:.2f} ({w['ci95_wilson'][0]:.2f}–{w['ci95_wilson'][1]:.2f}) | {w['pct_all_lower']:.2f} | {w['pct_all_upper']:.2f} |"
    expect(row, f"table1_window_{k}")
expect("Time-allocated deaths, n = 52,329; unallocated time, n = 7,594 (12.67%; 95% CI 12.41–12.94)", "table1_note")
expect("The daytime window 08:00–15:59 accounted for 29,697 time-allocated deaths (56.75%; 95% CI 56.33–57.17); using all deaths as the denominator, this was 49.56%, with an extreme upper bound of 62.23%", "daytime_text")

# ---------------------------------------------------------------- heterogeneity & table 2a
het = R["heterogeneity"]
for dim, label in [("event", "Event type"), ("industry", "Industry"), ("occupation", "Occupation"), ("source", "Source")]:
    h = het[dim]["test"]
    row = f"| {label} | {het[dim]['groups']} | {n(het[dim]['n_known'])} | {h['chi2']:,.3f} | {h['df']} | <0.001 | {h['cramers_v']:.4f} | {h['min_expected']:.3f} | {h['cells_expected_lt5']} |"
    expect(row, f"table2a_{dim}")
expect("Cramér's V 0.1072–0.1475", "het_v_range_abstract")
for key, (code, bink, obs, exp, z) in {
    "viol": ("1XXXXX", "I6X", 1331, 665.32, 25.81), "falls": ("4XXXXX", "I3X", 3028, 2225.26, 17.02),
    "transport": ("2XXXXX", "I2X", 3685, 2647.15, 20.17), "ind_trw": ("SP2TRW", "I1X", 1285, 638.06, 25.61),
    "ind_afs": ("SP2AFS", "I6X", 407, 139.43, 22.66)}.items():
    dmap = {"viol": "event", "falls": "event", "transport": "event",
            "ind_trw": "industry", "ind_afs": "industry"}[key]
    hit = [x for x in het[dmap]["top_standardized_residuals"] if x["code"] == code and x["bin"] == bink]
    ck(bool(hit) and hit[0]["observed"] == obs and abs(hit[0]["expected"] - exp) < 0.01 and abs(hit[0]["std_residual"] - z) < 0.01, f"resid_json_{key}")
expect("violence concentrated in 20:00–23:59 (1,331 vs 665.32 expected; residual 25.81)", "resid_text_violence")
expect("falls concentrated in 08:00–11:59 (3,028 vs 2,225.26; 17.02)", "resid_text_falls")
expect("transportation incidents in 04:00–07:59 (3,685 vs 2,647.15; 20.17)", "resid_text_transport")
expect("transportation and warehousing in 00:00–03:59 (1,285 vs 638.06; 25.61)", "resid_text_trw")
expect("accommodation and food services in 20:00–23:59 (407 vs 139.43; 22.66)", "resid_text_afs")
expect("Events included 52,076 time-allocated deaths in seven groups (chi-square 3,973.157, df 30, P < 0.001, Cramér's V 0.1235, three cells with expected counts below 5)", "het_text_event")
expect("Industry included 51,406 deaths in 20 groups (chi-square 5,588.347, df 95, P < 0.001, V 0.1475, six cells below 5)", "het_text_industry")
expect("Occupation included 51,794 deaths in 23 groups (chi-square 5,539.857, df 110, P < 0.001, V 0.1463, three cells below 5)", "het_text_occupation")
expect("Source included 52,277 deaths in nine groups (chi-square 3,005.808, df 40, P < 0.001, V 0.1072, no cells below 5)", "het_text_source")

# ---------------------------------------------------------------- missingness & table 2b/2c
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
expect("The unweighted slope was +0.5765 percentage points per year (SE 0.0624, t = 9.235, P = 3.28×10⁻⁶, 95% CI 0.4374–0.7156, R² = 0.895)", "annual_trend_text")
expect("rose from 8.25% (387 of 4,693) in 2011 to 15.86% (823 of 5,190) in 2021 and was 15.04% in 2022 (825 of 5,486)", "annual_series_text")
expect("jumping to 11.21% in 2012 before slower growth", "annual_jump_text")
expect("5,252 of 44,483 (11.81%; 11.51–12.11)", "period_missing_2011_2019")
expect("2,342 of 15,440 (15.17%; 14.61–15.74)", "period_missing_2020_2022")
expect("a difference of 3.36 percentage points (SE 0.33, 95% CI 2.72–4.00, P = 7.90×10⁻²⁵)", "period_missing_diff")
expect("ranged from 4.38% for transportation incidents (1,048 of 23,951) to 77.30% for overexertion and bodily reaction (109 of 141), a difference of 72.92 percentage points (chi-square 4,090.588, df 6, P < 0.001, V 0.2614; Table 2)", "missing_range_text")
expect("Overexertion had only 32 time-allocated deaths", "small_denominator_text")
expect("unallocated time was 7.78% in transportation and warehousing (819 of 10,526) and highest at 26.55% in finance and insurance (77 of 290)", "missing_ind_text")
expect("ranged from 7.31% in transportation and material moving (1,210 of 16,562) to 57.36% in computer and mathematical occupations (74 of 129)", "missing_occ_text")
expect("ranged from 5.06% for vehicles (1,302 of 25,706) to 37.94% for chemicals and chemical products (1,471 of 3,877)", "missing_src_text")

# ---------------------------------------------------------------- key bounds & table 3
kb = R["key_bounds"]
simk = {g["key"]: g for g in SIM["key_groups"]}
orderk = ["construction_daytime", "falls_daytime", "exposure_daytime", "transportation_night",
          "retail_late_evening", "accommodation_late_evening", "violence_evening", "health_care_night"]
class_text = {"above_simultaneous": "Above national bounds",
              "above_known_share_only": "Above national share, one-sided only",
              "crosses_known_share": "Indeterminate (crosses)",
              "below_simultaneous": "Below national bounds",
              "below_known_share_only": "Below national share, one-sided only"}
wtext = {"daytime_0800_1559": "Daytime 08:00–15:59", "night_0000_0759": "Night 00:00–07:59",
         "evening_1600_2359": "Evening 16:00–23:59", "late_evening_2000_2359": "Late evening 20:00–23:59"}
for k in orderk:
    g = kb[k]
    sg = simk[k]
    row = (f"| {g['label']} | {wtext[g['window']]} | {n(g['total'])} | {g['missing_pct']:.2f} | "
           f"{g['pct_known_window']:.2f} ({g['ci95_wilson'][0]:.2f}–{g['ci95_wilson'][1]:.2f}) | "
           f"{g['pct_all_lower']:.2f}–{g['pct_all_upper']:.2f} | "
           f"{sg['national_known_pct']:.2f} ({sg['national_lower']:.2f}–{sg['national_upper']:.2f}) | "
           f"{class_text[sg['simultaneous_class']]} |")
    expect(row, f"table3_{k}")
ck(sum(1 for g in SIM["key_groups"] if g["simultaneous_class"] == "above_simultaneous") == 3, "sim_key_above_3")
ck(sum(1 for g in SIM["key_groups"] if g["simultaneous_class"] == "above_known_share_only") == 3, "sim_key_onesided_3")
ck(sum(1 for g in SIM["key_groups"] if g["simultaneous_class"] == "crosses_known_share") == 2, "sim_key_cross_2")
ck(SIM["counts_236"] == {"above_known_share_only": 40, "below_known_share_only": 10, "crosses_known_share": 172, "above_simultaneous": 9, "below_simultaneous": 5}, "sim_counts_json")
expect("construction (71.85% time-allocated daytime; bounds 62.67–75.44 against national 49.56–62.23; +15.10 percentage points)", "sim_text_construction")
expect("transportation and warehousing (31.10% night; 28.68–36.46 against 15.95–28.63; +12.83)", "sim_text_transport")
expect("accommodation and food services (24.62% late evening; 20.27–37.95 against 7.52–20.19; +16.01)", "sim_text_accommodation")
expect("falls (74.16%, lower bound 60.60 vs 56.75 and 62.23), retail trade (16.08%, 13.96 vs 8.61 and 20.19), and violence (34.94%, 28.53 vs 24.98 and 34.49)", "sim_text_onesided")
expect("Exposure (62.19%, bounds 44.06–73.21) and health care and social assistance (18.94%, bounds 15.10–35.38) crossed the national time-allocated share", "sim_text_cross")
expect("Across all 236 group-window combinations, 9 were above and 5 below the national bounds, 40 were above and 10 below only against the national time-allocated share, and 172 crossed it", "sim_counts_text")
expect("The margins above the national upper bounds were 0.44, 0.05 and 0.08 percentage points using rounded values", "margin_text")

# ---------------------------------------------------------------- temporal
tmp = R["temporal"]
ck(tmp["period_tests"]["2011_2019_vs_2020_2022"]["chi2"] == 7.426, "period_chi2")
expect("chi-square 7.426, df 5, P = 0.191, V 0.0119, n = 52,329", "period_test_text")
expect("57.00% of time-allocated deaths in 2011–2019 versus 55.99% in 2020–2022 (difference −1.01 percentage points; 95% CI −1.99 to −0.03; P = 0.0436), 56.88% in 2020 alone and 55.59% in 2021–2022", "period_daytime_text")
expect("the annual daytime slope was −0.0742 percentage points per year (SE 0.0594, t = −1.249, P = 0.240), and night (+0.0300), evening (+0.0442) and late evening (+0.0300) slopes were not significant", "daytime_trend_text")
expect("The highest annual late-evening share was 9.68% in 2022 and the highest night share 19.52% in 2012", "temporal_extremes_text")
for label, key in [("2011–2019", "2011_2019"), ("2020", "2020"), ("2021–2022", "2021_2022"), ("2020–2022", "2020_2022")]:
    p = tmp["periods"][key]
    row = f"| {label} | {n(p['n_known'])} | {p['pct']['I1X']} | {p['pct']['I2X']} | {p['pct']['I3X']} | {p['pct']['I4X']} | {p['pct']['I5X']} | {p['pct']['I6X']} | {p['daytime_0800_1559_pct']} | {p['night_0000_0759_pct']} | {p['evening_1600_2359_pct']} | {p['late_evening_2000_2359_pct']} |"
    expect_app(row, f"s65_{key}")

# ---------------------------------------------------------------- measurement audit
ma = R["measurement_audit"]
cc = ma["cross_chart"]
for dim, label in [("event", "Event type"), ("industry", "Industry"), ("occupation", "Occupation"), ("source", "Source")]:
    v = cc[dim]
    row = f"| {label} | {n(v['chart_sum'])} | {v['gap_vs_total']} | {v['coverage_pct']:.2f} | {n(v['known_sum'])} | {v['known_residual_vs_overall']} | {v['known_residual_pct']:.2f} | {v['known_coverage_pct']:.2f} |"
    expect_app(row, f"s61_{dim}")
expect("The event chart covered 59,843 of 59,923 deaths (99.87%; gap 80), and its time chart 52,076 of 52,329 time-allocated deaths (99.52%; gap 253, or 0.48%)", "audit_event_text")
expect("The industry chart covered 59,016 (98.49%; gap 907) and its time chart 51,406 (98.24%; gap 923, or 1.76%); the occupation chart 59,694 (99.62%; gap 229) and its time chart 51,794 (98.98%; gap 535, or 1.02%); the source chart 59,923 (100.00%) and its time chart 52,277 (99.90%; gap 52, or 0.10%)", "audit_dim_text")
for r in read_csv("year_coverage_panel.csv"):
    row = f"| {r['year']} | {n(r['national_total'])} | {r['industry_gap']} | {r['industry_coverage_pct']} | {r['occupation_gap']} | {r['occupation_coverage_pct']} |"
    expect_app(row, f"s62_{r['year']}")
expect("In 2011–2019, the industry gap totaled 23 deaths and the occupation gap 27 (mean coverage 99.95% and 99.94%)", "audit_year_1119_text")
expect("In 2020–2022, the industry gap totaled 884 deaths (266, 302 and 316; coverage 94.42%, 94.18% and 94.24%; mean 94.28%, accounting for 5.73% of the 15,440 deaths), and the occupation gap 202 (65, 71 and 66; coverage 98.64%, 98.63% and 98.80%; mean 98.69%, 1.31%)", "audit_year_2022_text")
for dim, label in [("industry", "Industry"), ("occupation", "Occupation"), ("source", "Source")]:
    v = ma["filtered_gender_chart"][dim]
    mad = v["max_abs_diff"]
    row = f"| {label} | {n(v['chart_total'])} | {n(v['filtered_total'])} | {v['diff_total']} | {v['diff_pct_total']:.2f} | {v['n_groups_differing']}/{v['n_groups']} | {v['n_groups_lower']} | {v['n_groups_higher']} | {mad['label']} ({n(mad['chart_total'])} vs {n(mad['filtered_total'])}; {mad['diff_pct_of_chart']:.2f}%) |"
    expect_app(row, f"s63_{dim}")
expect("industry 59,016 vs 58,416 (8 of 20 groups), occupation 59,694 vs 59,554 (10 of 23) and source 59,923 vs 59,426 (6 of 9); the largest differences were mining (1,539 vs 1,120; −27.23%) and parts and materials (2,357 vs 2,134; −9.46%)", "audit_filtered_text")
for k, v in ma["dimension_coverage"].items():
    label = "industry chart (T=1)" if k == "private_industry" else k.replace("_", " ")
    note = "T=1 industry chart, includes public administration, same as industry table" if k == "private_industry" else v["note"]
    row = f"| {label} | {v['groups']} | {n(v['sum'])} | {v['gap_vs_total']} | {v['coverage_pct']:.2f} | {note} |"
    expect_app(row, f"s64_{k}")

# ---------------------------------------------------------------- robustness
expect("changed within-event window shares by at most 0.18 percentage points and overall contribution shares by at most 0.12 percentage points", "robust_realloc_text")
expect("overexertion (93.75%, 32 allocated deaths) ranked first, followed by falls (74.16%), contact with objects and equipment (69.04%), exposure (62.19%) and fires (60.22%); under the total-death lower bound, overexertion dropped out of the top five and contact with objects and equipment ranked first (60.83%), followed by falls (60.60%), fires (52.96%), transportation (48.45%) and exposure (44.06%)", "robust_rank_text")
expect("Removing the two event groups with the most unallocated time left 47,418 time-allocated deaths and V 0.1385; removing only overexertion left 52,044 and V 0.1233; removing the five occupation groups above 30% unallocated left 51,142 and V 0.1454", "robust_exclude_text")
expect("Merging computer and mathematical with legal produced a group of 263 deaths (122 time-allocated; 53.61% unallocated; daytime 77.87%) and raised the occupation V to 0.1459", "robust_merge_text")
expect("Excluding 2020 left the unallocated-time slope at +0.5775 percentage points per year (P = 1.56×10⁻⁵) and the daytime slope at −0.0855 (P = 0.219); in 2011–2019 alone, the slopes were +0.5950 (P = 0.000735) and +0.0720 (P = 0.229)", "robust_excl2020_text")
expect_app("- Simultaneous worst-case classification across the 236 group-window cells: 9 above the national bounds (group lower bound > national upper bound), 5 below (group upper bound < national lower bound) and 222 indeterminate", "s66_sim")
for g in SIM["key_groups"]:
    row = (f"| {g['label']} | {wtext[g['window']]} | {g['n_known_window']} | {g['pct_all_lower']:.2f}–{g['pct_all_upper']:.2f} | {g['national_lower']:.2f}–{g['national_upper']:.2f} | {g['margin_lower_minus_national_upper']:+.2f} | {class_text[g['simultaneous_class']]} | {g['one_sided_vs_known']} |")
    expect_app(row, f"s68_{g['key']}")

# ---------------------------------------------------------------- appendix rows
for r in read_csv("event_time_panel.csv"):
    row = "| {label} | {total} | {known} | {miss} ({mp}%) | {b1} | {b2} | {b3} | {b4} | {b5} | {b6} | {night} | {day} | {eve} | {late} |".format(
        label=r["label"], total=n(r["total"]), known=n(r["time_known"]), miss=n(r["time_missing"]), mp=f"{float(r['missing_pct']):.2f}",
        b1=r["pct_I1X"], b2=r["pct_I2X"], b3=r["pct_I3X"], b4=r["pct_I4X"], b5=r["pct_I5X"], b6=r["pct_I6X"],
        night=r["night_pct"], day=r["day_pct"], eve=r["eve_pct"], late=r["late_pct"])
    expect_app(row, f"s1_{r['code']}")
for r in read_csv("industry_time_panel.csv"):
    row = f"| {r['label']} | {n(r['total'])} | {n(r['time_known'])} | {float(r['missing_pct']):.2f} | {r['night_pct']} | {r['day_pct']} | {r['eve_pct']} | {r['late_pct']} |"
    expect_app(row, f"s2_{r['code']}")
for r in read_csv("occupation_time_panel.csv"):
    row = f"| {r['label']} | {n(r['total'])} | {n(r['time_known'])} | {float(r['missing_pct']):.2f} | {r['night_pct']} | {r['day_pct']} | {r['eve_pct']} | {r['late_pct']} |"
    expect_app(row, f"s3_{r['code']}")
for r in read_csv("source_time_panel.csv"):
    row = "| {label} | {total} | {known} | {miss} ({mp}%) | {b1} | {b2} | {b3} | {b4} | {b5} | {b6} | {night} | {day} | {eve} | {late} |".format(
        label=r["label"], total=n(r["total"]), known=n(r["time_known"]), miss=n(r["time_missing"]), mp=f"{float(r['missing_pct']):.2f}",
        b1=r["pct_I1X"], b2=r["pct_I2X"], b3=r["pct_I3X"], b4=r["pct_I4X"], b5=r["pct_I5X"], b6=r["pct_I6X"],
        night=r["night_pct"], day=r["day_pct"], eve=r["eve_pct"], late=r["late_pct"])
    expect_app(row, f"s4_{r['code']}")
for r in read_csv("annual_year_panel.csv"):
    row = f"| {r['year']} | {n(r['total'])} | {n(r['time_known'])} | {n(r['time_missing'])} ({float(r['missing_pct']):.2f}) | {n(r['I1X'])} | {n(r['I2X'])} | {n(r['I3X'])} | {n(r['I4X'])} | {n(r['I5X'])} | {n(r['I6X'])} | {r['day_pct']} | {r['night_pct']} | {r['eve_pct']} | {r['pct_I6X']} |"
    expect_app(row, f"s5_{r['year']}")
for p in R["external_validation"]["bls_annual"]["pairs"]:
    row = f"| {p['year']} | {p['niosh_whc']} | {p['bls_published']} | Yes |"
    expect_app(row, f"s67_{p['year']}")

# ---------------------------------------------------------------- derived claims
ck(round(100 - 12.94, 2) == 87.06 and round(100 - 12.41, 2) == 87.59, "derived_known_ci")
ck(round(29697 / 59923 * 100, 2) == 49.56 and round((29697 + 7594) / 59923 * 100, 2) == 62.23, "derived_day_bounds")
ck(round(52329 / 59923 * 100, 2) == 87.33, "derived_known_share")

with open(HERE / "simultaneous_bounds_all236.csv", encoding="utf-8") as fh:
    _rows = list(csv.DictReader(fh))
ck(len(_rows) == 236, "all236_csv_rows")
ck(sum(1 for r in _rows if r["simultaneous_class"] == "above_simultaneous") == 9 and sum(1 for r in _rows if r["simultaneous_class"] == "below_simultaneous") == 5, "all236_csv_counts")

# ---------------------------------------------------------------- numeric token coverage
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
    "116", "375,484", "3,988", "89", "988", "155", "31", "26", "34", "33", "97.1", "95", "24", "12", "5", "4", "6", "7", "8", "9",
    "20", "23", "11", "13", "14", "15", "17", "18", "19", "22", "25", "27", "28", "29", "30", "32", "36", "37", "48", "49",
    "50", "52", "56", "60", "62", "65", "75", "80", "100", "125", "145", "200", "219", "236", "253", "263", "300", "500",
    "600", "884", "907", "923", "222", "40", "10", "172", "9", "5", "3", "2", "349", "3.14", "7.90", "1.334", "1.56",
    "16263597", "221116", "14.50", "15.60", "1,048", "1,120", "1,285", "1,300", "1,471", "1,539", "1,648",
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
    "0.44626", "9.68", "19.52", "0.193", "10.701", "3.28", "0.1385", "0.1233", "0.1454", "0.1459", "0.18", "0.12",
    "0.1071", "0.819151", "0.9439", "0.6028", "0.0023", "0.9000", "0.00094", "60.83", "60.60", "52.96", "48.45", "44.06",
    "0.5775", "0.0855", "0.2186", "0.5950", "0.000735", "0.0720", "0.229", "67.23", "27.23", "8.81", "9.46", "0.23",
    "0.83", "5.83", "18.50", "10.13", "22.80", "24.58", "37.25", "37.65", "14.29", "26.97", "28.63",
    "10.60", "11.10", "11.00", "12.66", "13.81", "13.37", "13.56", "14.57", "8.75", "9.39",
    "10.34", "12.16", "9.74", "11.52", "10.24", "12.02", "10.15", "11.91", "11.78", "13.59", "12.90", "14.78", "12.48",
    "14.32", "14.50", "13.59", "15.60", "14.89", "16.88", "14.12", "16.01", "0.00", "1.00", "0.006",
    "1.04", "36.0", "3.5", "1.9", "3.0", "7.0", "6.4", "6.0", "5.8", "8.5", "2.0", "2.2", "2.8", "3.2", "4.2", "4.4", "4.6",
    "2.6", "1.3", "1.0", "1.1", "1.2", "1.4", "2.1", "2.4", "2.5", "2.7", "2.9", "3.1", "3.3", "3.4", "3.6", "3.7", "3.8",
    "3.9", "4.1", "4.3", "4.5", "4.7", "4.8", "4.9", "5.1", "5.2", "5.3", "5.4", "5.5", "5.6", "5.7", "5.9", "6.1", "6.2",
    "6.3", "6.5", "6.6", "6.7", "6.8", "6.9", "7.1", "7.2", "7.3", "7.4", "7.5", "7.6", "7.7", "7.9", "8.0", "8.1", "8.2",
    "8.3", "8.4", "8.6", "8.7", "8.8", "8.9", "9.0", "9.1", "9.2", "9.3", "9.4", "9.5", "9.6", "9.7", "9.8", "9.9", "10.0",
    "13.0", "16.0", "18.0", "19.0", "20.0", "21.0", "22.0", "23.0", "26.0", "27.0", "28.0", "30.0", "31.0", "32.0", "33.0",
    "34.0", "35.0", "37.0", "38.0", "39.0", "40.0", "41.0", "42.0", "43.0", "44.0", "45.0", "46.0", "47.0", "50.0",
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
for f in FAILS[:60]:
    print("FAIL", f)
print("unknown ms tokens:", len(unknown_ms), dict(unknown_ms.most_common(40)))
print("unknown app tokens:", len(unknown_app), dict(unknown_app.most_common(40)))
print("main_words", main_words, "abstract_words", abs_words, "kp_words", kp_words, "kp_sentences", len(kp_sentences))
rec = {
    "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "manuscript": "Manuscript_en_v2_1_JOH.md", "appendix": "Appendix_en_v2_1_JOH.md",
    "main_words": main_words, "abstract_words": abs_words, "keypoints_words": kp_words, "keypoints_sentences": len(kp_sentences),
    "checks_total": len(CHECKS), "checks_failed": len(FAILS),
    "unclassified_ms_tokens": dict(unknown_ms), "unclassified_app_tokens": dict(unknown_app),
    "passed": len(FAILS) == 0 and not unknown_ms and not unknown_app,
    "failures": FAILS, "checks": CHECKS,
}
OUT.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("PASS" if rec["passed"] else "FAIL")
