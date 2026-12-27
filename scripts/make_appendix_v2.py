# -*- coding: utf-8 -*-
"""Generate Appendix_en_v2_BMCPH.md from the v1 builder with Gate B v1 fixes and
the simultaneous worst-case bounds classification table."""
import csv
import json
import shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent
s3 = SRC.parent.parent.parent / "阶段3-B-职业伤害时点"
S2 = s3.parent / "阶段2-B-职业伤害时点"
v1 = (SRC / "build_appendix_tables.py").read_text(encoding="utf-8")

t = v1
reps = [
    ('out = HERE / "Appendix_en_v1_BMCPH.md"', 'out = HERE / "Appendix_en_v2_BMCPH.md"'),
    ('A("> Additional file 1 for the manuscript Manuscript_en_v1_BMCPH.md. Tables A1–A6 are derived from the 116 cached NIOSH Worker Health Charts responses, the stage 2 analysis panels (阶段2-B-职业伤害时点) and results_stage2.json. Percentages in the six bins and four windows use known-time deaths in the same group as the denominator.")',
     'A("Additional file 1 for Manuscript_en_v2_BMCPH.md. Tables A1–A6 are derived from the 116 cached NIOSH Worker Health Charts responses, the stage 2 analysis panels (阶段2-B-职业伤害时点), results_stage2.json and simultaneous_bounds_classification.json. The residual total minus the six time bins is called unallocated time of injury; it may reflect true missingness, small-cell suppression or chart construction. Percentages in the six bins and four windows use time-allocated deaths in the same group as the denominator.")'),
    ("| Event type | Total | Known time | Missing time (%) |", "| Event type | Total | Time allocated | Unallocated time (%) |"),
    ("| Industry | Total | Known time | Missing time (%) |", "| Industry | Total | Time allocated | Unallocated time (%) |"),
    ("| Occupation | Total | Known time | Missing time (%) |", "| Occupation | Total | Time allocated | Unallocated time (%) |"),
    ("| Source of injury | Total | Known time | Missing time (%) |", "| Source of injury | Total | Time allocated | Unallocated time (%) |"),
    ("| Year | Total | Known time | Missing time (%) |", "| Year | Total | Time allocated | Unallocated time (%) |"),
    ("Known-time", "Time-allocated"),
    ("known-time deaths", "time-allocated deaths"),
    ("known-time", "time-allocated"),
    ("Missing time", "Unallocated time"),
    ("missing time", "unallocated time"),
    ("missingness", "unallocated time"),
    ("Known time", "Time allocated"),
    ("## Table A6. Measurement audit of public charts", "## Table A6. Consistency audit of public charts"),
    ("| Dimension | Chart total | Gap vs national total | Coverage % | Known-time total | Gap vs national time chart | % of known-time total | Known-time coverage % |",
     "| Dimension | Chart total | Gap vs national total | Coverage % | Time-allocated total | Gap vs national time chart | % of time-allocated total | Time-allocated coverage % |"),
    ("The national total is 59,923 deaths. The national time chart is 52,329 known-time deaths.",
     "The national total is 59,923 deaths. The national time chart is 52,329 time-allocated deaths."),
    ("A total of 236 group-window combinations were assessed across 59 groups and four windows: 49 were above the national share under both extreme bounds, 15 were below under both bounds, and 172 crossed it.",
     "Simultaneous worst-case classification across the 236 group-window cells: 9 above the national bounds (group lower bound > national upper bound), 5 below (group upper bound < national lower bound) and 222 indeterminate. Under the one-sided comparison against the national time-allocated share, 49 were above, 15 below and 172 crossed it. Among the eight selected key groups, 3 were above simultaneous bounds (construction daytime, transportation and warehousing night, accommodation and food services late evening), 3 exceeded the national time-allocated share only (falls daytime, retail trade late evening, violence evening) and 2 crossed it (exposure daytime, health care and social assistance night). See A6.8."),
]
for a, b in reps:
    if a not in t:
        print("MISSING in builder:", a[:80])
    t = t.replace(a, b)

# Add custom label for private_industry and revised note inside A6.4 loop
old_loop = '''for k in ["sex", "age", "worker_status", "worker_activity", "worker_location", "race", "ownership", "nature", "part_of_body", "government_industry", "private_industry"]:
    v = ma["dimension_coverage"][k]
    A(f"| {k.replace('_', ' ')} | {v['groups']} | {n(v['sum'])} | {v['gap_vs_total']} | {v['coverage_pct']:.2f} | {v['note']} |")'''
new_loop = '''label_map = {"private_industry": "industry chart (T=1)"}
note_map = {"private_industry": "T=1 industry chart, includes public administration, same as industry table"}
for k in ["sex", "age", "worker_status", "worker_activity", "worker_location", "race", "ownership", "nature", "part_of_body", "government_industry", "private_industry"]:
    v = ma["dimension_coverage"][k]
    label = label_map.get(k, k.replace("_", " "))
    note = note_map.get(k, v["note"])
    A(f"| {label} | {v['groups']} | {n(v['sum'])} | {v['gap_vs_total']} | {v['coverage_pct']:.2f} | {note} |")'''
if old_loop not in t:
    print("MISSING A6.4 loop")
t = t.replace(old_loop, new_loop)

# Append A6.8 before writing output
old_out = 'out = HERE / "Appendix_en_v2_BMCPH.md"\nout.write_text("\\n".join(lines) + "\\n", encoding="utf-8")'
new_out = '''A("### A6.8. Simultaneous worst-case bounds classification for the eight selected key groups")
A("")
sim = json.loads((HERE / "simultaneous_bounds_classification.json").read_text(encoding="utf-8"))
A("| Group | Window | Group bounds (%) | National bounds (%) | Simultaneous class | One-sided vs national share |")
A("|---|---|---|---|---|---|")
for g in sim["key_groups"]:
    A(f"| {g['label']} | {g['window']} | {g['pct_all_lower']:.2f}–{g['pct_all_upper']:.2f} | {g['national_lower']:.2f}–{g['national_upper']:.2f} | {g['simultaneous_class']} | {g['one_sided_vs_known']} |")
A("")
A("Note. Above simultaneous: group lower bound exceeds the national upper bound in the same window. Above known-share only: group lower bound exceeds the national time-allocated percentage but not the national upper bound. Crosses: group bounds span the national time-allocated percentage. Across all 236 group-window cells, the simultaneous classes were 9 above, 5 below and 222 indeterminate.")
A("")

out = HERE / "Appendix_en_v2_BMCPH.md"
out.write_text("\\n".join(lines) + "\\n", encoding="utf-8")'''
if old_out not in t:
    print("MISSING output block")
t = t.replace(old_out, new_out)

(SRC / "build_appendix_tables_v2.py").write_text(t, encoding="utf-8")
print("wrote build_appendix_tables_v2.py")
