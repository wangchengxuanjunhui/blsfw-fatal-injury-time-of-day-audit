# -*- coding: utf-8 -*-
"""Build Manuscript_en_v2_JOH.md and Appendix_en_v2_JOH.md from v1, addressing
Gate B v1 major points (narrow simultaneous-bound margins, chart-conditional
group shares, descriptive OLS caveat, period-comparison selection, JOH
transferability) plus US spelling and internal-process residue. v1 is frozen."""
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业伤害时点")
MS_V1 = STAGE3 / "Manuscript_en_v1_JOH.md"
APP_V1 = STAGE3 / "Appendix_en_v1_JOH.md"
MS_V2 = STAGE3 / "Manuscript_en_v2_JOH.md"
APP_V2 = STAGE3 / "Appendix_en_v2_JOH.md"

ms = MS_V1.read_text(encoding="utf-8")
app = APP_V1.read_text(encoding="utf-8")

REPLACEMENTS = [
    # US spelling throughout
    ("**Methods:** We analysed 116 cached chart responses", "**Methods:** We analyzed 116 cached chart responses"),
    ("measurement behaviour of the public time-of-injury field", "measurement behavior of the public time-of-injury field"),
    ("CFOI modernised its disclosure methodology", "CFOI modernized its disclosure methodology"),
    ("the largest standardised residuals identify departing group-window cells", "the largest standardized residuals identify departing group-window cells"),
    ("We summarised the annual unallocated share", "We summarized the annual unallocated share"),
    ("The largest standardised residuals showed", "The largest standardized residuals showed"),
    ("disclosure methodology was modernised from the 2019 reference year", "disclosure methodology was modernized from the 2019 reference year"),
    ("totalled 23 deaths", "totaled 23 deaths"),
    ("totalled 884 deaths", "totaled 884 deaths"),
    ("coloured horizontal bars", "colored horizontal bars"),
    ("Small grey brackets", "Small gray brackets"),
    # Abstract qualifications
    ("Unallocated time ranged from 4.38% to 77.30% across event types and rose from 8.25% in 2011 to 15.86% in 2021.",
     "Unallocated time ranged from 4.38% to 77.30% across event types and showed a descriptive rise from 8.25% in 2011 to 15.86% in 2021."),
    ("Under simultaneous bounds, three of eight illustrative groups exceeded the national upper bound, three only under a one-sided comparison and two crossed it.",
     "Under unadjusted simultaneous bounds, three of eight illustrative groups had lower bounds only marginally above the national upper bound, three only under a one-sided comparison and two crossed it."),
    # Key points qualifications
    ("the unallocated share rose from 8.25% in 2011 to 15.86% in 2021", "the descriptive unweighted unallocated share rose from 8.25% in 2011 to 15.86% in 2021"),
    ("Only three of eight illustrative subgroup patterns stayed above the national bounds when unallocated time was placed at its worst, and the event-filter time chart missed 253 time-allocated deaths.",
     "Only three of eight illustrative subgroup patterns had lower bounds only marginally above the national worst-case bounds, and the event-filter time chart missed 253 time-allocated deaths."),
    # Methods: chart-conditional group shares
    ("Events form seven categories, industries 20, occupations 23 and sources nine; other chart dimensions were examined for coverage only.",
     "Events form seven categories, industries 20, occupations 23 and sources nine; other chart dimensions were examined for coverage only. Group-level percentages are conditional on chart totals; omitted deaths are not located by group, so these shares are not national missingness estimates."),
    # Methods: remove unverifiable prespecified and internal process residue
    ("Five prespecified robustness analyses were performed:", "Five robustness analyses were performed:"),
    ("The analysis used Python 3.14 with NumPy and SciPy; stage 2 analysis (89 assertions), an independent verification script (988 assertions), documentation reconciliation (155 checks) and stage 3 number verification all passed.",
     "The analysis used Python 3.14 with NumPy and SciPy."),
    # Results: OLS caveat
    ("95% CI 0.4374–0.7156, R² = 0.895). Pooled unallocated time was",
     "95% CI 0.4374–0.7156, R² = 0.895). This unweighted regression is a descriptive summary; it assumes independent annual observations, ignores heteroskedasticity and autocorrelation, and reflects the 2011–2012 level shift. Pooled unallocated time was"),
    # Results: narrow-margin caveat
    ("Under simultaneous worst-case bounds, three groups remained above the national share: construction",
     "Under simultaneous worst-case bounds, three groups had lower bounds above the national upper bound, although narrowly: construction"),
    ("The margins above the national upper bounds were 0.44, 0.05 and 0.08 percentage points using rounded values.",
     "Those three positive values are differences from the national time-allocated share, not margins above the national upper bound. The margins above the national upper bounds were 0.44, 0.05 and 0.08 percentage points using rounded values. These narrow margins are sensitive to small perturbations, so the three classifications are directional."),
    # Results: period-comparison selection caveat
    ("The six-bin composition was similar in 2011–2019 and 2020–2022 (chi-square 7.426, df 5, P = 0.191, V 0.0119, n = 52,329).",
     "The six-bin composition was similar in 2011–2019 and 2020–2022 (chi-square 7.426, df 5, P = 0.191, V 0.0119, n = 52,329). This comparison describes chart-represented deaths only; selective omission of time-allocated deaths cannot be excluded from the public aggregates."),
    # Results: trim other-dimension coverage detail
    ("Coverage was complete or nearly complete for sex, age, worker status, race, ownership and part of body, while worker activity, worker location, nature of injury and government industry were incomplete.",
     "Coverage of other dimensions varied from complete to incomplete."),
    # Results: CPWR clause
    ("although CPWR used restricted-use data and construction falls.", "although CPWR used restricted-use construction-fall data."),
    ("External comparisons matched: the 12 WHC annual totals matched",
     "External aggregate totals matched, although no independent source validated time allocation or missingness: the 12 WHC annual totals matched"),
    ("The CPWR bulletin reported that most fatal falls occurred from 10:00 to 12:59 and averaged 38.3 fatal falls per hour in that window in 2022 [26]",
     "The CPWR bulletin reported most fatal falls at 10:00–12:59, averaging 38.3 per hour in 2022 [26]"),
    # Discussion: narrow-margin wording
    ("three of eight illustrative groups remained above the national bounds",
     "three of eight illustrative groups had lower bounds only marginally above the national upper bounds"),
    # Discussion: shorten qualifications sentence
    ("The newer data add three qualifications: the denominator matters, unallocated time is large and selective, and the public aggregate charts have allocation limits in recent years.",
     "Three qualifications follow: the denominator matters, unallocated time is large and selective, and public aggregate charts have allocation limits."),
    # Discussion: trim mechanism wording
    ("Four mechanisms are plausible: event-specific recording precision; small-cell suppression or chart construction that removes deaths from the time bins without any defect in the source field; a shift in death composition toward events and sources with more unallocated time; and the 2019 change in CFOI disclosure methodology, although the slope was already positive in 2011–2019 (+0.5950 percentage points per year). None can be tested without person-level data and documentation of chart construction, and we do not attribute the trend to any one of them.",
     "Four mechanisms are plausible: event-specific recording precision; small-cell suppression or chart construction; a shift in death composition toward events and sources with more unallocated time; and the 2019 CFOI disclosure change, although the slope was already positive in 2011–2019 (+0.5950 percentage points per year). None can be tested from aggregate charts."),
    # Discussion: JOH transferability without net length increase
    ("Linking the time field to hours worked and shift schedules in restricted-use CFOI data, and testing whether the 10:00–12:00 peak reported for construction falls is present for other events, are the next steps.",
     "The audit steps are portable to other occupational injury dashboards, although the specific gaps are WHC-specific; linking the time field to hours worked and shift schedules in restricted-use CFOI data is the next step."),
    # Limitations: chart-conditional and selective omission
    ("STROBE was applied as far as the aggregate design permits.",
     "Group-level shares are chart-conditional, and the period comparison cannot exclude selective omission. STROBE was applied as far as the aggregate design permits."),
    # Table 2 note
    ("Note. The annual unallocated share rose by 0.5765 percentage points per year (SE 0.0624; t = 9.235; P = 3.28×10⁻⁶; 95% CI 0.4374–0.7156; R² = 0.895). Pooled unallocated time was 11.81% in 2011–2019 (5,252 of 44,483) and 15.17% in 2020–2022 (2,342 of 15,440).",
     "Note. The annual unallocated share rose by 0.5765 percentage points per year (SE 0.0624; t = 9.235; P = 3.28×10⁻⁶; 95% CI 0.4374–0.7156; R² = 0.895). Pooled unallocated time was 11.81% in 2011–2019 (5,252 of 44,483) and 15.17% in 2020–2022 (2,342 of 15,440). Panel B percentages are conditional on each dimension's chart total and are not national missingness estimates."),
    # Version header
    ("**Word count:** 3,960 words", "**Word count:** {WORDS} words"),
]

