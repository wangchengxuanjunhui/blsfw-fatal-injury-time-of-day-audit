# 数字可追溯性记录（Numbers traceability）· 阶段3-B-职业伤害时点（v2）

> 日期：2026-12-27 ｜ 稿件：`Manuscript_en_v2_BMCPH.md`、`Appendix_en_v2_BMCPH.md`、`simultaneous_bounds_all236.csv` ｜ 对账脚本：`verify_numbers_en_v2.py` ｜ 结果：`verify_numbers_en_v2_result.json`
> 数据源：`阶段2-B-职业伤害时点/results_stage2.json`、`阶段2-B-职业伤害时点/*.csv`、`verify_stage2_result.json`、`stage2_numbers_reconciliation.json`、`build_meta.json`、`simultaneous_bounds_classification.json`
> 结论：**301 项断言 0 失败，未归类数字 token 0（正文）与 0（附录）**，PASS。

## 一、两层对账方法

1. **第一层：显式断言（301 项）**。逐项把摘要、正文、Table 1 至 Table 3、附录 A1 至 A6（含 A6.1 至 A6.8）与 236 行分类 CSV 的关键数字与阶段 2 JSON、面板 CSV、同时性分类 JSON 或明确定义的派生公式比较。包括：
   - 元数据：主分析 89 项断言、独立复核 988 项断言、阶段 2 文档对账 155/155、图件核验 235 项、本刊自引 7 条、主文 6,425 词、摘要 350 词（不超过 350）、31 条参考文献、3 个表、3 个图。
   - 数据：116 个输入、375,484 字节。年度总数 2011–2022 逐年 12 项。BLS 年度 12/12 与事件 30/30。
   - 总体分布：52,329 时间分配（87.33%，Wilson 87.06–87.59）、7,594 未分配（12.67%，12.41–12.94）、六段与四窗的 Table 1 全部单元格。
   - 异质性与未分配时间：四个维度的 χ²、df、Cramér's V、最小期望、期望<5 单元数。Table 2A、2B、2C 全部单元格。年度斜率、时期差与四维 Spearman 相关。
   - 同时性极端界：Table 3 的 8 行全部单元格、A6.8 的 8 行（含窗口内分配数 n、margin、同时性分类、单侧对照）、236 格分类 9 上 / 5 下 / 222 不确定与单侧 40/10/172、关键 8 组中 3 组同时性高于全国上界 / 3 组单侧 / 2 组跨过、三组边际 0.44/0.05/0.08。
   - 时间稳定性：三个时期检验、日间差、四个窗口的年度趋势、年度极值。附录 A6.5 四行全部单元格。
   - 测量审计：附录 A6.1 跨图合计、A6.2 年度覆盖、A6.3 筛选性别图、A6.4 其他维度覆盖（T=1 行业图标签）。正文对应数字。
   - 稳健性：事件残差重分配、剔除高未分配组、合并小职业组、门槛 100 对 500、排除 2020 年趋势。
   - 附录：表 A1 至 A5 共 12+7+20+23+9+12 行全部单元格与阶段 2 面板逐格比对。A6.7 年度锚点 12 行。
2. **第二层：数字 token 全覆盖**。对正文（剔除参考文献列表、引用括号、URL、DOI 与 ORCID）与全部附录，提取所有数字 token，与阶段 2 JSON、9 个面板 CSV、同时性分类 JSON、236 行 CSV、派生值和明确列出的上下文值（年份、方法术语、文档元数据）比对。未归类 token 正文 0、附录 0。

## 二、对账中发现并处理的问题

1. **年度未分配 Wilson 区间**：阶段 2 `结果.md` 表 4.1 的 2011–2019 年缺失 CI 与 `annual_year_panel.csv` 逐格重算值有 10 个单元格差异（如 2011 年上限 9.08 对 9.07，2014 年 12.00 对 12.02，2020 年 13.62–15.57 对 13.59–15.60）。统计核算确认面板 CSV 的 Wilson 公式值正确，阶段 2 `结果.md` 是人工抄录偏差。处理：阶段 3 稿件 Table 2C 与附录全部采用面板 CSV 值，同步修正 `阶段2-B-职业伤害时点/结果.md` 第 4.1 节 12 行并重跑 `verify_stage2_doc_numbers_blsfw.py`，结果仍 155/155。
2. **极端界分类合计**：初稿写成 49 上 / 14 下 / 173 跨，按 `bounds_panel.csv` 逐格重算为 49 上 / 15 下 / 172 跨（差异来自 source 维度 night 的 1 个 below_robust 单元），已统一更正。
3. **同时性最坏界重算（门 B P0-1）**：v1 把“组下界高于全国时间分配份额”误作高于全国，得出 6/8 组稳健。v2 按组下界高于同窗全国上界（或组上界低于同窗全国下界）重算全部 236 个组窗单元：同时性 9 上 / 5 下 / 222 不确定，单侧对照 49 上 / 15 下 / 172 跨。8 个 illustrative 组中仅建筑业日间、运输仓储夜间、住宿餐饮晚间三组高于全国上界（边际 0.44、0.05、0.08 个百分点），跌落、零售、暴力仅为单侧高于全国份额，有害暴露、卫生社工夜间跨过。`simultaneous_bounds_classification.json` 与 `simultaneous_bounds_all236.csv` 逐行保存，`verify_numbers_en_v2.py` 对 236 行与 9/5 计数显式断言通过。

