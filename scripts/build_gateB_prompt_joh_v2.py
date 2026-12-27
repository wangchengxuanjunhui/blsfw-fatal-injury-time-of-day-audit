# -*- coding: utf-8 -*-
"""Build Gate B v2 re-review prompts for JOH (Manuscript_en_v2_JOH.md +
Appendix_en_v2_JOH.md), target Journal of Occupational Health. Email redacted
from prompt text; manuscript on disk untouched."""
import hashlib
import json
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业伤害时点")
MS = STAGE3 / "Manuscript_en_v2_JOH.md"
APPX = STAGE3 / "Appendix_en_v2_JOH.md"
OUT = Path(__file__).resolve().parent / "gateB_joh_v2"
EMAIL = "16263597@cumt.edu.cn"

COMMON = """You are a peer reviewer conducting a Gate B adversarial review for the \
Journal of Occupational Health (JOH; Oxford University Press on behalf of the Japan Society \
for Occupational Health; eISSN 1348-9585; SCIE-indexed; JCR Q2 (2025, second-hand); Medicine \
Zone 4 (2026, second-hand); not Top; Journal Impact Factor 2.8 (2025, second-hand); APC USD \
1,250 for non-members, per DOAJ 2026-12-27, above CNY 5,000 requiring author confirmation). \
The journal's broad scope covers occupational health topics and large-scale epidemiological \
studies. Original Article requirements applied to this submission: main text no more than \
4,000 words (Introduction through Discussion, excluding headings, abstract, key points, \
references, tables and figure legends); structured abstract no more than 250 words with \
Objectives, Methods, Results and Conclusions and no citations or abbreviations in the \
abstract; 3-6 keywords; Key points in three prescribed headings (What is already known on \
this topic / What this study adds / How this study might affect research, practice, or \
policy) totalling 3-5 sentences and no more than 250 words; main text with Introduction, \
Methods, Results and Discussion, AMA style, US spelling; at least 3 verified JOH \
self-citations; 3 tables and 3 figures in the main text, with Supplementary Tables S1-S6, \
the STROBE checklist and the 236-cell simultaneous-bounds classification file. The \
manuscript is a retrospective consistency and availability audit of the public NIOSH Worker \
Health Charts (WHC) time-of-injury field (BLS CFOI, 2011-2022). Author identity details are \
partly redacted for review. Be concrete, terse and evidence-grounded. Do not invent \
literature, numbers, DOIs or reviewer opinions. Respond in English.
"""

V1_FIX_SUMMARY = """The previous version (v1 JOH) received no P0 from any of three vendors \
(DeepSeek, Zhipu, Kimi), but two vendors recommended Major revision and raised these P1s: \
(1) the three illustrative groups classified as above the national upper bounds had razor-thin \
margins (0.44, 0.05 and 0.08 percentage points), so the binary "exceeded / remained above" \
language overstated robustness; (2) group-level unallocated shares are conditional on \
incomplete chart totals and could be misread as national missingness; (3) the unweighted OLS \
annual trend was presented with precise P values and R2, overstating inferential precision; \
(4) the 2011-2019 vs 2020-2022 composition comparison did not address selective omission of \
time-allocated deaths; (5) the US-specific audit lacked an explicit transferability statement \
for JOH's international readership; plus P2s on non-US spelling, internal process residue, \
confusing percentage-point labels, chart-conditional Table 2 values, and external counts being \
mistaken for validation of time allocation. v2: (a) reframes the three groups as lower bounds \
only marginally above the national upper bounds, gives the 0.44/0.05/0.08 margins, labels \
+15.10/+12.83/+16.01 as differences from the national time-allocated share, and states that \
these narrow margins are sensitive to small perturbations and directional; (b) adds explicit \
chart-conditional statements to Methods, Table 2 Panel B note, Results and Limitations; \
(c) adds a descriptive-summary caveat for the unweighted OLS (independent annual observations, \
heteroskedasticity, autocorrelation, 2011-2012 level shift) and calls the abstract/key-point \
trend descriptive; (d) adds a caveat that the period comparison covers chart-represented \
deaths only and cannot exclude selective omission; (e) adds that the audit steps are portable \
to other occupational injury dashboards, with WHC-specific gaps named; (f) converts British \
spellings to US spelling (analyzed, behavior, modernized, standardized, summarized, totaled, \
colored, gray), removes internal stage/assertion residue, and clarifies that external matches \
validate aggregate totals only. Main text is 3,991 words, abstract 248 words.
"""

