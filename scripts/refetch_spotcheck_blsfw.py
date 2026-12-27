# -*- coding: utf-8 -*-
"""Stage 2 spot re-fetch check for two cached NIOSH WHC queries."""
import datetime
import hashlib
import json
import os
import sys
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
CACHE = os.path.join(ROOT, "论文流水线", "_src", "round019_blsfw", "_cache", "api")
OUT = os.path.join(ROOT, "论文流水线", "阶段2-B-职业伤害时点", "refetch_spotcheck.json")
ENDPOINT = "https://wwwn.cdc.gov/NIOSH-WHC/chart/bls-fw/injury?"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126 Safari/537.36"}

TARGETS = [
    ("time_all", "T=I&V=C&D=RANGE&Y1=2011&Y2=2022&S=N00", "time_all.json"),
    ("time_2022", "T=I&V=C&D=RANGE&Y1=2022&Y2=2022&S=N00", "time_2022.json"),
]


def counts(data):
    out = {}
    for x in data.get("Series", []):
        try:
            out[str(x.get("Id"))] = int(round(float(x.get("Value") or 0)))
        except (TypeError, ValueError):
            out[str(x.get("Id"))] = 0
    return out


result = {
    "generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "task": "B-17 stage 2 spot re-fetch",
    "checks": [],
    "all_passed": False,
}
all_ok = True
for name, params, cache_name in TARGETS:
    url = ENDPOINT + params + "&DLF=data.json&chk_codes=False"
    cache_raw = open(os.path.join(CACHE, cache_name), "rb").read()
    cache_data = json.loads(cache_raw.decode("utf-8-sig"))
    cache_counts = counts(cache_data)
    entry = {
        "name": name, "url": url, "cache_file": cache_name,
        "cache_bytes": len(cache_raw), "cache_sha256": hashlib.sha256(cache_raw).hexdigest(),
    }
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read()
            entry["http_status"] = int(resp.status)
        data = json.loads(raw.decode("utf-8-sig"))
        live_counts = counts(data)
        entry.update({
            "ok": True, "live_bytes": len(raw),
            "live_sha256": hashlib.sha256(raw).hexdigest(),
            "bytes_identical": raw == cache_raw,
            "counts_identical": live_counts == cache_counts,
            "cache_counts": cache_counts,
            "live_counts": live_counts,
        })
        if not entry["counts_identical"]:
            all_ok = False
    except Exception as exc:  # network failures are recorded, not hidden
        entry.update({"ok": False, "error": repr(exc)})
        all_ok = False
    result["checks"].append(entry)
    print(name, entry.get("ok"), entry.get("http_status"), entry.get("counts_identical"), entry.get("error", ""))

result["all_passed"] = all_ok
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=1)
print("wrote", OUT, "all_passed", all_ok)
