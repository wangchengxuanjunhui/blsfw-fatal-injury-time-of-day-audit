# -*- coding: utf-8 -*-
"""Build the three main-text figures (600 dpi PNG + TIFF), source CSVs and
figure_sources.json for the BLFW time-of-day measurement audit manuscript."""
from __future__ import annotations

import csv
import hashlib
import json
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
STAGE3 = HERE.parent
PIPE = STAGE3.parent
S2 = PIPE / "阶段2-B-职业伤害时点"

R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.titlesize": 9.0,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "savefig.dpi": 600,
})

BLUE = "#1f4e79"
ORANGE = "#c55a11"
GREEN = "#2e7d32"
GREY = "#6b6b6b"
RUST = "#9c3d1f"


def read_csv(name):
    with open(S2 / name, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


meta = {
    "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "manuscript": "Manuscript_en_v2_BMCPH.md",
    "stage2_results": str(S2 / "results_stage2.json"),
    "dpi": 600,
    "captions": {},
    "files_sha256": {},
}

# ------------------------------------------------------------------ Figure 1
bins = R["overall"]["bins"]
wins = R["overall"]["windows"]
short6 = ["00–03", "04–07", "08–11", "12–15", "16–19", "20–23"]
x = np.arange(6)
vals = [b["pct_known"] for b in bins]
lo = [b["pct_known"] - b["ci95_wilson"][0] for b in bins]
hi = [b["ci95_wilson"][1] - b["pct_known"] for b in bins]

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.6), gridspec_kw={"width_ratios": [1.15, 1.0]})
ax = axes[0]
bars = ax.bar(x, vals, width=0.66, color=BLUE, alpha=0.85, edgecolor="white", lw=0.4)
ax.errorbar(x, vals, yerr=[lo, hi], fmt="none", ecolor="black", elinewidth=0.8, capsize=2)
for i, b in enumerate(bins):
    ax.text(i, b["pct_known"] + hi[i] + 0.9, f"{b['n']:,}", ha="center", va="bottom", fontsize=6.4)
ax.set_xticks(x)
ax.set_xticklabels(short6)
ax.set_xlabel("Time of day (4-hour bins, start hour)")
ax.set_ylabel("Share of time-allocated deaths (%)")
ax.set_ylim(0, 36)
ax.set_title("A  Six 4-hour bins (time-allocated)", loc="left")
ax.grid(axis="y", alpha=0.25, lw=0.5)
ax.plot([], [], marker="o", ms=4.5, color=BLUE, ls="none", label="Time-allocated share")
ax.plot([], [], color=ORANGE, lw=4.5, alpha=0.35, label="Extreme bounds, all deaths")
ax.legend(loc="upper left", frameon=False)

ax = axes[1]
wnames = [("night_0000_0759", "Night\n00–08"), ("daytime_0800_1559", "Daytime\n08–16"),
          ("evening_1600_2359", "Evening\n16–24"), ("late_evening_2000_2359", "Late eve.\n20–24")]
yv = np.arange(4)[::-1]
for i, (k, label) in enumerate(wnames):
    w = wins[k]
    y = yv[i]
    ax.plot([w["pct_all_lower"], w["pct_all_upper"]], [y, y], color=ORANGE, lw=5.0,
            alpha=0.35, solid_capstyle="butt")
    ax.plot(w["pct_known"], y, marker="o", ms=5.0, color=BLUE, zorder=5)
    ax.text(w["pct_all_upper"] + 1.2, y, f"{w['pct_known']:.2f}%", va="center", fontsize=7)
ax.set_yticks(yv)
ax.set_yticklabels([w[1] for w in wnames])
ax.set_xlim(0, 74)
ax.set_xlabel("Percentage of deaths (%)")
ax.set_title("B  Four windows and bounds", loc="left")
ax.grid(axis="x", alpha=0.25, lw=0.5)
fig.tight_layout(w_pad=2.0)
fig.savefig(HERE / "Figure1.png", dpi=600)
fig.savefig(HERE / "Figure1.tif", dpi=600, pil_kwargs={"compression": "tiff_lzw"})
plt.close(fig)

with open(HERE / "Figure1_source.csv", "w", encoding="utf-8", newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["panel", "key", "label", "n_or_value", "pct_known", "ci_low", "ci_high", "pct_all_lower", "pct_all_upper"])
    for b in bins:
        wr.writerow(["A_bin", b["id"], b["short"], b["n"], b["pct_known"], b["ci95_wilson"][0], b["ci95_wilson"][1], b["pct_all_lower"], b["pct_all_upper"]])
    for k, _ in wnames:
        w = wins[k]
        wr.writerow(["B_window", k, k, w["n"], w["pct_known"], w["ci95_wilson"][0], w["ci95_wilson"][1], w["pct_all_lower"], w["pct_all_upper"]])

