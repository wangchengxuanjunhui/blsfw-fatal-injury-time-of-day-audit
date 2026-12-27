# Time of day of fatal occupational injuries, United States, 2011-2022: a consistency and availability audit of the time-of-injury field in the NIOSH Worker Health Charts

This repository contains the analysis code, cached public data, derived panels, figures, manuscript files and pre-submission audit records for a consistency and availability audit of the public NIOSH Worker Health Charts (WHC) fatal-injury time-of-injury field (`bls-fw`), which republishes US Bureau of Labor Statistics (BLS) Census of Fatal Occupational Injuries (CFOI) aggregate counts. The manuscript files in `manuscript/` are formatted for the Journal of Occupational Health (JOH) Original Article category (v2.1, 3,988 words, four-section abstract 248 words, Key points 131 words, 3 tables, 3 figures, 34 references including 3 JOH self-citations).

## What the study does

- Uses 215 cached JSON files collected on 27 December 2026 (116 chart responses plus probe metadata), covering 59,923 fatal occupational injuries in 2011-2022.
- Reports the time-of-day distribution under two denominators: the percentage among time-allocated deaths (six 4-hour bins, four wider windows, Wilson 95% intervals) and lower/upper bounds across all deaths when unallocated time of injury (the residual chart total minus the six time bins) is assigned outside or inside a window.
- Quantifies unallocated time of injury (7,594 deaths, 12.67%; 95% CI 12.41-12.94), its annual trend, and its variation across event type, industry, occupation and source of injury.
- Audits internal consistency: cross-chart totals, annual industry and occupation chart coverage (including the 2020-2022 drop to about 94% industry coverage), a filtered sex chart, and BLS published annual and event totals.
- Classifies 236 group-window combinations by simultaneous worst-case bounds. Three of eight illustrative groups have lower bounds only marginally above the national upper bound for the same window (margins 0.44, 0.05 and 0.08 percentage points), three exceed the national time-allocated share only in a one-sided comparison, and two cross it.
- The audit assesses availability, internal consistency and the width of unallocated-time bounds. It does not validate the accuracy of recorded clock times and makes no time-specific risk or causal claims.

## Repository layout

- `manuscript/` - `Manuscript_en_v2_1_JOH.md` (main text, 3,988 words), `Appendix_en_v2_1_JOH.md` (Supplementary Tables S1-S6 including S6.1-S6.8), `STROBE_checklist_en_v2_1_JOH.md` (33/34 sub-items reported, 33/33 applicable, 97.1% of all items and 100% of applicable items).
- `figures/` - Figure 1-3 at 600 dpi (PNG and TIFF), source CSV files, caption metadata, plotting and verification scripts.
- `data/` - nine derived CSV panels, `results_stage2.json`, independent verification and reconciliation records, `simultaneous_bounds_classification.json`, `simultaneous_bounds_all236.csv` (236 cells), and `api_cache/` with the cached public WHC responses.
- `scripts/` - stage 1 response capture/validation, stage 2 panel construction, analysis and independent verification, simultaneous bounds computation, JOH v2.1 conversion, appendix and figure generation, number and STROBE verification, Gate A proof builders, and Gate B prompt/vendor runners. API keys are never stored in the repository; vendor runners read them from the local environment or credentials file at runtime.
- `gates/` - Gate A proof PDFs and DOCX for manuscript v2.1 and appendix v2.1, the Gate A page-inspection record, Gate B v1 and v2 review records, prompts and raw responses from three vendors for each round, Gate C and writing-gate logs, number and STROBE verification results, target-journal fit report, innovation assessment, and JOH conversion and STROBE records. Several internal audit records are written in Chinese; the manuscript, appendix, STROBE checklist and all data/scripts are in English.

## Reproducing the checks

Python 3.14 with NumPy and SciPy was used. Scripts are archival copies from the working directory and contain absolute path constants for that directory, so paths may need adjustment before rerunning on another machine. The stage 2 scripts read the cached JSON responses under `data/api_cache/` and write the panels and `results_stage2.json`; stage 3 scripts recompute the simultaneous bounds, appendix and figures and verify every number and figure against the panels.

- Stage 1 validation: `scripts/stage1_blsfw_check.py`, `scripts/build_stage1_validation.py`, `scripts/stage1_blsfw_analysis.py`.
- Stage 2 panels and analysis: `scripts/build_stage2_blsfw_panels.py`, `scripts/analysis_stage2_blsfw.py`, then independent checks `scripts/verify_stage2_blsfw.py` and `scripts/verify_stage2_doc_numbers_blsfw.py`.
- Stage 3: `scripts/compute_simultaneous_bounds.py`, `scripts/make_appendix_v2.py` then `scripts/build_appendix_tables_v2.py`, `scripts/make_figures.py`, `scripts/verify_figures.py`, `scripts/verify_numbers_en_v2_1_JOH.py`, `scripts/verify_strobe_joh_v2_1.py`.
- Current results: 89 stage 2 internal assertions passed, 988 independent stage 2 assertions passed, 155/155 documentation reconciliations passed, 235/235 figure checks passed, 302/302 JOH v2.1 manuscript and appendix number checks passed with 0 unclassified numeric tokens, and 35/35 STROBE checklist assertions passed. Gate A: 23 rendered pages for v2 (17 main plus 6 appendix) were inspected page by page, and v2.1 proof PDFs were rebuilt and the affected page rechecked after a one-word spelling correction. Gate C: FAIL 0, WARN 0. Gate B: v1 had no P0 finding after three vendors; v2 re-review by three vendors including a local Qwen model returned P0_REMAINS: no for all.

## Data provenance and limits

The source data are publicly available aggregate counts from the NIOSH Worker Health Charts fatal-injury chart interface for BLS CFOI data (`https://www.cdc.gov/NIOSH-WHC/chart/bls-fw/injury`), accessed on 27 December 2026. The interface returned data for 2011-2022 only; no 2023 or later data were available. The cache contains no individual-level records. Unallocated time of injury is a chart residual and may reflect true missing time, small-cell suppression or chart construction; the public interface does not distinguish these. Extreme bounds are wide and do not recover the true distribution. The repository's audit records are internal pre-submission evidence, not peer-reviewed outputs; the JOH v2.1 manuscript had not been submitted at the time of this repository snapshot.

## License

Code, derived data and documentation are released under the MIT License (see `LICENSE`). The WHC/CFOI source data remain subject to the terms of the US government and NIOSH/BLS.
