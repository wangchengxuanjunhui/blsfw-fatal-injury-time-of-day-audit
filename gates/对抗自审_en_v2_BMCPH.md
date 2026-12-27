# 门 B 对抗自审与复评记录 v2 · Manuscript_en_v2_BMCPH.md

> 日期：2026-12-27 ｜ 任务：B-18 ｜ 目标刊：BMC Public Health ｜ 原审记录见 `对抗自审_en_v1_BMCPH.md`
> 结论：**P0 清零通过**。v2 复评由 2 家原审厂商（DeepSeek、智谱）与 1 家新厂商（Kimi，Moonshot，经 SiliconFlow）完成，三家均判 P0_REMAINS: no。定稿前 DeepSeek 与智谱再次复核 v2.1，仍 P0 none。最终 v2.2 的 301 项数字断言 0 失败、Gate A 23 页目检 PASS、Gate C FAIL 0 WARN 0。

## 一、v2 复评厂商与原始文件

### 1.1 第一轮 v2 复评（v2.0，主文 6,315 词，摘要 349 词）

| 角色 | 厂商 | 模型 | 状态与耗时 | 原始回复 |
|---|---|---|---|---|
| 对抗复评（原审厂商） | DeepSeek | deepseek-v4-pro | 完成，230.8 s，3,640 字符 | `gateB_en_v2_deepseek_raw.json`（4,430 字节，SHA-256 `3172cf0ea97e588f8ed6c245366daacc35845162617932f17d7087e116d46812`），文本 `gateB_en_v2_deepseek_text.txt` |
| 复核角色（原审厂商） | 智谱 Zhipu | glm-4-flash | 完成，13.3 s，3,537 字符 | `gateB_en_v2_zhipu_raw.json`（4,013 字节，SHA-256 `6c7563791e0ff0a74682b89425d3b853964270ec7b0c8b6478e59c1dbf784986`），文本 `gateB_en_v2_zhipu_text.txt` |
| 独立对抗（**新厂商**） | Moonshot Kimi（SiliconFlow） | Pro/moonshotai/Kimi-K2.6 | 完成，588.6 s，6,999 字符 | `gateB_en_v2_kimi_raw.json`（7,814 字节，SHA-256 `82e316bda8f4bc7876968b4e19a5ebc4872dcd53aaacd62ffd0753aa18b85cd0`），文本 `gateB_en_v2_kimi_text.txt` |

- v2.0 提示词（构建脚本 `build_gateB_prompt_v2.py`，包含 v1 P0-1 修订说明）：
  - DeepSeek：88,239 字节，SHA-256 `ff9cb8047468d3ae97882c92529a60b8d24ea4d3d7cec3fbb2ea6b54b93846e8`
  - Zhipu：87,011 字节，SHA-256 `bda0631a8caaeeb03c9b044e3e98ff638442aaf279e0424060c0878d8d7b1045`
  - Kimi：86,997 字节，SHA-256 `241fcecd78e5280d0008d91a1974259561b3d443817558f9e7260feac633d942`
- 新厂商独立性：Kimi 未参与 v1 审稿，只收到 v2 稿件与附录全文，未获知其他厂商意见。v1 用过的厂商为 DeepSeek、智谱与本地 Alibaba Qwen 2.5 7B，Kimi 为 Moonshot AI，属不同厂商。
- 前一阶段 SiliconFlow 上的 Ling-flash-2.0 与 ByteDance Seed-OSS-36B 均在 900 s 读超时失败，故 v1 第三厂商改用本地 Qwen。v1 记录已如实记载。

### 1.2 定稿前确认（v2.1，主文 6,422 词，摘要 350 词。含 Kimi P1/P2 修订）

