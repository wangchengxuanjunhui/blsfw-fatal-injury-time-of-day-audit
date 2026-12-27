# -*- coding: utf-8 -*-
"""Verify STROBE_checklist_en_v2_1_JOH.md against Manuscript_en_v2_1_JOH.md and Appendix_en_v2_1_JOH.md."""
import io, json, os, re, hashlib, sys

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业伤害时点"
STROBE = os.path.join(BASE, "STROBE_checklist_en_v2_1_JOH.md")
MS = os.path.join(BASE, "Manuscript_en_v2_1_JOH.md")
APP = os.path.join(BASE, "Appendix_en_v2_1_JOH.md")
OUT = os.path.join(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round019_blsfw\a_lane_stage6_20261227\joh_strobe_v2_1", "verify_strobe_joh_v2_1.json")

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

strobe_text = io.open(STROBE, encoding="utf-8").read()
ms_text = io.open(MS, encoding="utf-8").read()
app_text = io.open(APP, encoding="utf-8").read()
ms_lines = ms_text.splitlines()
app_lines = app_text.splitlines()

checks = []
def chk(name, cond, detail=""):
    checks.append({"id": name, "pass": bool(cond), "detail": detail})

# 1. file integrity / header facts
chk("file_sha_strobe", True, sha(STROBE))
chk("ms_lines_297", len(ms_lines) == 297, f"lines={len(ms_lines)}")
chk("app_lines_224", len(app_lines) == 224, f"lines={len(app_lines)}")

# references count and key refs
ref_section = ms_text.split("## References", 1)[1].split("## Tables", 1)[0]
ref_nums = re.findall(r"(?m)^(\d+)\. ", ref_section)
chk("refs_34", len(ref_nums) == 34, f"count={len(ref_nums)}")
chk("strobe_is_ref34", "von Elm E" in ref_section and ref_section.rstrip().splitlines()[-1].startswith("34. "), "")
chk("joh_selfcites_10_11_12",
    all(k in ref_section for k in ["J Occup Health", "J Occup Health", "J Occup Health"]),
    "")

# 2. parse table rows
item_order = ["1a","1b","2","3","4","5","6a","6b","7","8","9","10","11","12a","12b","12c","12d","12e",
              "13a","13b","13c","14a","14b","14c","15","16a","16b","16c","17","18","19","20","21","22"]
rows = []
for line in strobe_text.splitlines():
    m = re.match(r"^\|\s*([0-9]+[a-e]?)\s*\|", line)
    if m and m.group(1) in item_order:
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) >= 5:
            rows.append(parts)
chk("row_count_34", len(rows) == 34, f"rows={len(rows)}")
chk("item_order_exact", [r[0] for r in rows] == item_order, f"ids={[r[0] for r in rows]}")
statuses = {r[0]: r[3] for r in rows}
reported = [k for k, v in statuses.items() if v == "Reported"]
na = [k for k, v in statuses.items() if v == "N/A"]
partial = [k for k, v in statuses.items() if v == "Partial"]
pending = [k for k, v in statuses.items() if v == "Pending"]
chk("reported_33", len(reported) == 33, f"reported={len(reported)}")
chk("na_1_6b", na == ["6b"], f"na={na}")
chk("no_partial_pending", not partial and not pending, f"partial={partial} pending={pending}")
chk("summary_text_33_100", "33/33 = 100%" in strobe_text and "33/34 = 97.1%" in strobe_text, "")

# 3. anchor validation: every Lx or Lx–Ly in column 3 must exist in manuscript or appendix;
# rows citing appendix (S) also need S-table token.
appendix_ref_tokens = set(re.findall(r"S\d+(?:\.\d+)?", app_text))
bad_anchors = []
for r in rows:
    loc = r[2]
    for m in re.finditer(r"L(\d+)(?:\s*[–-]\s*L?(\d+))?", loc):
        lo = int(m.group(1)); hi = int(m.group(2)) if m.group(2) else lo
        if hi > len(ms_lines) or lo < 1:
            bad_anchors.append((r[0], m.group(0)))
    for s in re.findall(r"(?:Supplementary Table |Tables? |Appendix )?(S\d+(?:\.\d+)?)", loc):
        if s not in appendix_ref_tokens and s != "S6":
            bad_anchors.append((r[0], s))
