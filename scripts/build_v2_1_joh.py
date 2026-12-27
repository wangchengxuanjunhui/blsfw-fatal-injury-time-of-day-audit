# -*- coding: utf-8 -*-
"""Build JOH v2.1 from reviewed v2 with only P2 clarity edits:
(1) Conclusions and prevention paragraph carry the narrow-margin qualifier;
(2) Appendix removes internal stage/file residue;
(3) Appendix S6.1 explicitly states the event-chart versus national unallocated residual.
No number, table cell, model or conclusion direction changes."""
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业伤害时点")
MS_V2 = STAGE3 / "Manuscript_en_v2_JOH.md"
APP_V2 = STAGE3 / "Appendix_en_v2_JOH.md"
MS_V21 = STAGE3 / "Manuscript_en_v2_1_JOH.md"
APP_V21 = STAGE3 / "Appendix_en_v2_1_JOH.md"

ms = MS_V2.read_text(encoding="utf-8")
app = APP_V2.read_text(encoding="utf-8")

REPL = [
    ("Three of eight illustrative subgroup patterns remained above the national upper bounds under simultaneous worst-case bounds, three more only under a one-sided comparison, and two crossed it.",
     "Three of eight illustrative subgroup patterns had lower bounds only marginally above the national upper bounds under simultaneous worst-case bounds, three more only under a one-sided comparison, and two crossed it."),
    ("the late-evening concentration in accommodation and food services remained above the national bounds; the patterns for falls, retail trade and violence were directionally similar but indeterminate.",
     "the late-evening concentration in accommodation and food services had lower bounds only marginally above the national upper bounds; the patterns for falls, retail trade and violence were directionally similar but indeterminate."),
    ("Those three positive values are differences from the national time-allocated share, not margins above the national upper bound.",
     "Those values are differences from the national time-allocated share, not upper-bound margins."),
    ("This unweighted regression is a descriptive summary; it assumes independent annual observations, ignores heteroskedasticity and autocorrelation, and reflects the 2011–2012 level shift.",
     "This unweighted regression is descriptive; it assumes independent observations, ignores heteroskedasticity and autocorrelation, and reflects the 2011–2012 level shift."),
    ("These narrow margins are sensitive to small perturbations, so the three classifications are directional.",
     "These narrow margins are perturbation-sensitive, so the three classifications are directional."),
]
for old, new in REPL:
    if ms.count(old) != 1:
        raise SystemExit(f"ms count {ms.count(old)} for {old[:80]}")
    ms = ms.replace(old, new)

# update word count header
import re
main_block = ms[ms.index("## Introduction"):ms.index("## Acknowledgments")]
main_words = len(re.sub(r"(?m)^#+ .*$", "", main_block).split())
ms = re.sub(r"\*\*Word count:\*\* [\d,]+ words", f"**Word count:** {main_words:,} words", ms, count=1)

APP_REPL = [
    ("Supplementary Material for Manuscript_en_v2_JOH.md.", "Supplementary Material for Manuscript_en_v2_1_JOH.md."),
    ("the stage 2 analysis panels (stage 2-B occupational injury time-of-day panels), results_stage2.json and simultaneous_bounds_classification.json.",
     "the derived occupational injury time-of-day panels, the numerical results and simultaneous_bounds_classification.json."),
    ("The national total is 59,923 deaths. The national time chart is 52,329 time-allocated deaths. Gaps are chart sum minus the national figure.",
     "The national total is 59,923 deaths. The national time chart is 52,329 time-allocated deaths. Gaps are chart sum minus the national figure. The event chart's unallocated residual is 7,767 deaths, compared with 7,594 in the national time chart."),
]
for old, new in APP_REPL:
    if app.count(old) != 1:
        raise SystemExit(f"app count {app.count(old)} for {old[:80]}")
    app = app.replace(old, new)

MS_V21.write_text(ms, encoding="utf-8", newline="\n")
APP_V21.write_text(app, encoding="utf-8", newline="\n")
print("v2.1 main_words", main_words, "ms bytes", len(ms.encode("utf-8")), "app bytes", len(app.encode("utf-8")))
