# -*- coding: utf-8 -*-
"""Launch Gate B v2 JOH re-review calls in parallel: DeepSeek v4 Pro (adversarial
re-review), Zhipu glm-4-flash (verification re-review), Qwen3.8-27B via SiliconFlow
(new vendor, independent adversarial)."""
import subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业伤害时点")
RUN = HERE.parent / "stage3" / "run_gateB_vendor.py"
PROMPTS = HERE / "gateB_joh_v2"
SPECS = [
    ("deepseek", "deepseek", "deepseek-v4-pro", "gateB_en_v2_JOH_prompt_deepseek.txt", "gateB_en_v2_JOH_deepseek_raw.json", 32000, 1800),
    ("zhipu", "zhipu", "glm-4-flash", "gateB_en_v2_JOH_prompt_zhipu.txt", "gateB_en_v2_JOH_zhipu_raw.json", 8000, 600),
    ("qwen", "siliconflow", "Qwen/Qwen3.8-27B", "gateB_en_v2_JOH_prompt_qwen.txt", "gateB_en_v2_JOH_qwen_raw.json", 16000, 1800),
]
procs = []
for key, prov, model, pf, out, mt, to in SPECS:
    log = open(STAGE3 / ("gateB_en_v2_JOH_%s_run.log" % key), "w", encoding="utf-8")
    err = open(STAGE3 / ("gateB_en_v2_JOH_%s_run.log.err" % key), "w", encoding="utf-8")
    p = subprocess.Popen([sys.executable, str(RUN), prov, model, str(PROMPTS / pf), str(STAGE3 / out), str(mt), str(to), "0.2"], stdout=log, stderr=err, cwd=str(STAGE3))
    procs.append((key, p, log, err))
    print("started", key, prov, model, flush=True)
for key, p, log, err in procs:
    rc = p.wait(); log.close(); err.close(); print("done", key, "rc", rc, flush=True)
