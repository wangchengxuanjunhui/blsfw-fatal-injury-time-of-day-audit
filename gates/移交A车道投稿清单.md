# 移交 A 车道投稿清单 · 阶段3-B-职业伤害时点（BMCPH）

> 日期：2026-12-27 ｜ 任务：B-18 ｜ 阶段 3 状态：**就绪，移交 A 车道投稿** ｜ 本清单由 B 车道编写，A 车道接手后执行投稿与后处理。
> 边界：B 车道未投稿，未改 `_ops/submission-locks.json`、`投稿台账.md`、`论文流水线/PROGRESS.md`、`PENDING.md`、看板 `board.md` 与任何 A 车道目录。

## 一、投稿目标与优先级

- 首选：**BMC Public Health**（BMC / Springer Nature，ISSN 1471-2458，开放获取）。SCIE 收录（期刊登记表 2026-12-24，官网 2026-12-27 503 未直读），新锐 2026 医学 2 区，JCR 分区待核，非 Top。IF 4.4（2026）。接受率约 50%，LetPub 用户周期约 1.0 个月（二手）。APC 3,150 EUR / 3,450 USD / 2,690 GBP（DOAJ 2026-12-27，约 ¥2.29 万至 ¥2.35 万）。
- 备选：Journal of Occupational Health（OUP，SCIE，JCR Q2 2025 二手，医学 4 区 2026，IF 2.8 二手，APC 1,250 USD DOAJ 2026-12-27，接受率与周期待核）。
- 保底：Annals of Work Exposures and Health（OUP/BOHS，SCIE，JCR Q2 末，IF 2.1（2025），订阅制无 APC，scope 以暴露评估为主，接受率与周期待核）。
- 高契合备选不入三档：Occupational and Environmental Medicine（BMJ，SCIE，IF 3.1 检索快照，2025 接受率 13%，订阅路线无费用，OA 3,760 GBP）。
- 已排除：JOMT（B-15 候选占用）。AJIM、Industrial Health、Safety Science、Journal of Safety Research、IAOEH、Injury Prevention、Traffic Injury Prevention、PLOS ONE、Scientific Reports 均有在投锁（2026-12-27 09:28 快照）。中文核心均有在投锁。
- 投稿前须用官网最新页面复核目标刊 Aims & Scope 与指南（BMC 站 2026-12-27 直连 503）。若 BMC Public Health 被拒，转投备选前须按 `质量标准.md` 第六节先定刊再按新刊标准实质升级，不原稿照投。

## 二、待提交文件清单（全部位于 `论文流水线/阶段3-B-职业伤害时点/`）

| 类别 | 文件 | 说明 |
|---|---|---|
| 主稿 | `Manuscript_en_v2_BMCPH.md`（292 行，64,717 字节，主文 6,425 词，摘要 350 词，6 关键词，31 条参考文献） | 英文稿，BMC Public Health Research article 结构，Declarations 齐备，AI 使用已披露 |
| 附录 | `Appendix_en_v2_BMCPH.md`（224 行，20,438 字节，Tables A1–A6 含 A6.1–A6.8） | Additional file 1 |
| 报告清单 | `STROBE_checklist_en_v2.md`（33/33 适用子项 Reported，100%） | Additional file 2，投稿系统按 STROBE 上传 |
| 分类表 | `simultaneous_bounds_all236.csv`（236 行，26,709 字节） | Additional file 3，全部 236 组窗同时性分类 |
| 图件 | `figures/Figure1.png`、`Figure1.tif`、`Figure2.png`、`Figure2.tif`、`Figure3.png`、`Figure3.tif`（均 600 dpi） | 3 图，TIFF 用于投稿，PNG 用于校样 |
| 图源数据 | `figures/Figure1_source.csv`、`Figure2_source.csv`、`Figure3_source.csv`、`figure_sources.json`、`verify_figures.json` | 图源登记与核验，可随仓库 |
| 数字对账 | `verify_numbers_en_v2.py`、`verify_numbers_en_v2_result.json`（301 项 0 失败）、`Numbers_traceability.md`、`simultaneous_bounds_classification.json` | 证据，不随投稿上传但进仓库 |
| 门 A | `GateA_proof_Manuscript_en_v2_BMCPH.pdf`（17 页）、`GateA_proof_Appendix_en_v2_BMCPH.pdf`（6 页）、`门A_逐页目检记录_en_v2_BMCPH.md` | 23 页逐页目检 |
| 门 B | `对抗自审_en_v1_BMCPH.md`、`对抗自审_en_v2_BMCPH.md` 与各厂商原始 JSON/文本 | 至少 3 家不同厂商，v2 复评含新厂商，P0 清零记录见 v2 文件 |
| 门 C | `门C_机械检查记录_en_v2_BMCPH.md` | FAIL 0 / WARN 0 |
| 写作门 | `writing_gate_记录_en_v2_BMCPH.md` | 判定与 AI 率见记录 |
| 质量门 | `Quality_gate_report.md` | paper_quality_gate 100/100 PASS |
| 选刊与自引 | `目标刊推荐.md`、`本刊自引检索与核验_BMCPH.md`、`本刊自引核验.json`、`参考文献核验_en_v1.json` | scope 五维对照、7 条本刊自引、31 条文献核验 |
| 公开仓库 | `public_repo_readback.json` 与 `https://github.com/wangchengxuanjunhui/blsfw-fatal-injury-time-of-day-audit` | 匿名回读 SHA-256 一致 |
| 检查记录 | `投稿前检查记录_BMCPH.md` | scope 原文对应、格式硬项、未决项 |
| 质量证据 | `创新性评估.md`、`_cache/journal_scan_20261227.json` | 创新性 34/40、锁与 DOAJ 快照 |

