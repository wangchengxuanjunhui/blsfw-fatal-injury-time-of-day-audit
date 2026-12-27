# 投稿前检查记录 · 阶段3-B-职业伤害时点（目标刊 BMC Public Health）

> 日期：2026-12-27 ｜ 稿件：`Manuscript_en_v2_BMCPH.md`（6,425 词主文，摘要 350 词，6 关键词，3 表 3 图，31 条参考文献）＋`Appendix_en_v2_BMCPH.md`（224 行，Tables A1–A6 含 A6.8）＋`STROBE_checklist_en_v2.md`｜ 目标刊：BMC Public Health｜ 任务：B-18
> 本记录在 B 车道阶段 3 完成时写入，供 A 车道投稿前复核后提交。B 车道未投稿、未改投稿锁、投稿台账、看板与 PROGRESS.md。

## 一、稿件与目标刊基本信息

- 题目：Time of day of fatal occupational injuries in the United States, 2011–2022: a consistency and availability audit of the time-of-injury field in the NIOSH Worker Health Charts
- 作者：Chengxuan Wang（单一作者，通讯作者），School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China。邮箱 16263597@cumt.edu.cn。ORCID 0009-0002-9609-2968。无基金，无利益冲突。
- 目标刊：BMC Public Health（BMC / Springer Nature，ISSN 1471-2458，开放获取）。收录库：SCIE（`期刊登记表.md` 2026-12-24 行，另见 2026-12-27 官方页面 503 未直读，标待复核）。分区：新锐 2026 医学 2 区，JCR 分区待 Clarivate 复核，非 Top（按登记表）。IF 4.4（2026，登记表二手来源）。接受率约 50%，LetPub 用户周期约 1.0 个月（登记表 2026-12-24 二手）。APC 3,150 EUR / 3,450 USD / 2,690 GBP（DOAJ 2026-12-27 读取，与登记表一致，约合 ¥2.29 万至 ¥2.35 万）。来源与日期见 `目标刊推荐.md` 与 `_cache/journal_scan_20261227.json`。
- 在投锁与台账：2026-12-27 09:28 读取 `_ops/submission-locks.json`（58 条，locked 51、released 7），BMC Public Health 在投锁 0，投稿台账无 BMC Public Health 记录。同一候选族 JOMT 已由 B-15 候选占用，本文不列。锁与台账须由 A 车道投稿前再核一次。

## 二、Aims & Scope 原文与稿件逐项对应（scope 硬门槛）

### 2.1 目标刊 Aims & Scope 原文（Springer Link 检索快照 2026-12-27，直连 503）

> "BMC Public Health is an open access, peer-reviewed journal that considers articles on the epidemiology of disease and the understanding of all aspects of public health. The journal has a special focus on the social determinants of health, the environmental, behavioral, and occupational correlates of health and disease, and the impact of health policies, practices and interventions on the community. BMC Public Health welcomes manuscripts in the following broad areas of research: Biostatistics and methods, ... Environmental health, ... Injury and violence prevention, Occupational health, ..." 并写明 "BMC Public Health does not publish clinical research"。

### 2.2 五维对应表

| 维度 | 稿件对应位置与引文 | 期刊原文对应 | 结论 |
|---|---|---|---|
| 研究问题 | Title L1 "a consistency and availability audit of the time-of-injury field"。Abstract Background L15 "Counts of fatal occupational injuries by time of day inform prevention, yet the public time-of-injury field has not been audited for availability and internal consistency"。Background L31 "What has not been examined is the measurement behaviour of the public time-of-injury field itself" | "Occupational health"。"Injury and violence prevention"。"the environmental, behavioral, and occupational correlates of health and disease" | 对口。研究对象为致命职业伤害发生时点字段的可得性、内部一致性与覆盖缺口 |
| 研究类型 | Abstract Methods L17 "We analysed 116 cached WHC fatal-injury chart responses"。Methods L37–41 回顾性公开聚合数据审计。Results L71–117。STROBE v2 33/33 适用子项 Reported | "articles on the epidemiology of disease and the understanding of all aspects of public health" | 对口。属公开监测汇总数据的观察性审计，非临床研究，非干预试验 |
| 数据类型 | Methods L37–41：NIOSH WHC `bls-fw` 公开图表接口 116 个缓存响应（375,484 字节），底层为 BLS CFOI 2011–2022。公开去标识汇总，无个体标识 | "Biostatistics and methods"。未限数据来源 | 对口。公开可复现聚合数据，伦理审批豁免有依据，符合开放获取数据规范 |
| 方法 | Abstract Methods L17。Methods L43–69：Wilson 区间、六时段与四窗构成、四维 χ² 与 Cramér's V、OLS 年度趋势、极端缺失界与同时性最坏界分类、跨图与年度覆盖审计、5 项敏感性分析、BLS 与 CPWR 外部对照。Results L81–117 | "Biostatistics and methods"。"understanding of all aspects of public health" | 对口。测量效度与统计口径审计，报告效应量与不确定性，不作因果与风险率推断 |
| 结论与含义 | Conclusions L151–153："The public NIOSH Worker Health Charts time-of-injury data for 2011–2022 support a national description of fatal occupational injury timing only when the allocated-time denominator, unallocated time, simultaneous extreme bounds and coverage gaps are reported together"。Discussion L139–143 给出三条监测实践与预防含义 | "the impact of health policies, practices and interventions on the community"。"Occupational health"。"Injury and violence prevention" | 对口。结论限于监测数据使用与预防规划，未超证据 |

