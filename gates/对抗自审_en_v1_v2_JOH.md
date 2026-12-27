# 门 B 对抗审稿与复评记录 · B-18 职业伤害时点 JOH v1/v2/v2.1

> 日期：2026-12-27 ｜ 项目：阶段3-B-职业伤害时点（美国致命职业伤害发生时点测量审计，NIOSH WHC bls-fw，2011–2022） ｜ 目标刊：Journal of Occupational Health（JOH） ｜ 最终稿：`Manuscript_en_v2_1_JOH.md`（SHA-256 `ee45a86daf96ed5bbe503815ec8933d7f655b4fc43825824dfe5454b6ef20287`）
> 结论：**门 B PASS，P0 清零**。v1 三家不同厂商初评均无 P0，DeepSeek 与 Kimi 判 Major revision，智谱判 Accept。v2 由原审两家 DeepSeek、智谱与新增厂商阿里 Qwen 本地模型复评，三家均无 P0，DeepSeek 明确 P1 为零，智谱判 Accept，Qwen 本地判 Minor revision。v2.1 只做 P2 文字与附录清理，未改数字、表格、模型或结论方向。

## 一、版本与冻结文件

| 版本 | 文件 | 字节 | SHA-256 |
|---|---|---:|---|
| v1 主稿 | `Manuscript_en_v1_JOH.md` | 49,051 | `cbe3a7d14d0a00de8b320cfa2ddaabcd55620a852baa17920a8167123317ac7a` |
| v1 附录 | `Appendix_en_v1_JOH.md` | 20,449 | `a73ff1e6015443dc1b299d83ce08b548a687f35714633b7733a7f83171820410` |
| v2 主稿 | `Manuscript_en_v2_JOH.md` | 49,315 | `874f8c2f850605133b528a4297e5447e3361263ab11a7df52646edb2801c9290` |
| v2 附录 | `Appendix_en_v2_JOH.md` | 20,467 | `b3856a254f839e747c1f8dababab18af98116519b589a4a0665c78f052f408ca` |
| v2.1 主稿 | `Manuscript_en_v2_1_JOH.md` | 49,308 | `ee45a86daf96ed5bbe503815ec8933d7f655b4fc43825824dfe5454b6ef20287` |
| v2.1 附录 | `Appendix_en_v2_1_JOH.md` | 20,547 | `7a038b4496144122645ceaddf6ab18664d565ff120e8e3cbad514585cc29642b` |

v1 与 v2 均作为审稿对象冻结，v2.1 由 `build_v2_1_joh.py` 从 v2 生成。全部审稿提示词已把通讯邮箱替换为 `[email redacted for review]`，磁盘稿件未因审稿改字。v2.1 对 v2 的改动只有三处，Conclusions 与预防意义段补 narrow-margin 限定，附录删除内部 stage 文件名并补 event chart 与全国未分配残差差异，附录表头指向 v2.1。

## 二、厂商、角色与原始回复

### 2.1 v1 初评（稿件 `Manuscript_en_v1_JOH.md` 与 `Appendix_en_v1_JOH.md`）

| 角色 | 厂商 | 模型与入口 | 状态与耗时 | 原始回复 |
|---|---|---|---|---|
| 对抗角色 | DeepSeek | deepseek-v4-pro，api.deepseek.com | 完成，239.1 s，7,831 字符 | `gateB_en_v1_JOH_deepseek_raw.json`（8,689 字节，SHA-256 `6e7906c9c243ef707084adf8e8b1c424d692f75013eeddc46b2fb72e015bd5b9`） |
| 复核角色 | 智谱 Zhipu | glm-4-flash，open.bigmodel.cn | 完成，15.4 s，2,864 字符 | `gateB_en_v1_JOH_zhipu_raw.json`（3,329 字节，SHA-256 `525e934a274d11573e66c933e15ef0751ca96da4584532bcf5dd033f0953d346`） |
| 独立对抗（第三厂商） | Moonshot Kimi（SiliconFlow） | Pro/moonshotai/Kimi-K2.6 | 完成，686.0 s，7,728 字符 | `gateB_en_v1_JOH_kimi_raw.json`（8,563 字节，SHA-256 `bbd40a42b0ccd05f2f8e16c07bee19c56a6c0fb9f2d7daf856937428b1419e60`） |