| 角色 | 厂商 | 模型 | 状态与耗时 | 原始回复 |
|---|---|---|---|---|
| 定稿确认 | DeepSeek | deepseek-v4-pro | 完成，351.5 s，5,008 字符 | `gateB_final_deepseek_raw.json`（5,835 字节，SHA-256 `0d85d8e1d9058d556c5bd1006b3a5d9c5a5502a7e5692bb608a6614f8a4c17ce`），文本 `gateB_final_deepseek_text.txt` |
| 定稿确认 | 智谱 Zhipu | glm-4-flash | 完成，16.8 s，3,493 字符 | `gateB_final_zhipu_raw.json`（3,967 字节，SHA-256 `a7fb9479601d6ff7cc09d1e69fc7e1f1c98a13c274d1240e8170c278c7eb4cad`），文本 `gateB_final_zhipu_text.txt` |

- 定稿确认使用重新生成的提示词（DeepSeek 89,821 字节，SHA-256 `94f853727a47e325c5a729da3998483371a8e4826340eab27f6cecdd9567f170`。Zhipu 88,593 字节，SHA-256 `96adec8235ae05ea99c8646602ad093d3342c1b0605f14448aeaae03b03f5b70`。Kimi 提示词 88,579 字节，未再调用）。
- 最终 v2.2（主文 6,425 词，摘要 350 词）在 v2.1 基础上只落地 DeepSeek 定稿确认的 P2 文字修正（Results 小标题、above the national upper bounds 措辞、事件贡献归属、Table 3 边际与同时性定义），未再做厂商复评，已由 301 项数字断言与 Gate A 逐页目检覆盖。

## 二、四问回答汇总

### Q1 贡献

- DeepSeek v2：对 2011–2022 年公开 WHC 致命伤害时间字段做可复现审计，量化双分母时间分布、未分配时间残差、图表覆盖缺口、内部一致性与保守的亚组界。
- 智谱 v2：审计 WHC 时间伤害数据的分布、未分配时间、覆盖与极端界，揭示其用于风险评估的局限。
- Kimi v2：审计公开 NIOSH WHC 致命伤害时段字段，量化未分配时间、覆盖缺口、跨图不一致与同时性极端界，界定全国时间描述可用与不可用边界。
- DeepSeek 定稿：同一贡献表述，强调可复现审计与极端界敏感性。
- 智谱定稿：同一贡献表述。四份回答一致。

### Q2 与最笨合理基准的比较

- DeepSeek v2：实质优于只报时间分配原始分布。Table 1 给双分母与极端界，Table 2 给四维异质性与未分配时间，Table 3 与 A6.8 给同时性分类。贡献是数据质量与可得性审计，不是新的因果或时段风险证据。
- 智谱 v2：显著优于基准。Table 1 给时间分配分布与全死亡上下界，Table 2 与图补覆盖与敏感性。但主表未直接并排“基准 vs 审计”对照，贡献实质。
- Kimi v2：实质优于基准。未分配时间选择性明显（4.38% 至 77.30%），日间界 49.56–62.23，2020–2022 行业覆盖跌至约 94%，同时性界把 8 组中稳健组从 6 降为 3。Table 3 给出对照。不仅是清单。
- DeepSeek 定稿：实质优于基准，Table 1 给核心全国对照，Table 3 与附录给亚组对照，是实质性监测数据质量贡献。
- 智谱定稿：显著优于基准，主表给原始分布与未分配时间调整后的区间对照，贡献实质。
- 裁决：四份回答一致肯定基准对照与实质性。v2 已把标题、摘要、Discussion 的贡献定位为可得性与一致性审计并保留同时性界方法增量。

### Q3 结论强度是否超过证据

- DeepSeek v2：基本恰当。剩余风险是“above the national bounds/share”用语未标明边际，三组同时性胜出仅高出全国上界约 0.44、0.05、0.08 个百分点，建议明示。
- 智谱 v2：不超证据，结论限定于监测使用。
- Kimi v2：边际超出。摘要把年未分配率压缩为单一显著斜率，未提 2011–2012 跳升与描述性质。Methods 已说明，摘要措辞需补 descriptive 或删 p 值。
- DeepSeek 定稿：不实质超证据。摘要“remained above the national share”应改为 above the national upper bound，但原文已说明边际窄，不构成需大修改的过度陈述。
- 智谱定稿：不超证据，列举结论两句原文为证。
- 裁决：均已采纳。v2 摘要改“descriptive slope”，Results/Discussion 明写非单调与未加权。摘要与结论改为 above the national upper bounds。Results 与 Table 3 注补边际 0.44/0.05/0.08 与“formal and numerically close”。

