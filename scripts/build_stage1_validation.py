# -*- coding: utf-8 -*-
"""生成阶段 1 文献与外部验证记录 stage1_blsfw_validation.json（含文件哈希清单）。"""
import json, os, sys, hashlib
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
OUTDIR = os.path.join(BASE, "阶段1-B-职业伤害时点")
check = json.load(open(os.path.join(OUTDIR, "stage1_blsfw_check.json"), encoding="utf-8"))
analysis = json.load(open(os.path.join(OUTDIR, "stage1_blsfw_analysis.json"), encoding="utf-8"))

refs = [
    {"doi": "10.1080/02678379508256550", "citation": "Williamson AM, Feyer AM. Causes of accidents and the time of day. Work & Stress. 1995. doi:10.1080/02678379508256550", "verify": "VERIFIED"},
    {"doi": "10.1111/j.1467-842x.2007.tb00896.x", "citation": "Backkonsnala LA. Occupational injuries by hour of day and day of week. Australian and New Zealand Journal of Public Health. 2007. doi:10.1111/j.1467-842x.2007.tb00896.x", "verify": "VERIFIED"},
    {"doi": "10.1016/0376-6349(79)90006-3", "citation": "Mason K. Accident patterns by time-of-day and day-of-week of injury occurrence. Journal of Occupational Accidents. 1979. doi:10.1016/0376-6349(79)90006-3", "verify": "VERIFIED"},
    {"doi": "10.47310/iarjel.2021.v02i01.004", "citation": "Mailutha T, Nadoboi M. Variation of Occupational Accidents with Time of Day and Worker Fatigue in Kenya. International Academic Journal of Education and Literature. 2021. doi:10.47310/iarjel.2021.v02i01.004", "verify": "CHECK then corrected", "note": "reference_verify flagged first-author form Mailutha JT vs record T. Mailutha, corrected to Mailutha T, Nadoboi M"},
    {"doi": "10.3389/fpubh.2024.1369948", "citation": "Allman M, Dudakova Z, Jankovsky M. Occupational accidents in Slovak Military Forests and Estates: incidence, timing, and trends over 10 years. Frontiers in Public Health. 2024. doi:10.3389/fpubh.2024.1369948", "verify": "VERIFIED"},
    {"doi": "10.5271/sjweh.3292", "citation": "Arlinghaus A, Lombardi DA, Courtney TK, Christiani DC, Folkard S, Perry MJ. The effect of rest breaks on time to injury - a study on work-related ladder-fall injuries in the United States. Scandinavian Journal of Work, Environment & Health. 2012. doi:10.5271/sjweh.3292", "verify": "VERIFIED"},
    {"doi": "10.1016/j.amepre.2024.11.015", "citation": "Tiesman HM, Hendricks SA. Suicides and overdoses at work: Census of Fatal Occupational Injuries, 2011-2022. American Journal of Preventive Medicine. 2025 (online 2024). doi:10.1016/j.amepre.2024.11.015", "verify": "VERIFIED"},
    {"doi": "10.1002/ajim.23687", "citation": "Hendricks KJ, Hendricks SA, Marsh SM. Workplace injury and death: a national overview of changing trends by sex, United States 1998-2022. American Journal of Industrial Medicine. 2024. doi:10.1002/ajim.23687", "verify": "VERIFIED"},
    {"doi": "10.1080/15459624.2024.2302470", "citation": "Dang G, Marsh SM, Victoroff TM, et al. Descriptive summary of fatal work-related injuries, Western States, 2011-2017. Journal of Occupational and Environmental Hygiene. 2024. doi:10.1080/15459624.2024.2302470", "verify": "VERIFIED"},
    {"doi": "10.2486/indhealth.sw-6", "citation": "Wong IS, Popkin S, Folkard S. Working Time Society consensus statements: a multi-level approach to managing occupational sleep-related fatigue. Industrial Health. 2019. doi:10.2486/indhealth.sw-6", "verify": "VERIFIED"},
    {"doi": "10.1002/ajim.22381", "citation": "Gubernot DM, Anderson GB, Hunting KL. Characterizing occupational heat-related mortality in the United States, 2000-2010: an analysis using the Census of Fatal Occupational Injuries database. American Journal of Industrial Medicine. 2015. doi:10.1002/ajim.22381", "verify": "VERIFIED"},
    {"doi": "10.1002/ajim.23186", "citation": "De S, Almberg KS, Cohen RA, Friedman LS. Injuries during the first hour at work in the U.S. mining industry. American Journal of Industrial Medicine. 2020. doi:10.1002/ajim.23186", "verify": "VERIFIED"},
    {"doi": "10.1002/ajim.20863", "citation": "Tiesman HM, Hendricks SA, Bell JL, Amandus HA. Eleven years of occupational mortality in law enforcement: the Census of Fatal Occupational Injuries, 1992-2002. American Journal of Industrial Medicine. 2010. doi:10.1002/ajim.20863", "verify": "VERIFIED"},
    {"doi": "10.21916/mlr.2013.36", "citation": "Pegula S. An analysis of fatal occupational injuries at road construction sites, 2003-2010. Monthly Labor Review. 2013. doi:10.21916/mlr.2013.36", "verify": "VERIFIED"},
    {"doi": "10.1037/e609082007-001", "citation": "Fatal Occupational Injuries - United States, 2005. 2007. doi:10.1037/e609082007-001", "verify": "VERIFIED", "note": "Crossref record is a PsycEXTRA Dataset record, excluded from key reference list and not cited in brief/assessment"},
]