## 三、A 车道接手后必做

1. 复核锁与台账：读取 `_ops/submission-locks.json`（确认 BMC Public Health 仍 0 锁）、`投稿台账.md`（无同名或同稿记录）、`_ops/policies/one-submission.md`。投稿拿到稿号后立刻 `python _ops/scripts/submission_lock.py add --kind journal --title "..." --outlet "BMC Public Health" --ref <稿号> --file <稿件>` 并记投稿台账。
2. 用官网最新页面复核：Aims & Scope、Research article 指南、APC 页、投稿系统要求（摘要 ≤350、Declarations 项、STROBE 上传、Additional file 上传）。BMC 站 2026-12-27 直连 503，本稿按通用 Research article 与 STROBE 模板写作。
3. APC 确认：3,450 USD（或等值 EUR/GBP）约 ¥2.31 万，超过 5,000 元，按规则须发确认单并取得作者确认或确认机构转换协议后再投稿。
4. 制作投稿包与 Cover Letter：Cover Letter 须写明 scope 契合点（Occupational health、Injury and violence prevention、Biostatistics and methods）、核心贡献（同时性最坏界与 2020–2022 覆盖缺口）、数据与代码公开仓库、公开聚合数据伦理豁免、无基金无利益冲突、单一作者。作者块用 Chengxuan Wang 单一作者，通讯邮箱 16263597@cumt.edu.cn，ORCID 0009-0002-9609-2968。
5. 上传顺序建议：Cover Letter → Manuscript → Figures（TIFF）→ Additional file 1（Appendix）→ Additional file 2（STROBE）→ Additional file 3（236-cell CSV）→ 作者/声明/ORCID/数据可用性。在投稿系统核对审稿人回避与 APC 选项。
6. 提交后：上锁、记投稿台账、更新 PROGRESS.md、同步看板 T-0086，并按 `00_运行手册.md` 邮箱值守规则跟踪决定。
7. 若编辑部指出格式问题（如主文长度、图注、声明措辞），按期刊原话修改同一稿件并重过门 A 与数字对账，不新增版本号文件，历史版本留 `_src`。

## 四、门禁完成状态（B 车道已跑）

- 创新性：`创新性评估.md` 实质自评 34/40（门槛 34）。
- 阶段 2：主分析 89 项、独立复核 988 项、文档对账 155/155 全部 0 失败。
- 阶段 3 数字对账：301 项 0 失败，未归类 token 0。
- 图件：235 项 0 失败，600 dpi PNG/TIFF。
- 门 A：17＋6 页逐页目检 PASS（记录 `门A_逐页目检记录_en_v2_BMCPH.md`）。
- 门 B：v1 三家厂商（DeepSeek 对抗、智谱复核、Qwen 本地对抗），P0-1 已修正。v2 复评见 `对抗自审_en_v2_BMCPH.md`。
- 门 C：FAIL 0 / WARN 0（`门C_机械检查记录_en_v2_BMCPH.md`）。
- writing-gate：主稿 PASS_WITH_WARN（AI 62.1，low）、附录 PASS_WITH_WARN（64.0，medium）、STROBE PASS（58.9），无 FAIL，详见 `writing_gate_记录_en_v2_BMCPH.md`。
- paper_quality_gate：100/100 PASS（`Quality_gate_report.md`）。
- 公开仓库：匿名回读一致（`public_repo_readback.json`）。

## 五、未决项

- APC 作者确认（>5,000 元）。
- BMC 官网最新指南与 APC 页复核（2026-12-27 直连 503）。
- 投稿系统具体字段（推荐审稿人、APC 选项、ORCID 关联）按投稿当天页面填写。
