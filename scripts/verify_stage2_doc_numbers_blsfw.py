# -*- coding: utf-8 -*-
"""Stage 2 document number reconciliation for B-17."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
STAGE2 = os.path.join(ROOT, "论文流水线", "阶段2-B-职业伤害时点")
R = json.load(open(os.path.join(STAGE2, "results_stage2.json"), encoding="utf-8"))
V = json.load(open(os.path.join(STAGE2, "verify_stage2_result.json"), encoding="utf-8"))
DOC = open(os.path.join(STAGE2, "结果.md"), encoding="utf-8").read()
CHECKS = []


def c(name, token, cond=True):
    present = token in DOC
    CHECKS.append({"name": name, "token": token, "present_in_doc": present, "pass": bool(present and cond)})


ov = R["overall"]
c("total", "59,923", ov["total"] == 59923)
c("known", "52,329", ov["time_known"] == 52329)
c("missing", "7,594", ov["time_missing"] == 7594)
c("known_pct", "87.33%", ov["known_pct"] == 87.33)
c("missing_pct", "12.67%", ov["missing_pct"] == 12.67)
c("missing_ci", "12.41–12.94", ov["missing_pct"] == 12.67 and R["integrity"]["missing_ci95_wilson"] == [12.41, 12.94])
c("day_n", "29,697", ov["windows"]["daytime_0800_1559"]["n"] == 29697)
c("day_pct", "56.75%", ov["windows"]["daytime_0800_1559"]["pct_known"] == 56.75)
c("day_ci", "56.33–57.17", ov["windows"]["daytime_0800_1559"]["ci95_wilson"] == [56.33, 57.17])
c("day_lower", "49.56%", ov["windows"]["daytime_0800_1559"]["pct_all_lower"] == 49.56)
c("day_upper", "62.23%", ov["windows"]["daytime_0800_1559"]["pct_all_upper"] == 62.23)

for b in ov["bins"]:
    tok_n = f"{b['n']:,}"
    tok_p = f"{b['pct_known']:.2f}%"
    c("bin_n_" + b["id"], tok_n, True)
    c("bin_p_" + b["id"], tok_p, True)

h = R["heterogeneity"]
for dim in ["event", "industry", "occupation", "source"]:
    v = h[dim]["test"]["cramers_v"]
    c("hetero_v_" + dim, f"{v:.4f}", True)
c("hetero_event_chi2", "3,973.157", h["event"]["test"]["chi2"] == 3973.157)
c("hetero_industry_chi2", "5,588.347", h["industry"]["test"]["chi2"] == 5588.347)
c("hetero_occ_chi2", "5,539.857", h["occupation"]["test"]["chi2"] == 5539.857)
c("hetero_src_chi2", "3,005.808", h["source"]["test"]["chi2"] == 3005.808)
c("hetero_event_v", "0.1235", h["event"]["test"]["cramers_v"] == 0.1235)
c("hetero_industry_v", "0.1475", h["industry"]["test"]["cramers_v"] == 0.1475)
c("hetero_occ_v", "0.1463", h["occupation"]["test"]["cramers_v"] == 0.1463)
c("hetero_src_v", "0.1072", h["source"]["test"]["cramers_v"] == 0.1072)
c("resid_violence_late", "1,331", h["event"]["top_standardized_residuals"][0]["observed"] == 1331)
c("resid_transport_early", "1,285", h["industry"]["top_standardized_residuals"][0]["observed"] == 1285)
c("resid_protective", "487", h["occupation"]["top_standardized_residuals"][0]["observed"] == 487)
c("resid_source", "1,411", h["source"]["top_standardized_residuals"][0]["observed"] == 1411)

m = R["missingness"]
c("missing_slope", "+0.577", abs(m["annual_trend"]["slope"] - 0.5765) < 0.0002)
c("missing_slope_p", "3.28116×10⁻⁶", abs(m["annual_trend"]["p"] - 3.28116e-06) < 1e-10)
c("missing_pre", "5,252", m["period_2011_2019"]["time_missing"] == 5252)
c("missing_pre_pct", "11.81%", m["period_2011_2019"]["missing_pct"] == 11.81)
c("missing_post", "2,342", m["period_2020_2022"]["time_missing"] == 2342)
c("missing_post_pct", "15.17%", m["period_2020_2022"]["missing_pct"] == 15.17)
c("missing_diff", "3.36", m["period_diff_2020_2022_minus_2011_2019"]["diff_pp"] == 3.36)
c("missing_diff_ci", "2.72–4.00", m["period_diff_2020_2022_minus_2011_2019"]["ci95"] == [2.72, 4.0])
c("missing_event_min", "4.38%", m["by_dimension"]["event"]["min_missing_total100"]["missing_pct"] == 4.38)
c("missing_event_max", "77.30%", m["by_dimension"]["event"]["max_missing_total100"]["missing_pct"] == 77.3)
c("missing_src_max", "37.94%", m["by_dimension"]["source"]["max_missing_total100"]["missing_pct"] == 37.94)
c("missing_occ_max", "57.36%", m["by_dimension"]["occupation"]["max_missing_total100"]["missing_pct"] == 57.36)
c("stage1_corr_5052", "5,052", R["stage1_corrigenda"][0]["stage1_value"].startswith("5,052"))
c("stage1_corr_43485", "43,485", "43,485" in R["stage1_corrigenda"][0]["stage1_value"])
c("stage1_corr_5252", "5,252", "5,252" in R["stage1_corrigenda"][0]["recomputed_value"])
c("stage1_corr_44483", "44,483", "44,483" in R["stage1_corrigenda"][0]["recomputed_value"])

kb = R["key_bounds"]
for key, token_pct, token_lower, token_upper in [
    ("construction_daytime", "71.85", "62.67", "75.44"),
    ("falls_daytime", "74.16", "60.60", "78.89"),
    ("exposure_daytime", "62.19", "44.06", "73.21"),
    ("transportation_night", "31.10", "28.68", "36.46"),
    ("retail_late_evening", "16.08", "13.96", "27.14"),
    ("accommodation_late_evening", "24.62", "20.27", "37.95"),
    ("violence_evening", "34.94", "28.53", "46.87"),
    ("health_care_night", "18.94", "15.10", "35.38"),
]:
    c("key_pct_" + key, token_pct,
      f"{kb[key]['pct_known_window']:.2f}" == token_pct)
    c("key_lower_" + key, token_lower,
      f"{kb[key]['pct_all_lower']:.2f}" == token_lower)
    c("key_upper_" + key, token_upper,
      f"{kb[key]['pct_all_upper']:.2f}" == token_upper)

t = R["temporal"]
c("period_chi2", "7.426", t["period_tests"]["2011_2019_vs_2020_2022"]["chi2"] == 7.426)
c("period_p", "0.190804", abs(t["period_tests"]["2011_2019_vs_2020_2022"]["p"] - 0.190804) < 1e-6)
c("period_v", "0.0119", t["period_tests"]["2011_2019_vs_2020_2022"]["cramers_v"] == 0.0119)
c("day_trend_slope", "−0.074", abs(t["annual_trends"]["daytime_share"]["slope"] + 0.0742) < 0.0002)
c("day_trend_p", "0.240096", abs(t["annual_trends"]["daytime_share"]["p"] - 0.240096) < 1e-6)
c("day_trend_slope_4", "−0.0742", t["annual_trends"]["daytime_share"]["slope"] == -0.0742)
c("period_day_diff", "1.01", abs(t["period_daytime_diff_2020_2022_minus_2011_2019"]["diff_pp"]) == 1.01)
c("period_day_diff_ci", "−1.99 至 −0.03", t["period_daytime_diff_2020_2022_minus_2011_2019"]["ci95"] == [-1.99, -0.03])
c("late_2022", "9.68%", t["max_late_evening_year"] == {"year": 2022, "pct": 9.68})
c("night_2012", "19.52%", t["max_night_year"] == {"year": 2012, "pct": 19.52})

ma = R["measurement_audit"]
cc = ma["cross_chart"]
c("event_gap2", "−80", cc["event"]["gap_vs_total"] == 80)
c("event_known_resid", "−253", cc["event"]["known_residual_vs_overall"] == 253)
c("industry_gap", "−907", cc["industry"]["gap_vs_total"] == 907)
c("industry_known_resid", "−923", cc["industry"]["known_residual_vs_overall"] == 923)
c("occupation_gap", "−229", cc["occupation"]["gap_vs_total"] == 229)
c("occupation_known_resid", "−535", cc["occupation"]["known_residual_vs_overall"] == 535)
c("source_known_resid", "−52", cc["source"]["known_residual_vs_overall"] == 52)
c("event_chart_sum", "59,843", cc["event"]["chart_sum"] == 59843)
c("industry_chart_sum", "59,016", cc["industry"]["chart_sum"] == 59016)
c("occupation_chart_sum", "59,694", cc["occupation"]["chart_sum"] == 59694)
c("event_known_sum", "52,076", cc["event"]["known_sum"] == 52076)
c("industry_known_sum", "51,406", cc["industry"]["known_sum"] == 51406)
c("occupation_known_sum", "51,794", cc["occupation"]["known_sum"] == 51794)
c("source_known_sum", "52,277", cc["source"]["known_sum"] == 52277)

yc = ma["year_coverage"]
c("post_ind_gap_266", "266", yc["2020_2022"]["industry"]["gap_by_year"]["2020"] == 266)
c("post_ind_gap_302", "302", yc["2020_2022"]["industry"]["gap_by_year"]["2021"] == 302)
c("post_ind_gap_316", "316", yc["2020_2022"]["industry"]["gap_by_year"]["2022"] == 316)
c("post_ind_gap_total", "884", yc["2020_2022"]["industry"]["gap_total"] == 884)
c("post_ind_share", "5.73%", yc["2020_2022"]["industry"]["gap_share_of_deaths_pct"] == 5.73)
c("post_occ_gap_65", "65", yc["2020_2022"]["occupation"]["gap_by_year"]["2020"] == 65)
c("post_occ_gap_71", "71", yc["2020_2022"]["occupation"]["gap_by_year"]["2021"] == 71)
c("post_occ_gap_66", "66", yc["2020_2022"]["occupation"]["gap_by_year"]["2022"] == 66)
c("post_occ_gap_total", "202", yc["2020_2022"]["occupation"]["gap_total"] == 202)
c("post_occ_share", "1.31%", yc["2020_2022"]["occupation"]["gap_share_of_deaths_pct"] == 1.31)
c("pre_ind_gap", "23", yc["2011_2019"]["industry"]["gap_total"] == 23)
c("pre_occ_gap", "27", yc["2011_2019"]["occupation"]["gap_total"] == 27)
c("jump_ind", "2019 至 2020 年行业缺口由 8 跳至 266", yc["jump_2019_to_2020"]["industry"] == {"2019": 8, "2020": 266})
c("jump_occ", "职业由 9 跳至 65", yc["jump_2019_to_2020"]["occupation"] == {"2019": 9, "2020": 65})

fg = ma["filtered_gender_chart"]
c("filtered_ind_diff", "−600", fg["industry"]["diff_total"] == -600)
c("filtered_occ_diff", "−140", fg["occupation"]["diff_total"] == -140)
c("filtered_src_diff", "−497", fg["source"]["diff_total"] == -497)
c("filtered_mining_1120", "1,120", fg["mining_special"]["TGE_mining_total"] == 1120)
c("filtered_mining_1539", "1,539", fg["mining_special"]["T1_mining"] == 1539)

dc = ma["dimension_coverage"]
c("dim_activity_sum", "54,358", dc["worker_activity"]["sum"] == 54358)
c("dim_activity_gap", "5,565", dc["worker_activity"]["gap_vs_total"] == 5565)
c("dim_location_sum", "52,134", dc["worker_location"]["sum"] == 52134)
c("dim_location_gap", "7,789", dc["worker_location"]["gap_vs_total"] == 7789)
c("dim_nature_sum", "43,004", dc["nature"]["sum"] == 43004)
c("dim_nature_gap", "16,919", dc["nature"]["gap_vs_total"] == 16919)
c("dim_nature_pct", "71.77", dc["nature"]["coverage_pct"] == 71.77)
c("dim_government_sum", "4,460", dc["government_industry"]["sum"] == 4460)
c("dim_government_pct", "7.44", dc["government_industry"]["coverage_pct"] == 7.44)

rob = R["robustness"]
c("robust_event_shift", "0.18", rob["event_denominators"]["max_abs_diff_within_event_vs_reallocated_pp"] == 0.18)
c("robust_contrib_shift", "0.12", rob["event_denominators"]["max_abs_diff_contribution_pre_vs_post_reallocation_pp"] == 0.12)
c("robust_contrib_pre", "99.52%", rob["event_denominators"]["contribution_sum_pre_reallocation_pct"] == 99.52)
c("robust_chart_event_rho", "0.1071", rob["chart_total_denominator_ranking"]["event"]["spearman_known_vs_chart_total"]["rho"] == 0.1071)
c("robust_chart_industry_rho", "0.9439", rob["chart_total_denominator_ranking"]["industry"]["spearman_known_vs_chart_total"]["rho"] == 0.9439)
c("robust_chart_occ_rho", "0.6028", rob["chart_total_denominator_ranking"]["occupation"]["spearman_known_vs_chart_total"]["rho"] == 0.6028)
c("robust_chart_src_rho", "0.9000", rob["chart_total_denominator_ranking"]["source"]["spearman_known_vs_chart_total"]["rho"] == 0.9)
c("robust_event_excl_chi2", "3,637.451", rob["exclude_high_missing"]["event_remove_overexertion_and_exposure"]["test"]["chi2"] == 3637.451)
c("robust_event_excl_v", "0.1385", rob["exclude_high_missing"]["event_remove_overexertion_and_exposure"]["test"]["cramers_v"] == 0.1385)
c("robust_occ_excl_v", "0.1454", rob["exclude_high_missing"]["occupation_remove_missing_gt30"]["test"]["cramers_v"] == 0.1454)
c("robust_merge_total", "263", rob["merge_small_occupations"]["merged_group"]["total"] == 263)
c("robust_merge_known", "122", rob["merge_small_occupations"]["merged_group"]["time_known"] == 122)
c("robust_merge_missing", "141", rob["merge_small_occupations"]["merged_group"]["time_missing"] == 141)
c("robust_merge_pct", "53.61%", rob["merge_small_occupations"]["merged_group"]["missing_pct"] == 53.61)
c("robust_merge_day", "77.87%", rob["merge_small_occupations"]["merged_group"]["day_pct"] == 77.87)
c("robust_merge_v", "0.1459", rob["merge_small_occupations"]["test"]["cramers_v"] == 0.1459)
c("robust_trend_excl", "−0.0855", rob["trend_excluding_2020"]["2011_2022_exclude_2020"]["daytime_share"]["slope"] == -0.0855)
c("robust_missing_excl", "0.5775", rob["trend_excluding_2020"]["2011_2022_exclude_2020"]["missing_share"]["slope"] == 0.5775)

ext = R["external_validation"]
c("bls_annual_12", "12/12", ext["bls_annual"]["n_match"] == 12)
c("bls_events_30", "30/30", ext["bls_events"]["n_match"] == 30)
c("cpwr_38_3", "38.3", "38.3" in ext["cpwr"]["quote_page4"])
c("refetch_200", "HTTP 200", all(x.get("http_status") == 200 for x in ext["refetch_spotcheck"]["checks"]))
c("main_assert_89", "89 项断言", R["assertions"]["total"] == 89 and R["assertions"]["failed"] == 0)
c("verify_988", "988 项断言", V["checks_total"] == 988 and V["failed"] == 0)

passed = sum(1 for x in CHECKS if x["pass"])
failed = sum(1 for x in CHECKS if not x["pass"])
print("doc reconciliation:", passed, "passed,", failed, "failed,", len(CHECKS), "total")
if failed:
    for x in CHECKS:
        if not x["pass"]:
            print("FAILED", x)
out = {
    "generated": "2026-12-27",
    "task": "B-17 / round-019 候选 2 阶段 2 文档数字对账",
    "doc": "结果.md",
    "checks_total": len(CHECKS), "passed": passed, "failed": failed,
    "checks": CHECKS,
}
path = os.path.join(STAGE2, "stage2_numbers_reconciliation.json")
with open(path, "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print("wrote", path, os.path.getsize(path), "bytes")
if failed:
    raise SystemExit(1)