## 三、关键数字来源速查

| 主张 | 稿件位置 | 阶段 2 或同时性来源 |
|---|---|---|
| 59,923 例死亡。52,329 时间分配。7,594 未分配。87.33% 与 12.67% | 摘要、Results 1、Table 1 | `results_stage2.json` → `overall.total/time_known/time_missing/known_pct/missing_pct`、`integrity.missing_ci95_wilson` |
| 六段 3,491 / 6,069 / 14,728 / 14,969 / 8,565 / 4,507 | Table 1、Results 2 | `overall.bins` |
| 日间 29,697（56.75%，CI 56.33–57.17），全死亡下界 49.56%、上界 62.23% | 摘要、Results 2、Table 1 | `overall.windows.daytime_0800_1559`。派生 `29697/59923` 与 `(29697+7594)/59923` |
| 异质性与 Cramér's V 0.1072–0.1475 | Results 3、Table 2A | `heterogeneity.event/industry/occupation/source.test` |
| 未分配 4.38% 至 77.30%，年度 8.25% 至 15.86%，+0.5765 百分点/年 | 摘要、Results 5、Table 2B–C、Figure 2 | `missingness.by_dimension`、`missingness.annual_trend`、`annual_year_panel.csv` |
| 8 个 illustrative 组与同时性分类 3 高于全国上界 / 3 单侧 / 2 跨过 | Results 6、Table 3、Figure 3、A6.8 | `key_bounds`、`simultaneous_bounds_classification.json`、`bounds_panel.csv` |
| 2020–2022 行业覆盖 94.42/94.18/94.24%，缺口 266/302/316。职业 98.64/98.63/98.80%，缺口 65/71/66 | 摘要、Results 7、A6.2 | `measurement_audit.year_coverage`、`year_coverage_panel.csv` |
| 跨图差：事件 253、行业 923、职业 535、来源 52 时间分配差 | Results 7、A6.1 | `measurement_audit.cross_chart` |
| 筛选性别图差：行业 −600、职业 −140、来源 −497 | Results 7、A6.3 | `measurement_audit.filtered_gender_chart` |
| 稳健性：47,418、52,044、51,142、263、V 0.1459、0.18/0.12 百分点、Spearman | Results 8、A6.6 | `robustness` |
| BLS 年度 12/12、事件 30/30、CPWR 方向一致 | Results 8、A6.7 | `external_validation` |

## 四、配套核验与复跑

- 主分析：`阶段2-B-职业伤害时点/results_stage2.json` 89 项断言 0 失败。
- 独立复核：`阶段2-B-职业伤害时点/verify_stage2_result.json` 988 项断言 0 失败。
- 阶段 2 文档对账：`阶段2-B-职业伤害时点/stage2_numbers_reconciliation.json` 155/155（修正结果.md 年度 CI 后重跑，仍 155/155）。
- 图件：`figures/verify_figures.json` 235 项 0 失败。3 图 600 dpi PNG 与 TIFF。source CSV 与阶段 2 面板及同时性分类逐值一致。
- 本刊自引：`本刊自引核验.json` 7 条，`reference_verify` 7/7 VERIFIED，`retraction_check` 7/7 clear。
- 复跑：`python verify_numbers_en_v2.py`（工作目录 `阶段3-B-职业伤害时点/`），期望输出 `checks: 301 fails: 0`，`unknown ms tokens: 0`，`unknown app tokens: 0`，`PASS`。

## 五、边界说明

- 数字对账只证明稿件数字与阶段 2 结果文件、面板及同时性分类一致，不替代统计方法审查、文献核验与门 B 对抗审稿。
- 稿件声明的主文字数 6,425 词以 Markdown 中 Background 到 Declarations 之前、剔除章节标题后的空白分隔词数计。摘要 350 词按 Abstract 标题至 Background 标题之间的空白分隔词数计（含 Background: 等结构标签）。
- 参考文献条目中的年份、卷期页码与 DOI 不在数字 token 覆盖范围（由 `reference_verify` 逐条核验）。阶段 3 对 31 条参考文献的 DOI 核验记录见 `参考文献核验_en_v1.json` 与 `创新性评估.md`。