### Q4 BMC Public Health 接收可能性

- DeepSeek v2：**Clear fit**。职业健康监测研究，公开聚合数据，非临床研究，契合 occupational health 与 biostatistics/methods。美国单国不是 scope 问题。
- 智谱 v2：**Clear fit**，观察性描述研究，公开数据，方法合适，美国地域在国际期刊范围内。
- Kimi v2：**Clear fit**。Aims & Scope 明确含 occupational health、injury and violence prevention、biostatistics/methods。美国单国与聚合行政数据与该刊既有文章一致。非临床研究。
- DeepSeek 定稿：Clear fit。单国单字段可能限制新颖性，但 scope 清晰。
- 智谱定稿：Clear fit。五条理由齐全。
- 裁决：v1 DeepSeek 曾判 borderline，v2 经贡献重述、同时性界与可迁移审计逻辑后，DeepSeek 两次复评均改判 clear fit。其余厂商一致 clear fit。scope 风险清除。

## 三、v2 问题清单与裁决

| 编号 | 来源 | 级别 | 问题 | 裁决与落地 |
|---|---|---|---|---|
| D-P2-1 | DeepSeek v2 | P2 | 同时性三组边际窄，应明示 | 已采纳。Results 补 0.44/0.05/0.08 与 formal and numerically close，Table 3 注与 A6.8 加边际列 |
| D-P2-2 | DeepSeek v2 | P2 | Results 引 Figure 2C，图注为 2D | 已采纳，改 Figure 2D |
| D-P2-3 | DeepSeek v2 | P2 | 附录含未翻译中文来源路径 | 已采纳，改英文 stage 2-B occupational injury time-of-day panels |
| D-P2-4 | DeepSeek v2 | P2 | T=9 政府图引文 [31] 为 BLS 表 A-7，出处不符 | 已采纳，改引 WHC 数据源 [2] |
| Z-P1 | 智谱 v2 | P1 | 表 2 Panel B 未分配百分比与正文、图不一致 | 不成立（误报）。重算 7,767/59,843=12.98%，7,610/59,016=12.89%，7,900/59,694=13.23%，7,646/59,923=12.76%，与表 2B 完全一致。正文 4.38%–77.30% 是组间范围，非同一个量。301 项断言复核通过 |
| Z-P2 | 智谱 v2 | P2 | 图 2D 覆盖缺口定义不清 | 已采纳。Figure 2 图注与图源说明补“annual chart sum divided by national annual total” |
| K-P1-1 | Kimi v2 | P1 | 八个关键组为事后选择，应以 illustrative 命名并提供全部 236 组窗表 | 已采纳。全文改称 illustrative groups，新增 `simultaneous_bounds_all236.csv` 为 Additional file 3，Declarations、页首、A6.8 注均指向 |
| K-P1-2 | Kimi v2 | P1 | 单一 OLS 斜率误设轨迹，应做分段或变点模型 | 部分采纳。摘要改 descriptive slope，Results 明写 2011→2012 跳升 8.25%→11.21%、非单调与未加权，Discussion 说明未检验变点。不新增事后变点模型，避免引入未经审稿的新分析。记录为投稿后可在二轮补充的分析 |
| K-P1-3 | Kimi v2 | P1 | Wilson 区间缺少普查计数的生成模型说明 | 已采纳。Methods 写明不作抽样模型假设、Wilson 为近似，并把“superpopulation”具体化为同过程生成的名义超总体 |
| K-P1-4 | Kimi v2 | P1 | 审计框架未泛化到其他国家或系统 | 已采纳。Discussion 补审计逻辑可迁移段（双分母、同时性界、图表合计覆盖、过滤视图核对），并区分 WHC 特异元素 |
| K-P2-1 | Kimi v2 | P2 | 109/141 应为 77.27% 而非 77.30% | 不成立。109/141=0.7730496，四舍五入至两位小数为 77.30%，非 77.27%。保留 77.30% |
| K-P2-2 | Kimi v2 | P2 | Table 1 删除重复的 late-evening 行 | 不采纳。该行用于四窗并列展示，Table 1 注已写明重复 20:00–23:59 箱。删去会破坏四窗结构 |
| K-P2-3 | Kimi v2 | P2 | 2020–2022 覆盖缺口未细分到行业或职业 | 已采纳为局限。Limitations 明写聚合接口不能识别缺口所属行业或职业 |
| K-P2-4 | Kimi v2 | P2 | 摘要 slope 未说明描述性、未加权 | 已采纳，摘要改 descriptive slope |
| DF-P2-1 | DeepSeek 定稿 | P2 | above the national share 措辞歧义 | 已采纳。摘要与结论改 above the national upper bounds，Table 3 注与 A6.8 明确判据 |
| DF-P2-2 | DeepSeek 定稿 | P2 | simultaneous 定义不够紧 | 已采纳。Table 3 注说明组与全国未分配时间在同一窗口各取最坏情形，不做 236 格多重校正 |
| DF-P2-3 | DeepSeek 定稿 | P2 | Table 3 未显示三组边际 | 部分采纳。Results 已列边际，Table 3 注补边际值，A6.8 增列 Lower minus national upper 与 Allocated in window（n） |
| DF-P2-4 | DeepSeek 定稿 | P2 | 事件贡献 99.52%→100.00% 归属表述不准 | 已采纳。改 event time-allocated contributions to the national time-allocated total rose from 99.52% to 100.00% |
| DF-P2-5 | DeepSeek 定稿 | P2 | 摘要 30 of 30 缺范围 | 未在摘要加字。摘要已达 350 词上限，Methods 与 Results 已写明 30 格为五年乘六个 BLS 公布类别，保留 |
| DF-P2-6 | DeepSeek 定稿 | P2 | Data completeness and validation 标题可能夸大 | 已采纳。改为 Data completeness and consistency checks |
| ZF-P1 | 智谱定稿 | P1 | 摘要与正文、表格 CI 不一致 | 不成立（误报）。全部 CI 由同一 Wilson 公式由各项 n 与分母复算，301 项断言 0 失败。摘要 87.06–87.59 与正文一致，表 1/2/3 的 CI 由面板逐行核对通过 |
| ZF-P2 | 智谱定稿 | P2 | 缺软件版本 | 不改。Methods 已写 Python 3.14 with NumPy and SciPy。不虚构具体库版本，投稿系统如强制要求在环境复现时补 |

## 四、复评结论

1. v2.0 三家厂商（DeepSeek、智谱、Kimi）独立复评：P0_REMAINS 均为 **no**。DeepSeek Minor revision、Kimi Minor revision、智谱 Accept。相对 v1 的 Major revision 与 P0_REMAINS: yes，阻塞问题已解决。
2. v2.1 定稿确认（DeepSeek、智谱）：P0 均为 **none**，P1 均为 **none**（智谱误报的 CI 项已复算澄清）。DeepSeek 逐项验算同时性三组与 Table 3/A6.8 标签，确认与判据一致。
3. 新厂商 Kimi 的 4 条 P1 已全部采纳或部分采纳并落地，2 条 P2 误报或不采纳均已给出理由。其余 P2 已落地或记录不改理由。
4. 分歧裁决均已记录，无未处理 P0。最终 v2.2 修订只涉及文字与表格注，未改任何数字、模型或结论方向，301 项数字断言、235 项图件断言、Gate A 23 页目检与 Gate C FAIL 0 WARN 0 均通过。
5. 门 B 判定：**PASS（对抗复评 P0 清零，3 家不同厂商含 1 家新厂商，分歧逐条裁决）**。
