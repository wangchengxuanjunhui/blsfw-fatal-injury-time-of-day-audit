# -*- coding: utf-8 -*-
"""Build Gate B v2 re-review prompts for the BLFW consistency and availability
audit (Manuscript_en_v2_BMCPH.md + Appendix_en_v2_BMCPH.md), target journal
BMC Public Health. Email redacted from prompt text; manuscript on disk untouched."""
import hashlib
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业伤害时点")
MS = STAGE3 / "Manuscript_en_v2_BMCPH.md"
APPX = STAGE3 / "Appendix_en_v2_BMCPH.md"
OUT = Path(__file__).resolve().parent
EMAIL = "16263597@cumt.edu.cn"

COMMON = """You are a peer reviewer conducting a Gate B adversarial review for BMC Public Health \
(BMC / Springer Nature; ISSN 1471-2458; open access; SCIE-indexed per the project journal registry; \
2026 Xinrui Medicine Zone 2; Journal Impact Factor 4.4 (2026); acceptance about 50% and LetPub \
user-reported time about 1.0 month, both second-hand; Article Processing Charge 3,150 EUR / \
3,450 USD / 2,690 GBP per DOAJ on 2026-12-27; APC above 5,000 CNY requires author confirmation). \
The journal's Aims & Scope (Springer Link journal page, search snapshot 2026-12-27; direct page \
returned HTTP 503) states: "BMC Public Health is an open access, peer-reviewed journal that \
considers articles on the epidemiology of disease and the understanding of all aspects of public \
health. The journal has a special focus on the social determinants of health, the environmental, \
behavioral, and occupational correlates of health and disease, and the impact of health policies, \
practices and interventions on the community. BMC Public Health welcomes manuscripts in the \
following broad areas of research: Biostatistics and methods, ... Environmental health, ... \
Injury and violence prevention, Occupational health, ..." The journal does not publish clinical \
research. Requirements for a Research article (BMC general guidance snapshot 2026-12-27): \
structured abstract no more than 350 words with Background, Methods, Results, Conclusions and no \
references in the abstract; 3-10 keywords; Background, Methods, Results, Discussion, Conclusions, \
Declarations; Vancouver numbered references; STROBE checklist for observational studies; figures \
at least 300 dpi; no hard main-text word limit. The manuscript is a retrospective consistency \
and availability audit of the public NIOSH Worker Health Charts (WHC) fatal-injury time-of-injury \
field (BLS CFOI, 2011-2022). Author identity details are partly redacted for review. Be concrete, \
terse and evidence-grounded. Do not invent literature, numbers, DOIs or reviewer opinions. \
Respond in English.
"""

V1_FIX_SUMMARY = """The previous version (v1) received one blocking finding from an adversarial reviewer: \
P0-1, the subgroup comparison against the national share ignored national unallocated-time \
uncertainty; a group should be called above only if its lower bound exceeds the national upper \
bound. The authors recomputed a simultaneous worst-case classification (9 above, 5 below, 222 \
indeterminate across 236 group-window cells; among the eight selected key groups only construction \
daytime, transportation/warehousing night and accommodation/food late evening remain above, three \
more only exceed the national time-allocated share in a one-sided comparison, and two cross it) and \
updated abstract, results, Table 3, Figure 3, discussion, conclusions and Appendix A6.6/A6.8. \
They also changed terminology to unallocated time of injury (chart residual), reframed the audit as \
consistency and availability (not accuracy), described intervals and p values as model-based \
descriptive summaries for census counts, labelled key groups as selected rather than prespecified, \
clarified the T=1 industry chart and chart-allocation interpretation, added small-denominator \
caveats, added annual-trend nonlinearity/descriptive caveats, explained the 30 event cells, and \
noted the 2022 data end / 2026 access as a timeliness limitation.
"""

ROLE_ADV_RE = """ROLE: ADVERSARIAL RE-REVIEWER. You reviewed v1 and raised the blocking issue above. \
Verify whether the v2 changes truly clear P0-1 and do not introduce new errors. Concentrate on \
the simultaneous worst-case classification arithmetic, the Table 3 and Appendix A6.8 labels, the \
revised abstract/conclusions claims, the unallocated-time terminology, and any remaining \
overstatement, inconsistency or scope problem. List every blocking (P0) and major (P1) issue you \
can substantiate. If none remains, say so explicitly.
"""

ROLE_VER = """ROLE: VERIFICATION REVIEWER. Your job is to verify v2 factual, arithmetic and \
reporting integrity: check that abstract, main text, Tables 1-3 and Appendix A1-A6 (including \
A6.8) are mutually consistent and that percentages, counts, confidence intervals, chi-square \
values, slopes and simultaneous-bound classifications follow from the stated denominators; check \
reference list coherence, STROBE reporting and BMC Public Health format compliance; check that \
conclusions do not exceed the evidence. Then answer the four questions. List any blocking (P0) \
and major (P1) issues you can substantiate.
"""

ROLE_ADV_NEW = """ROLE: ADVERSARIAL REVIEWER (new vendor, independent). You did not review v1. \
Review the v2 manuscript as if for BMC Public Health, attack its data, denominators, unallocated \
time treatment, simultaneous extreme bounds, temporal comparisons, chart consistency audit, \
causal language, generalisability and scope fit. Check the numbers in abstract, text, tables and \
appendix for internal agreement. List every blocking (P0) and major (P1) issue you can substantiate. \
Do not raise issues the manuscript already explicitly discloses and handles unless the handling \
itself is inadequate.
"""

FOUR_QUESTIONS = """Answer ALL FOUR questions explicitly, each under its own heading:
Q1. In one sentence, what is the paper's contribution?
Q2. How much better is the paper than the dumbest reasonable benchmark (e.g., reporting the raw \
distribution of time-allocated deaths without auditing unallocated time, coverage or denominators)? \
Does the main table give the comparison? Is the stated contribution substantive or only a \
data-quality checklist?
Q3. Does the strength of the conclusions exceed the evidence? Point to specific sentences if yes.
Q4. Would BMC Public Health accept this kind of paper (scope fit, study type, data type, method, \
geography)? Give a judgement: clear fit / borderline / not fit, with reasons.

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
    targets = {
        "deepseek": ROLE_ADV_RE + "\n" + V1_FIX_SUMMARY,
        "zhipu": ROLE_VER,
        "kimi": ROLE_ADV_NEW,
    }
    for key, role in targets.items():
        prompt = (COMMON + "\n" + role + "\n" + FOUR_QUESTIONS + "\n\n=== MANUSCRIPT ===\n" + ms
                  + "\n\n=== APPENDIX ===\n" + app + "\n")
        p = OUT / f"gateB_en_v2_prompt_{key}.txt"
        p.write_text(prompt, encoding="utf-8")
        print(key, len(prompt), "chars", hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:16])


if __name__ == "__main__":
    main()