### 2.3 scope 风险与处置

- 单国单字段审计可能被视为增量有限。处置：v2 把贡献定位为监测数据可得性与一致性审计，提出同时性最坏界通用判据与 2019 披露变化后 2020–2022 覆盖缺口的量化证据，并在 Discussion 给出可操作监测实践。风险保留在案，由 A 车道投稿信正面陈述。
- 无工作人时分母。处置：全文明确只描述死亡发生时点构成，不作时段风险率，不写因果。Limitations 集中说明。
- 官网 2026-12-27 直连 503。处置：按 BMC 通用 Research article 指南与 STROBE 模板写作。APC、最新作者指南版本与投稿系统要求由 A 车道用官网最新页面复核后再提交。

## 三、期刊格式硬项核对（BMC Public Health Research article）

| 项目 | 要求 | 本稿事实 | 结论 |
|---|---|---|---|
| 摘要 | 不超过 350 词，结构式 Background/Methods/Results/Conclusions，不引参考文献 | 349 词，四段齐全，无引用 | 通过 |
| 关键词 | 3 至 10 个 | 6 个：occupational injuries; fatal occupational injuries; time of day; surveillance; data completeness; United States | 通过 |
| 正文结构 | Background、Methods、Results、Discussion、Conclusions、Declarations | 六部分齐全，Declarations 含伦理、同意、数据可用性、利益冲突、基金、作者贡献、AI 使用、致谢、作者信息、附加文件、缩写 | 通过 |
| 参考文献 | 温哥华编号制，按首次引用顺序，含 DOI | 31 条，编号 1–31 连续，23 条 DOI 全部核验（22 VERIFIED ＋1 格式项），8 条官方或灰色来源核验 | 通过 |
| 本刊自引 | 至少 3 条目标刊文章，近 5 年优先，经核实并正文实质引用 | 7 条 BMC Public Health（refs 3–8、24），其中 2021–2024 年 6 条，全部 DOI 核实、retraction clear，正文承担明确论点 | 通过 |
| 观察性研究报告清单 | STROBE | `STROBE_checklist_en_v2.md` 33/33 适用子项 Reported（100%），1 项 N/A（匹配设计） | 通过 |
| 图表 | 分辨率不低于 300 dpi，图注自足 | 3 图 600 dpi PNG＋TIFF，3 个正文表（Table 2 三面板），Appendix A1–A8 子表 | 通过 |
| 字数 | 无硬性主文上限 | 主文 6,425 词，摘要 350 词 | 通过 |
| 附加文件 | Additional file 编号与说明 | Additional file 1 Appendix_en_v2_BMCPH.md。Additional file 2 STROBE_checklist_en_v2.md。Additional file 3 simultaneous_bounds_all236.csv（236 行同时性分类） | 通过 |
| 声明 | 伦理、同意、数据、利益冲突、基金、贡献、AI | 全部填写。公开聚合数据伦理豁免。无基金与利益冲突。AI 使用如实披露 | 通过 |
| 数据与代码 | 公开仓库与匿名回读一致 | `https://github.com/wangchengxuanjunhui/blsfw-fatal-injury-time-of-day-audit`，公开仓库 297 个文件，匿名 codeload zip 297/297 文件 SHA-256 全部一致（all_match true，mismatches 0），commit `9530e0b504c3950c1e7b265d21c49c4724b6603a`，见 `public_repo_readback.json` | 通过 |
| APC | 超过 5,000 元须作者确认 | 约 ¥2.29 万至 ¥2.35 万，**须 A 车道投稿前取得作者确认或确认机构转换协议** | 待 A 车道确认 |