# ------------------------------------------------------------------ Figure 2
fig, axes = plt.subplots(2, 2, figsize=(7.2, 6.6))
ax = axes[0, 0]
years = list(range(2011, 2023))
miss = [float(r["missing_pct"]) for r in read_csv("annual_year_panel.csv")]
trend = R["missingness"]["annual_trend"]
yy = np.array(years)
coef = np.polyfit(yy, miss, 1)
ax.plot(yy, miss, marker="o", ms=3.2, lw=1.3, color=BLUE, label="Observed unallocated share")
ax.plot(yy, np.polyval(coef, yy), lw=1.1, ls="--", color=ORANGE,
        label=f"Linear trend +{trend['slope']:.4f} pp/yr")
ax.set_xticks(years[::2])
ax.set_xticklabels([str(y) for y in years[::2]])
ax.set_ylabel("Unallocated time of injury (%)")
ax.set_ylim(6, 18)
ax.set_title("A  Annual unallocated-time share", loc="left")
ax.grid(axis="y", alpha=0.25, lw=0.5)
ax.legend(loc="upper left", frameon=False)

ax = axes[0, 1]
ev = read_csv("event_time_panel.csv")
ev = sorted(ev, key=lambda r: float(r["missing_pct"]), reverse=True)
ev_short = {
    "Overexertion and bodily reaction": "Overexertion",
    "Exposure to harmful substances or environments": "Exposure",
    "Violence and other injuries by persons or animals": "Violence",
    "Falls, slips, trips": "Falls",
    "Fires and explosions": "Fires/explosions",
    "Contact with objects and equipment": "Contact",
    "Transportation incidents": "Transportation",
}
names = [ev_short.get(r["label"], r["label"]) for r in ev]
y = np.arange(len(ev))[::-1]
ax.barh(y, [float(r["missing_pct"]) for r in ev], color=BLUE, alpha=0.85, height=0.65)
for i, r in enumerate(ev):
    v = float(r["missing_pct"])
    ax.text(v + 0.8, y[i], f"{v:.2f}% ({int(r['time_missing']):,}/{int(r['total']):,})", va="center", fontsize=5.8)
ax.set_yticks(y)
ax.set_yticklabels(names, fontsize=6.6)
ax.set_xlim(0, 145)
ax.set_xlabel("Unallocated time of injury (%)")
ax.set_title("B  Unallocated time by event type", loc="left")
ax.grid(axis="x", alpha=0.25, lw=0.5)

ax = axes[1, 0]
src = read_csv("source_time_panel.csv")
src = sorted(src, key=lambda r: float(r["missing_pct"]), reverse=True)
src_short = {
    "Chemicals and chemical products": "Chemicals",
    "Other sources": "Other sources",
    "Persons, plants, animals, and minerals": "Persons/plants/animals",
    "Structures and surfaces": "Structures/surfaces",
    "Tools, instruments, and equipment": "Tools/instruments",
    "Containers, furniture, and fixtures": "Containers/furniture",
    "Parts and materials": "Parts/materials",
    "Machinery": "Machinery",
    "Vehicles": "Vehicles",
}
snames = [src_short.get(r["label"], r["label"]) for r in src]
y = np.arange(len(src))[::-1]
ax.barh(y, [float(r["missing_pct"]) for r in src], color=GREEN, alpha=0.85, height=0.65)
for i, r in enumerate(src):
    v = float(r["missing_pct"])
    ax.text(v + 0.8, y[i], f"{v:.2f}%", va="center", fontsize=6.2)
ax.set_yticks(y)
ax.set_yticklabels(snames, fontsize=6.6)
ax.set_xlim(0, 48)
ax.set_xlabel("Unallocated time of injury (%)")
ax.set_title("C  Unallocated time by source", loc="left")
ax.grid(axis="x", alpha=0.25, lw=0.5)

