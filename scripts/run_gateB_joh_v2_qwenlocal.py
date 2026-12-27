# -*- coding: utf-8 -*-
"""Condensed Gate B v2 JOH prompt for local Qwen 2.5 7B (new vendor, Alibaba) via Ollama."""
import json
import time
import urllib.request
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业伤害时点")
OUT = STAGE3 / "gateB_en_v2_JOH_qwenlocal_raw.json"
TEXT = STAGE3 / "gateB_en_v2_JOH_qwenlocal_text.txt"

PROMPT = """You are a peer reviewer conducting a Gate B adversarial review for the Journal of \
Occupational Health (JOH; Oxford University Press for the Japan Society for Occupational Health; \
SCIE; JCR Q2; Medicine Zone 4; IF 2.8; APC USD 1,250). JOH covers occupational health and \
large-scale epidemiological studies. Original Article limits: main text <=4,000 words; structured \
abstract <=250 words with Objectives/Methods/Results/Conclusions; 3-6 keywords; Key points in \
three prescribed headings, 3-5 sentences, <=250 words; Introduction/Methods/Results/Discussion, \
AMA style, US spelling; at least 3 JOH self-citations; 3 tables and 3 figures. The manuscript is \
a retrospective consistency and availability audit of the public NIOSH Worker Health Charts \
(WHC) time-of-injury field (BLS CFOI, United States, 2011-2022). Be concrete, terse and \
evidence-grounded; do not invent literature, numbers or opinions. Respond in English.

MANUSCRIPT SUMMARY (v2):
Title: Time of day of fatal occupational injuries in the United States, 2011-2022: a consistency \
and availability audit of the time-of-injury field in the NIOSH Worker Health Charts.
Data: 116 cached public WHC bls-fw JSON responses (375,484 bytes), 2011-2022, 59,923 fatal \
occupational injuries. Time is six 4-hour bins; total minus bin sum is called unallocated time \
of injury (could reflect true missingness, small-cell suppression or chart construction). Main \
results: 52,329 (87.33%) time-allocated, 7,594 (12.67%) unallocated. 08:00-15:59 holds 29,697 \
(56.75% of allocated; 49.56% of all; extreme upper bound 62.23%). Heterogeneity across event, \
industry, occupation, source: chi-square p<0.001, Cramer's V 0.1072-0.1475. Unallocated share \
4.38% (transportation) to 77.30% (overexertion; only 32 allocated deaths); annual share 8.25% \
in 2011 to 15.86% in 2021, slope +0.5765 points/year, explicitly described as unweighted \
descriptive OLS with independence/heteroskedasticity/autocorrelation and 2011-2012 level-shift \
caveats. Eight illustrative groups: under unadjusted simultaneous worst-case bounds, 3 of 8 \
had lower bounds only marginally above the national upper bound (construction daytime 62.67 vs \
62.23; transportation/warehousing night 28.68 vs 28.63; accommodation/food late evening 20.27 \
vs 20.19; margins 0.44/0.05/0.08 pp), 3 exceeded the national allocated share only under a \
one-sided comparison (falls, retail, violence), 2 crossed it (exposure, health care night). \
Across 236 group-window cells: 9 above, 5 below, 222 indeterminate under simultaneous bounds. \
2011-2019 vs 2020-2022 composition p=0.191, with a caveat that the comparison covers \
chart-represented deaths only and cannot exclude selective omission. 2020-2022 industry \
coverage 94.42/94.18/94.24% (gaps 266/302/316), occupation 98.64/98.63/98.80%; event-filter \
time chart has 253 fewer allocated deaths than national time chart; filtered sex chart lower in \
8/20 industries, 10/23 occupations, 6/9 sources and empty mining in 2020 and 2022. BLS annual \
totals 12/12 and event totals 30/30 match, explicitly aggregate totals only, not validation of \
time allocation. Group-level shares are stated to be chart-conditional, not national \
missingness estimates. Limitations: no person-time denominator, six 4-hour bins, no validation \
of recorded clock times, residual may mix missingness/suppression, interface ends 2022. The \
audit steps are stated to be portable to other occupational injury dashboards, with WHC gaps \
named as WHC-specific. Main text 3,991 words, abstract 248 words, US spelling.

Answer ALL FOUR questions under headings Q1-Q4:
Q1. One-sentence contribution.
Q2. How much better than the dumbest reasonable benchmark (raw known-time distribution without \
missingness/coverage audit), and does the main table give the comparison? Is the contribution \
substantive or only a data-quality checklist?
Q3. Does conclusion strength exceed evidence? Name sentences if yes.
Q4. Would the Journal of Occupational Health accept this kind of paper? Give clear fit / \
borderline / not fit.
Then list issues as P0 (must fix before submission), P1 (major), P2 (minor); say "P0: none" if \
none. Give overall recommendation Accept / Minor revision / Major revision / Reject. End with a \
line exactly "P0_REMAINS: yes" or "P0_REMAINS: no".
"""


def main():
    body = {"model": "qwen2.5:7b", "prompt": PROMPT, "stream": False,
            "options": {"temperature": 0.2, "num_predict": 2500, "num_ctx": 8192}}
    req = urllib.request.Request("http://localhost:11434/api/generate",
                                 data=json.dumps(body).encode("utf-8"),
                                 headers={"Content-Type": "application/json"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            d = json.load(r)
        res = {"provider": "ollama-local", "model": "qwen2.5:7b", "ok": True,
               "elapsed_sec": round(time.time() - t0, 1), "prompt_chars": len(PROMPT),
               "finish_reason": d.get("done_reason"), "text": d.get("response", ""),
               "eval_count": d.get("eval_count")}
        OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        TEXT.write_text(res["text"], encoding="utf-8")
        print("OK qwen local chars", len(res["text"]), "elapsed", res["elapsed_sec"])
    except Exception as e:
        res = {"provider": "ollama-local", "model": "qwen2.5:7b", "ok": False,
               "elapsed_sec": round(time.time() - t0, 1), "error": repr(e)[:500]}
        OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        print("FAIL", res)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