ROLE_ADV_RE = """ROLE: ADVERSARIAL RE-REVIEWER (DeepSeek). You reviewed v1 and raised the \
fragile-bound, chart-conditional, OLS-precision and external-validation issues. Verify whether \
v2 truly clears your v1 P1s and does not introduce new errors. Concentrate on whether the \
narrow margins are now described honestly, whether the chart-conditional caveats are \
prominent enough, whether the OLS caveat is sufficient without a new model, whether the \
selective-omission caveat covers the period comparison, and whether the JOH transferability \
statement is substantive rather than boilerplate. List every remaining blocking (P0) and major \
(P1) issue you can substantiate. If none remains, say so explicitly.
"""

ROLE_VER = """ROLE: VERIFICATION RE-REVIEWER (Zhipu). Verify v2 factual, arithmetic and \
reporting integrity: check that abstract, key points, main text, Tables 1-3 and Supplementary \
Tables S1-S6 (including the clarified S6.3 and S6.6) are mutually consistent; that \
percentages, counts, confidence intervals, chi-square values, slopes, coverage gaps and \
simultaneous-bound classifications follow from the stated denominators; that the JOH word, \
abstract, keyword and key-point limits and US spelling are met; that reference numbering, AMA \
style and JOH self-citations are coherent; and that conclusions do not exceed the evidence. \
Then answer the four questions. List any remaining blocking (P0) and major (P1) issues you can \
substantiate.
"""

ROLE_ADV_NEW = """ROLE: ADVERSARIAL REVIEWER (Qwen, new vendor, independent). You did not \
review any earlier version. Review this JOH manuscript as if for the Journal of Occupational \
Health, attacking its public-data provenance, denominator choices, unallocated-time \
interpretation, extreme-bound arithmetic and stability, temporal trend and period comparisons, \
chart coverage audit, external comparators, causal language, generalisability and JOH scope \
fit. Check the abstract, key points, main text, tables and supplementary tables for internal \
agreement. List every blocking (P0) and major (P1) issue you can substantiate. Do not raise \
issues the manuscript already explicitly discloses and handles unless the handling itself is \
inadequate.
"""

FOUR_QUESTIONS = """Answer ALL FOUR questions explicitly, each under its own heading:
Q1. In one sentence, what is the paper's contribution?
Q2. How much better is the paper than the dumbest reasonable benchmark (e.g., reporting the \
raw distribution of time-allocated deaths without auditing unallocated time, coverage or \
denominators)? Does the main table give the comparison? Is the stated contribution \
substantive or only a data-quality checklist?
Q3. Does the strength of the conclusions exceed the evidence? Point to specific sentences if yes.
Q4. Would the Journal of Occupational Health accept this kind of paper (scope fit, study type, \
data type, method, geography)? Give a judgement: clear fit / borderline / not fit, with reasons.

Then provide:
- A severity-classified list of issues: P0 (must fix before submission), P1 (major revision), \
P2 (minor). For each issue give a short title, the location, the problem, and a concrete \
suggested fix. If you find no P0, say "P0: none" explicitly.
- Your overall recommendation: Accept / Minor revision / Major revision / Reject.
- A final line exactly in this format: "P0_REMAINS: yes" or "P0_REMAINS: no".
"""


def main():
    ms = MS.read_text(encoding="utf-8").replace(EMAIL, "[email redacted for review]")
    app = APPX.read_text(encoding="utf-8").replace(EMAIL, "[email redacted for review]")
    OUT.mkdir(parents=True, exist_ok=True)
    targets = {
        "deepseek": ROLE_ADV_RE,
        "zhipu": ROLE_VER,
        "qwen": ROLE_ADV_NEW,
    }
    meta = {}
    for key, role in targets.items():
        prompt = (COMMON + "\n" + role + "\n" + V1_FIX_SUMMARY + "\n" + FOUR_QUESTIONS
                  + "\n\n=== MANUSCRIPT ===\n" + ms + "\n\n=== APPENDIX ===\n" + app + "\n")
        p = OUT / f"gateB_en_v2_JOH_prompt_{key}.txt"
        p.write_text(prompt, encoding="utf-8", newline="\n")
        h = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
        meta[key] = {"file": p.name, "chars": len(prompt), "sha256": h}
        print(key, len(prompt), "chars", h[:16])
    (OUT / "gateB_en_v2_JOH_prompts_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