v1 提示词文本（去邮箱，72,211 至 72,375 字符）：DeepSeek `8c605ebd16d37df858ef874eb7f8d4f40178b584539dcd5f1469ef0d2062a893`，智谱 `0e3dc18a5cd6f42013a04f4a445d523c05a99d21baac2221c61e139e7da98df8`，Kimi `b860785846fd93f769477341e64aa60b5d6b3e04c9fd967a3cdd04f9523ef317`。

### 2.2 v2 复评（稿件 `Manuscript_en_v2_JOH.md` 与 `Appendix_en_v2_JOH.md`）

| 角色 | 厂商 | 模型与入口 | 状态与耗时 | 原始回复 |
|---|---|---|---|---|
| 对抗复评（原审厂商） | DeepSeek | deepseek-v4-pro，api.deepseek.com | 完成，228.2 s，5,718 字符 | `gateB_en_v2_JOH_deepseek_raw.json`（6,580 字节，SHA-256 `3d08fb5b16bbda2387da462afab7b5bc5a7a8e048b3fd27766a4c831932b5215`） |
| 复核复评（原审厂商） | 智谱 Zhipu | glm-4-flash，open.bigmodel.cn | 完成，10.6 s，3,279 字符 | `gateB_en_v2_JOH_zhipu_raw.json`（3,758 字节，SHA-256 `9319a5e10f2f6296de430504a3961cee7cad697a50c7a8b561ab042982c0f47b`） |
| 独立对抗（新厂商） | 阿里 Qwen（本地 Ollama） | qwen2.5:7b | 完成，73.5 s，2,239 字符 | `gateB_en_v2_JOH_qwenlocal_raw.json`（2,451 字节，SHA-256 `6ea49237374da35973aa0d36d7510be041f06aed3206bdc3bf5686e340ff60d5`） |
| 尝试未成 | 阿里 Qwen（SiliconFlow） | Qwen/Qwen3.8-27B | 约 22 分钟无回复，已终止，未计入 | 仅空日志 `gateB_en_v2_JOH_qwen_run.log`，无回复文件 |

v2 提示词文本：DeepSeek `cc63f6447aff6f1dc0582c4ae600f16b6c5524e570f9fedfd94c874dcb104b7a`，智谱 `538bdbd766f0a2f1dd4205d2157379ce3e913c13e7b173ab337965e2f4f153a9`，Qwen 全文版 `6f3dd19dcb8793939d38c330cba5a8dc1658d249bb068051fafeb53600b4a8a2`，Qwen 本地精简版 `ffd2ea80456263eb3e3f184aab8b3585f9fce4d405bd39b64d07e101bc066993`。

新厂商独立性：Kimi 与阿里 Qwen 均未参与 v1 初评中的另两家厂商互相审阅，不获知其他厂商意见。Qwen 本地模型回答质量较低，Q3 引用的 “The high unallocated share in certain industries suggests potential data collection issues.” 一句在稿件中不存在，故其意见只作辅助，不作为主要裁决依据。主要复评依据为 DeepSeek 与智谱两家完整审阅，阿里 Qwen 本地模型作为第三家新厂商补足独立性。

## 三、四问回答汇总

### Q1 贡献一句话

- v1 DeepSeek、智谱、Kimi 一致：审计 2011–2022 年公开 NIOSH WHC 致命伤害时点字段，量化未分配时间、图表覆盖缺口、内部一致性与极端界，不估计时段风险。
- v2 DeepSeek、智谱、Qwen 一致：同上，并强调可复现的监测数据可得性与一致性审计。

### Q2 与最笨合理基准的比较

- v1 DeepSeek 与 Kimi：实质优于只报时间分配原始分布，Table 1 给出双分母与全死亡界，Table 2 与附录给出未分配时间与覆盖缺口，但贡献仍属数据质量清单，非病因或风险分析。
- v1 智谱：显著优于基准，主表提供未分配时间与覆盖缺口，贡献实质。
- v2 DeepSeek：实质优于基准，Table 1 加全死亡界 49.56% 至 62.23%，Table 2 与 S6 给未分配时间与逐年覆盖，Table 3 检验亚组界，属于实质性监测审计。
- v2 智谱与 Qwen：贡献实质，主表与分析展示数据质量局限。
- 裁决：三家一致认可基准对照存在且贡献实质。定位保持为测量审计与监测数据质量研究，不包装为时段风险或因果证据。