queries = [
    "fatal occupational injuries time of day hour distribution",
    "Census of Fatal Occupational Injuries time of incident analysis",
    "time of day fatal workplace injuries construction industry",
    "circadian variation occupational accidents time of day night shift",
    "fatal occupational injuries hour of day industry occupation United States",
    "temporal distribution fatal occupational injuries United States time of day",
    "work-related fatalities time of day shift night work",
    "fatal occupational injuries United States 2011 2022 trends industry event",
    "BLS Census of Fatal Occupational Injuries hours worked time of injury recording completeness",
    "occupational accidents time of day Williamson Feyer shift timing",
    "time of injury work-related emergency department hour of day distribution",
    "fatal falls occupational time of day hour distribution worker",
    "construction worker fatalities time of day 10 a.m. 3 p.m. half occurred",
    "fatal occupational injuries time of day construction falls CPWR",
    "fatal occupational injuries night shift time of day United States 2015 2024",
    "occupational injury surveillance data quality missing time of incident completeness",
]

files = ["stage1_blsfw_check.json", "stage1_blsfw_analysis.json", "blsfw_time_bins.csv", "blsfw_annual_series.csv",
         "blsfw_event_time.csv", "blsfw_industry_time.csv", "blsfw_occupation_time.csv", "blsfw_source_time.csv",
         "2026-12-27-职业伤害时点-阶段1正式查新与可行性简报.md", "创新性评估.md"]
manifest = []
for f in files:
    p = os.path.join(OUTDIR, f)
    b = open(p, "rb").read()
    manifest.append({"file": f, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()})

out = {
    "generated": "2026-12-27",
    "lane": "论文流水线 B 车道",
    "task": "B-16 / round-019 候选 2 阶段 1 文献与外部验证记录",
    "reference_verify": {
        "submitted": 15, "verified": 14, "check": 1, "not_found": 0,
        "check_detail": "Mailutha 2021 first-author form Mailutha JT vs Crossref record T. Mailutha, corrected to Mailutha T, Nadoboi M",
        "references": refs,
    },
    "retraction_check": {
        "retraction_watch_dois": 14, "changed": 0, "initially_unclassified": 3,
        "unclassified_resolved_by_retraction_check": {
            "10.47310/iarjel.2021.v02i01.004": "clear",
            "10.1111/j.1467-842x.2007.tb00896.x": "clear",
            "10.21916/mlr.2013.36": "clear",
        },
        "warning": "clear means Crossref has no registered update notice, not proof of validity",
    },
    "search_log": {
        "paper_search_effective_queries": queries,
        "paper_search_effective_groups": len(queries),
        "failed_tool_queries": 1,
        "google_scholar": [
            "\"fatal occupational injuries\" \"time of day\" United States CFOI (max 15, year_from 2010)",
            "\"time of incident\" \"Census of Fatal Occupational Injuries\" missing OR distribution OR hour (max 15)",
        ],
        "google_scholar_credits_used": 4,
        "cnki_queries": [{"query": "职业伤害 发生时间 时段 分布 工作相关", "results": 0}],
    },
    "search_gaps": [
        "Semantic Scholar rate limited in several paper_search calls",
        "OpenAlex failed once in the last quality query",
        "Crossref rate limited in one query",
        "Scopus, Web of Science and Embase not searched",
        "CNKI single query returned 0 results",
        "Backkonsnala 2007 and Mason 1979 full texts and abstracts not obtained from indexes",
        "Most references read at abstract level only, except CPWR PDF and BLS news release full text",
    ],
    "external_anchors": {
        "bls_annual_totals_match": check["external_validation"]["bls_annual_totals"]["annual_match_all"],
        "bls_annual_pairs": check["external_validation"]["bls_annual_totals"]["pairs"],
        "bls_event_anchor_years_match": ["2016", "2017", "2020", "2021", "2022"],
        "cpwr_bulletin": check["external_validation"]["cpwr_2024_data_bulletin"],
    },
    "key_results_from_check": {
        "total_2011_2022": check["totals"]["total_2011_2022"],
        "time_known": check["totals"]["time_known"],
        "time_missing": check["totals"]["time_missing"],
        "missing_pct": check["totals"]["time_missing_pct"],
        "checks_passed": sum(1 for c in check["consistency_checks"] if c["pass"]),
        "checks_total": len(check["consistency_checks"]),
    },
    "file_manifest": manifest,
}
vp = os.path.join(OUTDIR, "stage1_blsfw_validation.json")
open(vp, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
print("wrote", vp, os.path.getsize(vp), "bytes")
for m in manifest:
    print(m["file"], m["bytes"], m["sha256"])