for old, new in REPLACEMENTS:
    cnt = ms.count(old)
    if cnt != 1:
        raise SystemExit(f"expected 1 occurrence, got {cnt}: {old[:90]}")
    ms = ms.replace(old, new)

# Appendix updates
APP_REPLACEMENTS = [
    ("Manuscript_en_v1_JOH.md", "Manuscript_en_v2_JOH.md"),
    ("Note. The filtered sex chart (T=GE) returned lower totals than the main chart in every group where it differed and was not used as a denominator. The mining filtered series was empty in 2020 and 2022.",
     "Note. Difference % is the aggregate total difference divided by the main chart total; the largest group difference is shown in the final column. The filtered sex chart (T=GE) returned lower totals than the main chart in every group where it differed and was not used as a denominator. The mining filtered series was empty in 2020 and 2022."),
    ("Under the one-sided comparison against the national time-allocated share, 49 were above, 15 below and 172 crossed it.",
     "Under the one-way comparison including the simultaneous above and below cells, 49 were above, 15 below and 172 crossed it; excluding those cells, 40 were above and 10 below only against the national time-allocated share."),
]
for old, new in APP_REPLACEMENTS:
    cnt = app.count(old)
    if cnt != 1:
        raise SystemExit(f"expected 1 occurrence (appendix), got {cnt}: {old[:90]}")
    app = app.replace(old, new)

# Compute main-text word count using the verifier's definition
main_block = ms[ms.index("## Introduction"):ms.index("## Acknowledgments")]
main_words = len([w for w in main_block.split() if True])
# remove heading lines as verifier does
import re
main_words = len(re.sub(r"(?m)^#+ .*$", "", main_block).split())

ms = ms.replace("{WORDS}", f"{main_words:,}")
MS_V2.write_text(ms, encoding="utf-8", newline="\n")
APP_V2.write_text(app, encoding="utf-8", newline="\n")
print("main_words", main_words)
print("v2 written", MS_V2, len(ms.encode("utf-8")), APP_V2, len(app.encode("utf-8")))