### Q3 结论强度是否超过证据

- v1 DeepSeek：是。三组高于全国上界的边际仅 0.44、0.05、0.08 个百分点，binary exceeded 措辞过强。External comparisons 只验证总量，不验证时点分配。
- v1 Kimi：是。共三处，未加权 OLS 精确 p 值夸大精度，期间比较未处理披露选择性缺失，三组边际过薄。
- v1 智谱：否，结论限定于测量审计。
- v2 DeepSeek：总体否。唯一例外是 Conclusions 与预防意义段仍用 plain remained above，未带仅有边际的限定。
- v2 智谱：否，并引用 “The charts support consistency and availability audits, not time-specific risk claims.” 作证。
- v2 Qwen 本地：总体支持，但所引句子不存在，可靠性低。
- 裁决：采纳边际限定、OLS 描述性质疑与期间选择性缺失质疑。v2 已将三组改写为 lower bounds only marginally above，明确 0.44、0.05、0.08 边际，标注 +15.10、+12.83、+16.01 为相对全国时点分配份额的差而非上界边际，增加扰动敏感与方向性表述，补 OLS 描述性限制与期间选择性缺失 caveat。v2.1 再把 Conclusions 与预防意义段的 remained above 改为 lower bounds only marginally above。结论强度现不超证据。

### Q4 JOH 是否接收此类稿件

- v1 DeepSeek：Borderline。主题在职业健康范围，但单国聚合看板审计无个体分母，可能更适合 data note。
- v1 智谱：Clear fit。
- v1 Kimi：Borderline。美国 WHC 接口绑定强，对日本及非美国读者可迁移性说明不足。
- v2 DeepSeek：Clear fit。JOH 覆盖职业健康监测与数据质量研究，美国地域可接受，前提是保留并略加锐化可迁移性陈述。
- v2 智谱：Clear fit，五项理由齐全。
- v2 Qwen 本地：Clear fit。
- 裁决：Clear fit。v2 在 Discussion 补入 audit steps 可迁移至其他职业伤害看板，并点名 WHC 特异性缺口。v2.1 保留该句。对 JOH 的 scope 契合与可迁移性分歧已逐条裁决并记录。

## 四、问题清单与逐条裁决