ax = axes[1, 1]
yc = read_csv("year_coverage_panel.csv")
ind = [float(r["industry_coverage_pct"]) for r in yc]
occ = [float(r["occupation_coverage_pct"]) for r in yc]
ax.plot(yy, ind, marker="o", ms=3.0, lw=1.3, color=RUST, label="Industry chart")
ax.plot(yy, occ, marker="s", ms=2.8, lw=1.3, color=BLUE, label="Occupation chart")
ax.axhline(100, color=GREY, lw=0.6, ls=":")
ax.set_xticks(years[::2])
ax.set_xticklabels([str(y) for y in years[::2]])
ax.set_ylabel("Coverage of national total (%)")
ax.set_ylim(93, 100.8)
ax.set_title("D  Chart coverage of national total", loc="left")
ax.grid(axis="y", alpha=0.25, lw=0.5)
ax.legend(loc="lower left", frameon=False)
fig.tight_layout()
fig.savefig(HERE / "Figure2.png", dpi=600)
fig.savefig(HERE / "Figure2.tif", dpi=600, pil_kwargs={"compression": "tiff_lzw"})
plt.close(fig)

with open(HERE / "Figure2_source.csv", "w", encoding="utf-8", newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["panel", "group", "value_pct", "detail"])
    for r in read_csv("annual_year_panel.csv"):
        wr.writerow(["A_annual_missing", r["year"], r["missing_pct"], f"missing={r['time_missing']};total={r['total']}"])
    for r in ev:
        wr.writerow(["B_event_missing", r["label"], r["missing_pct"], f"missing={r['time_missing']};total={r['total']}"])
    for r in src:
        wr.writerow(["C_source_missing", r["label"], r["missing_pct"], f"missing={r['time_missing']};total={r['total']}"])
    for r in yc:
        wr.writerow(["D_industry_coverage", r["year"], r["industry_coverage_pct"], f"gap={r['industry_gap']}"])
        wr.writerow(["D_occupation_coverage", r["year"], r["occupation_coverage_pct"], f"gap={r['occupation_gap']}"])

# ------------------------------------------------------------------ Figure 3
kb = R["key_bounds"]
sim = json.loads((STAGE3 / "simultaneous_bounds_classification.json").read_text(encoding="utf-8"))
sim_by_key = {g["key"]: g for g in sim["key_groups"]}
order = ["construction_daytime", "falls_daytime", "exposure_daytime", "transportation_night",
         "retail_late_evening", "accommodation_late_evening", "violence_evening", "health_care_night"]
wlabel = {"daytime_0800_1559": "Daytime", "night_0000_0759": "Night", "evening_1600_2359": "Evening",
          "late_evening_2000_2359": "Late evening"}
labels = []
for k in order:
    g = kb[k]
    lab = g["label"].replace(" and other injuries by persons or animals", "").replace(" to harmful substances or environments", "").replace(", slips, trips", "").replace(" and food services", "").replace(" and social assistance", "")
    labels.append(f"{lab} ({wlabel[g['window']]})")
y = np.arange(len(order))[::-1]
fig, ax = plt.subplots(figsize=(7.2, 4.5))
for i, k in enumerate(order):
    g = kb[k]
    sg = sim_by_key[k]
    yy_ = y[i]
    # national bounds bracket behind
    ax.plot([sg["national_lower"], sg["national_upper"]], [yy_, yy_], color=GREY, lw=1.2, ls=(0, (2, 1.5)), zorder=1)
    ax.plot([sg["national_lower"], sg["national_lower"]], [yy_ - 0.13, yy_ + 0.13], color=GREY, lw=1.0, zorder=1)
    ax.plot([sg["national_upper"], sg["national_upper"]], [yy_ - 0.13, yy_ + 0.13], color=GREY, lw=1.0, zorder=1)
    ax.plot([g["pct_all_lower"], g["pct_all_upper"]], [yy_, yy_], color=ORANGE, lw=5.5, alpha=0.45,
            solid_capstyle="butt", zorder=2)
    ax.plot([g["ci95_wilson"][0], g["ci95_wilson"][1]], [yy_, yy_], color="black", lw=1.0, zorder=3)
    above_sim = sg["simultaneous_class"] == "above_simultaneous"
    color = BLUE if above_sim else RUST
    ax.plot(g["pct_known_window"], yy_, marker="o", ms=4.8, color=color, zorder=5)
    ax.text(max(g["pct_all_upper"], sg["national_upper"]) + 1.2, yy_,
            f"{g['pct_known_window']:.2f} ({g['pct_all_lower']:.2f}–{g['pct_all_upper']:.2f})",
            va="center", fontsize=6.2)
ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=7.0)
ax.set_xlim(0, 114)
ax.set_ylim(-0.6, 7.95)
ax.set_xlabel("Percentage of deaths in the specified window (%)")
ax.set_title("Extreme bounds and simultaneous classification (eight key groups)", loc="left")
ax.grid(axis="x", alpha=0.25, lw=0.5)
h1, = ax.plot([], [], marker="o", ms=4.5, color=BLUE, ls="none", label="Above national bounds (simultaneous)")
h2, = ax.plot([], [], marker="o", ms=4.5, color=RUST, ls="none", label="Indeterminate (bounds cross national)")
h3, = ax.plot([], [], color=ORANGE, lw=4.5, alpha=0.45, label="Group extreme bounds, all deaths")
h4, = ax.plot([], [], color="black", lw=1.0, label="Wilson 95% CI, time-allocated deaths")
h5, = ax.plot([], [], color=GREY, lw=1.2, ls=(0, (2, 1.5)), label="National bounds, same window")
fig.legend([h1, h2, h3, h4, h5], [h1.get_label(), h2.get_label(), h3.get_label(), h4.get_label(), h5.get_label()],
           loc="lower center", ncol=2, frameon=False, fontsize=6.3, bbox_to_anchor=(0.5, -0.02))