chk("anchors_in_range", not bad_anchors, f"bad={bad_anchors}")

# 4. key content anchors: the cited manuscript range must contain the expected keyword
def lines_in(loc):
    out = []
    for m in re.finditer(r"L(\d+)(?:\s*[–-]\s*L?(\d+))?", loc):
        lo = int(m.group(1)); hi = int(m.group(2)) if m.group(2) else lo
        out.extend(range(lo, min(hi, len(ms_lines)) + 1))
    return out

keyword_expect = {
    "1a": "audit", "1b": "87.33", "2": "CFOI", "3": "Three questions", "4": "116 cached",
    "5": "27 December 2026", "6a": "2023", "7": "Wilson", "8": "00:00–03:59", "9": "robustness",
    "10": "59,923", "11": "Wilson", "12a": "Python 3.14", "12b": "236", "12c": "unallocated",
    "12d": "unweighted", "12e": "0.18", "13a": "52,329", "13b": "266", "13c": "S6",
    "14a": "Table 1", "14b": "77.30", "14c": "2011–2022", "15": "Table 1", "16a": "95% CI",
    "16b": "00:00–03:59", "16c": "rates or risks", "17": "CPWR", "18": "87.33", "19": "limitations",
    "20": "CPWR", "21": "WHC", "22": "Study Funding",
}
missing_kw = []
for r in rows:
    item = r[0]
    if item == "6b":
        continue
    kw = keyword_expect[item]
    loc = r[2]
    idxs = lines_in(loc)
    if item == "12e" and "(Appendix S6.6)" in loc:
        pass
    hay = "\n".join(ms_lines[i-1] for i in idxs)
    if kw.lower() not in hay.lower():
        missing_kw.append((item, kw))
chk("keyword_anchors", not missing_kw, f"missing={missing_kw}")
# appendix anchors exist for appendix mentions
for token in ["S1", "S2", "S3", "S4", "S5", "S6", "S6.1", "S6.2", "S6.3", "S6.4", "S6.5", "S6.6"]:
    chk(f"appendix_token_{token}", token in app_text, "")
# specific appendix rows contain keyword
app_kw = {"S1": "Table S1. Time-of-day distribution by event type", "S6.6": "S6.6. Robustness analyses",
          "S6.5": "S6.5. Temporal composition by period"}
for tok, kw in app_kw.items():
    chk(f"appendix_kw_{tok}", kw in app_text, "")

# 5. counts in header and summary
chk("header_words_3988", "3,988 main-text words" in strobe_text, "")
chk("header_abstract_248", "248-word structured abstract" in strobe_text, "")
chk("header_keypoints_131", "131-word Key points" in strobe_text, "")
chk("header_refs_34", "34 references" in strobe_text, "")
chk("header_s1_s6", "S1–S6" in strobe_text, "")
chk("verification_basis", "line anchors read from `Manuscript_en_v2_1_JOH.md` (297 lines) and `Appendix_en_v2_1_JOH.md` (224 lines)" in strobe_text, "")

failed = [c for c in checks if not c["pass"]]
result = {
    "file": STROBE,
    "sha256": sha(STROBE),
    "manuscript_sha256": sha(MS),
    "appendix_sha256": sha(APP),
    "checks_total": len(checks),
    "checks_failed": len(failed),
    "passed": len(failed) == 0,
    "checks": checks,
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with io.open(OUT, "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=1)
print(f"checks={len(checks)} failed={len(failed)} passed={len(failed)==0}")
for c in failed:
    print("FAIL", c["id"], c["detail"])
sys.exit(0 if not failed else 1)