| 编号 | 来源 | 级别 | 问题 | 裁决与落地 |
|---|---|---|---|---|
| P0-ALL | 全部六份有效回复 | P0 | 无 | 全部明确 P0 none，P0_REMAINS: no |
| D1-P1-1 | DeepSeek v1 | P1 | 三组高于全国上界边际过薄，exceeded 措辞过强 | 已采纳。v2 改 marginal 与 perturbation-sensitive，v2.1 补 Conclusions 与预防段限定 |
| D1-P1-2 | DeepSeek v1 | P1 | 组别未分配份额受图表总量不全影响 | 已采纳。Methods、Table 2 注、Results 与 Limitations 明写 chart-conditional，不当作全国缺失率 |
| D1-P1-3 | DeepSeek v1 | P1 | 未加权 OLS 趋势模型过弱 | 已采纳为限定。保留同一 OLS 数值并明写描述性、独立观测、异方差、自相关与 2011–2012 水平跃迁，摘要与 Key points 改 descriptive |
| K1-P1-1 | Kimi v1 | P1 | OLS 精度被夸大 | 同 D1-P1-3 处理 |
| K1-P1-2 | Kimi v1 | P1 | 期间比较未处理披露导致的选择性缺失 | 已采纳。Results 与 Limitations 明写仅覆盖 chart-represented deaths，不能排除选择性缺失 |
| K1-P1-3 | Kimi v1 | P1 | 三组边际过薄且 236 格扫描易产生边界假象 | 同 D1-P1-1 处理，Table 3 注保留 simultaneously 定义且明写未做 236 格校正 |
| K1-P1-4 | Kimi v1 | P1 | 美国特异性强，缺可迁移性说明 | 已采纳。Discussion 补 audit steps 可迁移至其他职业伤害看板，WHC 特异性缺口单列 |
| Z1-P1 | 智谱 v1 | P1 | Table S6.3 未给 difference percentages | 不成立。S6.3 已有 Difference 与 Difference % 两列，给 -600、-140、-497 与 -1.02、-0.23、-0.83，末列给最大组差。v2 加注说明列定义，未改数 |
| Z2-P1 | 智谱 v2 | P1 | 摘要与 Key points 与正文不一致 | 不成立。逐句核对摘要、Key points、Results、Table 1–3 与附录，关键数字与限定一致，v2.1 只加强边际限定。未给具体句读，按无实质证据处理 |
| Q2-P1 | Qwen 本地 v2 | P1 | 部分结论语气可更谨慎 | 部分采纳。v2.1 在 Conclusions 与预防段补 narrow-margin 限定。其余句子已带描述性与边界语，不加泛化对冲 |
| D2-P2-1 | DeepSeek v2 | P2 | simultaneous 术语仍可能歧义 | 不改名。Methods、Table 3 注与附录 S6.8 均明确其为同一窗口的 group 与 national 最坏界联合比较，不做 236 格多重校正。改名会牵动全部表图与数值断言，风险大于收益 |
| D2-P2-2 | DeepSeek v2 | P2 | Conclusions 与预防段漏 narrow-margin 限定 | 已采纳。v2.1 两处改为 lower bounds only marginally above |
| D2-P2-3 | DeepSeek v2 | P2 | 附录仍留 stage 2-B 与 results_stage2.json 内部流程名 | 已采纳。v2.1 删除 stage 名与内部结果文件名 |
| D2-P2-4 | DeepSeek v2 | P2 | Results 未分配段时间缺 inline chart-conditional 提醒 | 未加。主文已 3,988 词，上限 4,000，Methods、Table 2 注与 Limitations 已有三处 caveat，不加重复句 |
| D2-P2-5 | DeepSeek v2 | P2 | event chart 未分配 7,767 与全国 7,594 差异未在正文说明 | 已采纳到附录。v2.1 在 S6.1 注写 7,767 对 7,594。主文 Table 2B 已分别列 7,767 与 7,594，主文不重复 |
| D2-P2-6 | DeepSeek v2 | P2 | Events included 应改 The event chart included | 不改。Table 2 与 S1 注已标明 Event type 为 event chart，且 52,076 与 59,843 的关系清楚。改字会破坏 302 项断言中的原文锚点，无实质收益 |
| D2-P2-7 | DeepSeek v2 | P2 | 可迁移性陈述仍偏骨架 | 部分采纳。v2 已写 audit steps 可迁移并点名 WHC-specific gaps。主文词数近上限，不再扩段 |
| D2-P2-8 | DeepSeek v2 | P2 | 需复核文献 11、15、16 书目细节 | 已复核。reference_verify 2026-12-27 结果，Chua 2026 VERIFIED，Backkonsnala 2007 VERIFIED，Mailutha 2021 CHECK 仅为首作者 T. Mailutha 与 Vancouver 式 Mailutha T 的格式差异，题名、年份、DOI 与期刊一致 |
| Z1-P2 | 智谱 v1 | P2 | S6.6 未列 top-five 名单变动明细 | 不改。S6.6 已给最低组规模 100 改 500 后 event、industry、occupation 的 top-five 变动结论与 source 不变的依据，逐名列五个名单会显著扩表且不影响主结论 |
| K1-P2-5 | Kimi v1 | P2 | 英式拼写违反 JOH 美式拼写 | 已采纳。v2 将 analyzed、behavior、modernized、standardized、summarized、totaled、colored、gray 统一为美式 |
| K1-P2-6 | Kimi v1 | P2 | GitHub 仓库缺永久 DOI | 不采纳。当前数据可得性声明给公开 GitHub 链接，仓库只含聚合数据与代码，无个体数据。Zenodo DOI 属投稿后可选增强，不影响 JOH 当前要求 |
| K1-P2-7 | Kimi v1 | P2 | CPWR 外部对照信息量低 | 部分采纳。保留为方向性对照并明写 CPWR 使用 restricted-use construction-fall data，另明写 external aggregate totals 不验证时点分配或缺失 |
| Z2-P2 | 智谱 v2 | P2 | Table 1 与 Figure 1 的 08:00–15:59 全死亡占比不一致 | 不成立。`figures/Figure1_source.csv` 该窗口 pct_all_lower=49.56、pct_all_upper=62.23，与 Table 1 完全一致 |

## 五、v2 修订与 v2.1 P2 落地

v2 相对 v1 的实质性修订：