## 四、数据、数字与文献核验

- 阶段 2 主分析 89 项断言 0 失败，独立复核 988 项断言 0 失败，文档对账 155/155（修正年度缺失 CI 后重跑仍 155/155）。
- 阶段 3 数字对账：`verify_numbers_en_v2.py` 301 项断言 0 失败，未归类数字 token 正文 0、附录 0。详见 `Numbers_traceability.md`。
- 图件核验：`figures/verify_figures.py` 235 项 0 失败。3 图 600 dpi，source CSV 与阶段 2 面板及同时性分类逐值一致。
- 数字对账发现并处理：年度缺失 CI 10 个单元格从阶段 2 结果文档人工抄录偏差按面板 CSV 修正。236 组窗极端界分类从 49/14/173 修正为单侧 49/15/172，并新增同时性最坏界分类 9/5/222（见 `Numbers_traceability.md`）。
- 参考文献：`参考文献核验_en_v1.json`，23 条 DOI 经 `reference_verify` 核验（22 VERIFIED，1 CHECK 为 Mailutha T 作者名格式差异，已确认记录一致），`retraction_check` 逐条 clear。8 条官方或灰色来源有 URL、原文引句或 SHA-256 存档。
- 本刊自引：`本刊自引核验.json` 7 条，全部 VERIFIED 与 clear。

## 五、三道门禁与质量门禁

- 门 A：`GateA_proof_Manuscript_en_v2_BMCPH.pdf` 17 页＋`GateA_proof_Appendix_en_v2_BMCPH.pdf` 6 页，共 23 页逐页渲染目检完成，详见 `门A_逐页目检记录_en_v2_BMCPH.md`。文本检查主稿 48/48、附录 22/22 通过。
- 门 B：v1 三家厂商（DeepSeek、智谱、阿里 Qwen 本地）独立作答，DeepSeek 提出 P0-1（同时性最坏界），v1 未过。v2 复评记录见 `对抗自审_en_v2_BMCPH.md`。复评结论以记录中 P0 清零判定为准。
- 门 C：`门C_机械检查记录_en_v2_BMCPH.md`，所有交付文本 FAIL 0 / WARN 0。
- writing-gate：`writing_gate_记录_en_v2_BMCPH.md`，主稿 PASS_WITH_WARN（AI 62.1，low）、附录 PASS_WITH_WARN（64.0，medium）、STROBE PASS（58.9）。警告阈值 60、FAIL 阈值 75。内部质量标准 AI ≤40 与门禁读数的差异已在记录如实说明。
- paper_quality_gate：`Quality_gate_report.md`，100/100 PASS。
- 公开仓库：`public_repo_readback.json`，297 个文件匿名回读全部 SHA-256 一致，含 MIT LICENSE、README、稿件、附录、STROBE、600 dpi 图件、派生面板、215 个缓存 JSON、复现脚本与门禁记录。

## 六、作者与声明核对

- 作者身份、单位、邮箱、ORCID 与个人档案一致。通讯邮箱 16263597@cumt.edu.cn。
- 单一作者无贡献争议。无基金。无利益冲突。公开聚合数据无需伦理审批与知情同意。无个体数据进入仓库。
- AI 使用：Data-analysis scripting, number reconciliation and language editing 由 DeepSeek Harness 辅助，作者核对所有输出并负责全文，已在 Declarations 披露。
- 中文期刊作者署名规则不适用本英文稿。如后续改投中文刊须按 2026-12-26 规则重新处理署名。

## 七、未决项与移交说明

1. BMC Public Health 官网 2026-12-27 直连返回 503，A 车道投稿前须用官网最新 Aims & Scope、Research article 指南、APC 页与投稿系统复核全部硬项，特别是摘要 350 词、Declarations 项、STROBE 上传与 APC 金额。
2. APC 超过 5,000 元，须作者确认费用或机构转换协议后再投稿。
3. 一稿一刊：BMC Public Health 当前无在投锁，投稿拿到稿号后按 `submission_lock.py add` 立刻上锁并记投稿台账。
4. B 车道未改共享台账、锁、看板、PROGRESS.md、PENDING.md，未投稿。
5. 本文与原在办候选不重题：JOMT 为 B-15 欧盟职业病登记测量审计，本文为美国 NIOSH WHC 致命伤害时点字段审计，数据源、研究问题与目标刊均不同。
