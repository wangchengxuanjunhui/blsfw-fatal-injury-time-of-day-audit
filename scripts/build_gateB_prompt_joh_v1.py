# -*- coding: utf-8 -*-
"""Build Gate B v1 prompts for the BLFW time-of-day audit converted to JOH format
(Manuscript_en_v1_JOH.md + Appendix_en_v1_JOH.md), target Journal of Occupational Health.
Email redacted from prompt text; manuscript on disk untouched."""
import hashlib
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业伤害时点")
MS = STAGE3 / "Manuscript_en_v1_JOH.md"
APPX = STAGE3 / "Appendix_en_v1_JOH.md"
OUT = Path(__file__).resolve().parent / "gateB_joh_v1"
EMAIL = "16263597@cumt.edu.cn"

COMMON = """You are a peer reviewer conducting a Gate B adversarial review for the \
Journal of Occupational Health (JOH; Oxford University Press on behalf of the Japan Society \
for Occupational Health; eISSN 1348-9585; SCIE-indexed; JCR Q2 (2025, second-hand); Medicine \
Zone 4 (2026, second-hand); not Top; Journal Impact Factor 2.8 (2025, second-hand); APC USD \
1,250 for non-members, per DOAJ 2026-12-27, above CNY 5,000 requiring author confirmation). \
The journal's broad scope covers occupational health topics and large-scale epidemiological \
studies; its Aims & Scope and Guide for Authors were checked from the 2026-12-27 search \
snapshot because the official page returned HTTP 403 (reviewed in the conversion record). \
Original Article requirements applied to this submission: main text no more than 4,000 words \
(Introduction through Discussion, excluding headings, abstract, key points, references, \
tables and figure legends); structured abstract no more than 250 words with Objectives, \
Methods, Results and Conclusions and no citations or abbreviations in the abstract; 3-6 \
keywords; Key points in three prescribed headings (What is already known on this topic / \
What this study adds / How this study might affect research, practice, or policy) totalling \
3-5 sentences and no more than 250 words; main text with Introduction, Methods, Results and \
Discussion, AMA style, US spelling; at least 3 verified JOH self-citations; 3 tables and 3 \
figures in the main text, with supplementary tables S1-S6, the STROBE checklist and the \
236-cell simultaneous-bounds classification file. The manuscript is a retrospective \
consistency and availability audit of the public NIOSH Worker Health Charts (WHC) \
time-of-injury field (BLS CFOI, 2011-2022). Author identity details are partly redacted for \
review. Be concrete, terse and evidence-grounded. Do not invent literature, numbers, DOIs or \
reviewer opinions. Respond in English.
"""

ROLE_ADV = """ROLE: ADVERSARIAL REVIEWER (DeepSeek). Review this JOH Original Article as if you \
were a skeptical peer reviewer for the Journal of Occupational Health. Attack its data \
provenance, denominators, unallocated-time residual, simultaneous worst-case bounds, \
temporal comparisons, chart-consistency audit, external comparisons, causal and \
generalisability language, and scope fit. Check the numbers in the abstract, main text, \
Tables 1-3 and Supplementary Tables S1-S6 for internal agreement. Check whether the \
conversion to JOH format introduced errors or omissions (abstract and key-point claims, \
reference renumbering and JOH self-citations, compressed methods and results, figures and \
legends). List every blocking (P0) and major (P1) issue you can substantiate. Do not raise \
issues that the manuscript already explicitly discloses and handles unless the handling \
itself is inadequate.
"""

ROLE_VER = """ROLE: VERIFICATION REVIEWER (Zhipu). Your job is to verify the factual, \
arithmetic and reporting integrity of this JOH submission: check that abstract, key points, \
main text, Tables 1-3 and Supplementary Tables S1-S6 are mutually consistent; that \
percentages, counts, confidence intervals, chi-square values, slopes, coverage gaps and \
simultaneous-bound classifications follow from the stated denominators; that the abstract \
and main-text word/keyword/key-point limits and JOH formatting are met; that reference \
numbering, AMA style and JOH self-citations are coherent; and that the conclusions do not \
exceed the evidence. Then answer the four questions. List any blocking (P0) and major (P1) \
issues you can substantiate.
"""

ROLE_ADV_NEW = """ROLE: ADVERSARIAL REVIEWER (Moonshot Kimi, new vendor, independent). You did \
not review any earlier version. Review this JOH manuscript as if for the Journal of \
Occupational Health, attacking its public-data provenance, denominator choices, unallocated \
time interpretation, extreme-bound arithmetic, temporal trend and period comparisons, chart \
coverage audit, external comparators, causal language, generalisability and JOH scope fit. \
Check the abstract, key points, main text, tables and supplementary tables for internal \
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
        "deepseek": ROLE_ADV,
        "zhipu": ROLE_VER,
        "kimi": ROLE_ADV_NEW,
    }
    meta = {}
    for key, role in targets.items():
        prompt = (COMMON + "\n" + role + "\n" + FOUR_QUESTIONS + "\n\n=== MANUSCRIPT ===\n" + ms
                  + "\n\n=== APPENDIX ===\n" + app + "\n")
        p = OUT / f"gateB_en_v1_JOH_prompt_{key}.txt"
        p.write_text(prompt, encoding="utf-8", newline="\n")
        h = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
        meta[key] = {"file": p.name, "chars": len(prompt), "sha256": h}
        print(key, len(prompt), "chars", h[:16])
    import json
    (OUT / "gateB_en_v1_JOH_prompts_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