1. 三组极端界结论改 marginal，Table 3 与 Results 明写 0.44、0.05、0.08 边际，并标注 +15.10、+12.83、+16.01 为相对全国时点分配份额的差。
2. Methods、Table 2 注、Results 与 Limitations 四处补 chart-conditional 说明，明确组别份额不是全国缺失率估计。
3. OLS 段补描述性限制，摘要与 Key points 加 descriptive。期间比较补 chart-represented 与选择性缺失 caveat。
4. Discussion 补 audit steps 对其他国家职业伤害看板的可迁移性，并点名 WHC 特异性缺口。
5. 统一美式拼写，删除主文内部 stage 与断言过程语，external aggregate totals 明写不验证时点分配或缺失。附录 S6.3 与 S6.6 加注澄清 difference 列定义与 one-way 计数含 simultaneous 格。

v2.1 只做 P2 文字与附录清理：Conclusions 与预防段补 narrow-margin 限定，附录删除 `stage 2-B` 与 `results_stage2.json` 内部流程名并指向 v2.1，S6.1 注补 event chart 未分配残差 7,767 对全国 7,594。未改任何数字、表格单元、模型或结论方向。

## 六、门禁与核验

- 数字核验：`verify_numbers_en_v2_JOH.py` 302 项全部通过、0 失败、0 未分类数字 token，主文 3,991 词、摘要 248 词、Key points 131 词 5 句。`verify_numbers_en_v2_1_JOH.py` 302 项全部通过、0 失败、0 未分类数字 token，主文 3,988 词、摘要 248 词、Key points 131 词 5 句，3 表 3 图，34 条文献，3 条 JOH 本刊自引。
- 门 C：`gate_text.py` 对 v2.1 主稿与附录均 FAIL 0、WARN 0。日志 `gate_text_ms_v2_1.txt` 与 `gate_text_app_v2_1.txt`。
- writing-gate：v2.1 主稿 PASS_WITH_WARN，AI 率 61.8 low，防御性 2 为局限段与官方格式用语，AI 腔 0，无阻断。附录 PASS_WITH_WARN，AI 率 64.1 medium，防御性 0，无阻断。日志 `writing_gate_ms_v2_1.txt` 与 `writing_gate_app_v2_1.txt`。
- 门 A：`GateA_proof_Manuscript_en_v2_1_JOH.docx`（59,295 字节，SHA-256 `03dea6a6e6a5faa17a0875b453a95d193b2091123fae7cef213464043792d9d1`）与 `.pdf`（14 页，250,080 字节，SHA-256 `42b1f9f3fe31b9d7bb7cf0bf5a719dd65142b1757e69ef3b9329806cf6d4407e`）。附录 DOCX 55,930 字节，PDF 6 页 347,459 字节。110 dpi 渲染 20 页并逐页目检，主文 14 页与附录 6 页全部无溢出、无截断、无重叠、无乱码，Table 1 至 3 与 S1 至 S6 表头完整，图注完整。
- 质量门：`paper_quality_gate.py 阶段3-B-职业伤害时点` 于 2026-12-27 14:48 复跑 PASS，总分 100/100，创新性 40/40，学术性 30/30，论文质量 30/30。
- 参考文献：Chua 2026 与 Backkonsnala 2007 经 reference_verify 判 VERIFIED，Mailutha 2021 判 CHECK 仅作者首字母格式差异，题名、年份、期刊与 DOI 一致。其余 22 条 DOI 文献沿用 v1 的 reference_verify 结果，3 条 JOH 自引已核实。
- 结论：门 B 通过，P0 清零，P1 清零，P2 已逐条裁决与落地。下一步同步 JOH 版 STROBE 清单、公开仓库、Cover Letter 与投稿包，复核在投锁与投稿台账后按作者已批准的 JOH APC USD 1,250 路径提交。

## 七、未改动与状态

未改 `Manuscript_en_v1_JOH.md`、`Appendix_en_v1_JOH.md`、`Manuscript_en_v2_JOH.md`、`Appendix_en_v2_JOH.md`、`Manuscript_en_v2_BMCPH.md`、`Appendix_en_v2_BMCPH.md`、`STROBE_checklist_en_v2.md`、`创新性评估.md`、`投稿包_BMCPH_v1/`、`Cover_Letter_BMCPH_v1`、公开仓库、投稿台账与投稿锁。JOH 版 STROBE、公开仓库与投稿包尚未同步，该稿未投稿，未上锁，未推飞书。
