# Time of day of fatal occupational injuries, United States, 2011-2022: a consistency and availability audit of the time-of-injury field in the NIOSH Worker Health Charts

This repository contains the analysis code, cached public data, derived panels, figures, manuscript files and pre-submission audit records for a consistency and availability audit of the public NIOSH Worker Health Charts (WHC) fatal-injury time-of-injury field (`bls-fw`), which republishes US Bureau of Labor Statistics (BLS) Census of Fatal Occupational Injuries (CFOI) aggregate counts.

## What the study does

- Uses 215 cached JSON files collected on 27 December 2026 (116 chart responses plus probe metadata), covering 59,923 fatal occupational injuries in 2011-2022.
- Reports the time-of-day distribution under two denominators: the percentage among time-allocated deaths (six 4-hour bins, four wider windows, Wilson 95% intervals) and lower/upper bounds across all deaths when unallocated time of injury (the residual chart total minus the six time bins) is assigned outside or inside a window.
- Quantifies unallocated time of injury (7,594 deaths, 12.67%; 95% CI 12.41-12.94), its annual trend, and its variation across event type, industry, occupation and source of injury.
- Audits internal consistency: cross-chart totals, annual industry and occupation chart coverage (including the 2020-2022 drop to about 94% industry coverage), a filtered sex chart, and BLS published annual and event totals.
- Classifies 236 group-window combinations by simultaneous worst-case bounds (group lower bound above the national upper bound, or group upper bound below the national lower bound, for the same window), with 9 above, 5 below and 222 indeterminate. Of eight illustrative groups, three remain above the national upper bounds (construction daytime, transportation and warehousing night, accommodation and food services late evening); three exceed the national time-allocated share only in a one-sided comparison (falls, retail trade, violence); two cross it (exposure, healthcare and social assistance night).
- The audit assesses availability, internal consistency and the width of unallocated-time bounds. It does not validate the accuracy of recorded clock times and makes no time-specific risk or causal claims.

## Repository layout

- `manuscript/` - `Manuscript_en_v2_BMCPH.md` (main text, 6,425 words), `Appendix_en_v2_BMCPH.md` (224 lines, Tables A1-A6 including A6.8), `STROBE_checklist_en_v2.md` (33/33 applicable sub-items reported).
- `figures/` - Figure 1-3 at 600 dpi (PNG and TIFF), source CSV files, caption metadata, plotting and verification scripts.
- `data/` - nine derived CSV panels, `results_stage2.json`, independent verification and reconciliation records, `simultaneous_bounds_classification.json`, `simultaneous_bounds_all236.csv` (236 cells), and `api_cache/` with the cached public WHC responses.
- `scripts/` - stage 1 response capture/validation, stage 2 panel construction, analysis and independent verification, simultaneous bounds computation, appendix and figure generation, and text/number/figure verification scripts.
- `gates/` - proof PDFs, page-by-page visual check record, adversarial review records (v1 and v2; three vendors including a new vendor in v2) and raw vendor responses, mechanical check record, writing-gate record, number reconciliation results, target-journal fit report, innovation assessment, self-citation verification and submission handoff records. Several internal audit records are written in Chinese; the manuscript, appendix, STROBE checklist and all data/scripts are in English.

## Reproducing the checks

Python 3.14 with NumPy and SciPy was used. The stage 2 scripts read the cached JSON responses under `data/api_cache/` and write the panels and `results_stage2.json`; stage 3 scripts recompute the simultaneous bounds, appendix and figures and verify every number and figure against the panels.

- Stage 1 validation: `scripts/stage1_blsfw_check.py`, `scripts/build_stage1_validation.py`, `scripts/stage1_blsfw_analysis.py`.
- Stage 2 panels and analysis: `scripts/build_stage2_blsfw_panels.py`, `scripts/analysis_stage2_blsfw.py`, then independent checks `scripts/verify_stage2_blsfw.py` and `scripts/verify_stage2_doc_numbers_blsfw.py`.
- Stage 3: `scripts/compute_simultaneous_bounds.py`, `scripts/make_appendix_v2.py` then `scripts/build_appendix_tables_v2.py`, `scripts/make_figures.py`, `scripts/verify_figures.py`, `scripts/verify_numbers_en_v2.py`.
- Current results: 89 stage 2 internal assertions passed, 988 independent stage 2 assertions passed, 155/155 documentation reconciliations passed, 235/235 figure checks passed, 301/301 manuscript and appendix number checks passed with 0 unclassified numeric tokens. Gate A: 23 rendered pages (17 main + 6 appendix) inspected page by page. Gate C: FAIL 0, WARN 0. Gate B: v1 had one blocking finding (simultaneous bounds); v2 re-review by three vendors (including a new vendor) returned P0_REMAINS: no for all, and a final confirmation by two vendors returned P0 none and P1 none.

## Data provenance and limits

The source data are publicly available aggregate counts from the NIOSH Worker Health Charts fatal-injury chart interface for BLS CFOI data (`https://www.cdc.gov/NIOSH-WHC/chart/bls-fw/injury`), accessed on 27 December 2026. The interface returned data for 2011-2022 only; no 2023 or later data were available. The cache contains no individual-level records. Unallocated time of injury is a chart residual and may reflect true missing time, small-cell suppression or chart construction; the public interface does not distinguish these. Extreme bounds are wide and do not recover the true distribution. The repository's audit records are internal pre-submission evidence, not peer-reviewed outputs; the manuscript has not been submitted at the time of this repository snapshot.

## License

Code, derived data and documentation are released under the MIT License (see `LICENSE`). The WHC/CFOI source data remain subject to the terms of the US government and NIOSH/BLS.