fig.tight_layout(rect=(0, 0.12, 1, 1))
fig.savefig(HERE / "Figure3.png", dpi=600)
fig.savefig(HERE / "Figure3.tif", dpi=600, pil_kwargs={"compression": "tiff_lzw"})
plt.close(fig)

with open(HERE / "Figure3_source.csv", "w", encoding="utf-8", newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["key", "label", "window", "total", "time_known", "time_missing", "missing_pct", "pct_known", "ci_low", "ci_high", "pct_all_lower", "pct_all_upper", "national_pct_known", "national_lower", "national_upper", "diff_vs_national_pp", "simultaneous_class", "one_sided_vs_known", "extreme_position"])
    for k in order:
        g = kb[k]
        sg = sim_by_key[k]
        wr.writerow([k, g["label"], g["window"], g["total"], g["time_known"], g["time_missing"], g["missing_pct"], g["pct_known_window"], g["ci95_wilson"][0], g["ci95_wilson"][1], g["pct_all_lower"], g["pct_all_upper"], sg["national_known_pct"], sg["national_lower"], sg["national_upper"], g["diff_vs_national_pp"], sg["simultaneous_class"], sg["one_sided_vs_known"], g["extreme_position"]])

# ------------------------------------------------------------------ metadata
caps = {
    "Figure1": "Figure 1. Time-of-day distribution of fatal occupational injuries, United States, 2011–2022. (A) Time-allocated deaths in six 4-hour bins, with the percentage of time-allocated deaths and Wilson 95% confidence interval. (B) Four wider windows: percentage of time-allocated deaths (points) and lower and upper bounds across all deaths (bars). Time-allocated deaths, n=52,329; total deaths, n=59,923. Source data: Figure1_source.csv.",
    "Figure2": "Figure 2. Unallocated time of injury and chart coverage, 2011–2022. (A) Annual unallocated-time percentage with a fitted linear trend (+0.5765 percentage points per year; p=3.28×10⁻⁶). (B) Unallocated-time percentage by event type. (C) Unallocated-time percentage by source of injury. (D) Coverage of the industry and occupation charts relative to national annual totals, defined as the annual chart sum divided by the national annual total, showing the 2020–2022 gaps. Source data: Figure2_source.csv.",
    "Figure3": "Figure 3. Extreme bounds and simultaneous worst-case classification for the eight illustrative groups. Points show the percentage in the specified window among time-allocated deaths; black horizontal lines show Wilson 95% confidence intervals; coloured horizontal bars show the lower and upper bounds across all deaths. Small grey brackets mark the national all-death bounds for the same window. Blue points mark groups whose lower bound exceeds the national upper bound (above national bounds); rust points mark groups whose bounds are indeterminate against the national bounds. Groups are ordered as in Table 3. Source data: Figure3_source.csv.",
}
meta["captions"] = caps
for i in (1, 2, 3):
    for ext in ("png", "tif"):
        p = HERE / f"Figure{i}.{ext}"
        meta["files_sha256"][p.name] = {"bytes": p.stat().st_size, "sha256": sha(p)}
for i in (1, 2, 3):
    p = HERE / f"Figure{i}_source.csv"
    meta["files_sha256"][p.name] = {"bytes": p.stat().st_size, "sha256": sha(p)}
(HERE / "figure_sources.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("figures built")
for k, v in meta["files_sha256"].items():
    print(k, v["bytes"], v["sha256"][:16])
