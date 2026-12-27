# 门 A 逐页目检记录 v1 · Manuscript_en_v1_JOH.md 与 Appendix_en_v1_JOH.md

> 日期：2026-12-27 ｜ 任务：B-18 ｜ 方法：docx 经 Word 导出 PDF，PyMuPDF 逐页渲染 PNG（110 dpi，910×1287），用 `read_image` 逐页目检，不只看文本。

## 一、受检文件与快照

- 主稿：`Manuscript_en_v1_JOH.md`（297 行，49,051 字节，SHA-256 `cbe3a7d14d0a00de8b320cfa2ddaabcd55620a852baa17920a8167123317ac7a`，主文 3,960 词，摘要 239 词，Key points 132 词 5 句，6 关键词，34 条参考文献，3 表 3 图）
- 附录：`Appendix_en_v1_JOH.md`（224 行，20,449 字节，SHA-256 `a73ff1e6015443dc1b299d83ce08b548a687f35714633b7733a7f83171820410`，Table S1–S6 含 S6.1–S6.8）
- 证明 PDF：
  - `GateA_proof_Manuscript_en_v1_JOH.pdf`，**14 页**，SHA-256 `eac2ccc9e411506df4cde274522d229c6720f13d8a0f1b56efd418046c08b325`
  - `GateA_proof_Appendix_en_v1_JOH.pdf`，**6 页**，SHA-256 `446ec004dab2533bfb9136c199e17ad700a0204a49ffa826cf3e99212e727789`
  - 同名 docx 在阶段 3 目录，SHA-256 `5e536039615e795bf063220ac3be48ac0989836fb152a2779c9b949ba0dd8456`（主稿）与 `8630c76d2f7a0764f9c25f2a39ab04f4883a91faffc4aed567968464148308eb`（附录），与 `_src/round019_blsfw/stage3/gate_a_proof_joh_v1_meta.json` 记录一致，当前 md 与证明源哈希一致。
- 页面 PNG：`_src/round019_blsfw/stage3/gate_a_pages_joh_v1/`（main_p01–p14.png，appendix_p01–p06.png）
- 构建脚本：`_src/round019_blsfw/stage3/build_gate_a_proof_joh_v1.py`（文本检查主稿 58/58、附录 23/23，缺失 key 0）与 `render_gate_a_pages_joh_v1.py`。

## 二、文本层机械检查

- 主稿 58 项关键串全部出现：题名与副题、Abstract 与 Objectives/Methods/Results/Conclusions、Key points 三栏、一级标题区（Introduction 至 Figure legends）、Table 1–3 与 Figure 1–3 题注、核心数字串、3,960 words、Supplementary Table S1、STROBE、Original Article、通讯邮箱与 ORCID。
- 附录 23 项关键串全部出现：Table S1–S6 标题、S6.1 与 S6.8、59,843、59,016、59,694、59,923、52,329 等汇总口径数字、results_stage2.json 与 236。
- 未出现空缺标记、待办标记、未替换变量与未渲染 Markdown 标记。

## 三、逐页目检结果（20 页全看）

| 页 | 内容 | 目检发现 | 判定 |
|---|---|---|---|
| main p01 | 题名、作者与单位、通讯方式、Article type、3,960 words、14 项图表说明、Abstract 四段、关键词、Key points 前半 | 版面无溢出，摘要四段完整，Key points 栏名正确 | PASS |
| main p02 | Key points 后半、Introduction 三段 | 引文 [1]–[28] 上标排版正常，无孤行 | PASS |
| main p03 | Introduction 末段、Methods 数据源、定义与统计（上） | 网址与括号完整，公式写法正常 | PASS |
| main p04 | 统计（续）、一致性审计与外部比较、Results 数据完整性、总体分布开头 | 标题层级与段落间距正常 | PASS |
| main p05 | 总体分布续、四维度异质性、未分配时间（上） | χ² 与 P 值上下标完整，数字无截断 | PASS |
| main p06 | 未分配时间续、八个示例组合极端界、时间稳定性、图表一致性审计 | 数字与表引用一致，无溢出 | PASS |
| main p07 | 图表一致性审计续、稳健性与外部比较、Discussion 主发现与比较开头 | 段落完整，引用 [26]–[30] 正常 | PASS |
| main p08 | 比较续、未分配与覆盖缺口解释、监测与预防含义开头 | T=GE 与 T=1 写法清楚，无重叠 | PASS |
| main p09 | 监测含义续、优势与局限、Conclusions、Acknowledgments、Author Contributions、Supplementary Data 开头 | 声明段完整，AI 使用披露两行正常 | PASS |
| main p10 | Supplementary Data 续、Conflict of Interest、Data Availability Statement、Study Funding、References 1–16 | 仓库链接与 DOI 换行正常 | PASS |
| main p11 | References 17–34、Tables 标题、Table 1 题注与前三行 | 参考文献编号 1–34 连续，表格未超边距 | PASS |
| main p12 | Table 1 续（重复表头）与表注、Table 2 题注、Panel A、Panel B、Panel C 开头 | 表头重复正常，数值右对齐，列宽未溢出 | PASS |
| main p13 | Table 2 Panel C 续与表注、Table 3 全表与表注 | Table 3 八行完整，注释含同时性定义与 236 格说明 | PASS |
| main p14 | Figure legends 1–3 | 三条图注完整，未截断，字距正常 | PASS |
| appendix p01 | 补充材料题名与说明、Table S1 全表与注、Table S2 上半 | 14 列表格在边距内，列标题换行正常 | PASS |
| appendix p02 | Table S2 续（重复表头）与注、Table S3 全表与注 | 表格跨页表头重复，脚注完整 | PASS |
| appendix p03 | Table S4 与注、Table S5 与注、Table S6 起与 S6.1 与注 | 年度序列 2011–2022 十二行完整，数值对齐 | PASS |
| appendix p04 | S6.2 与注、S6.3 与注、S6.4 与注、S6.5 表 | 覆盖缺口与百分比口径一致，脚注完整 | PASS |
| appendix p05 | S6.5 注、S6.6 六条稳健性、S6.7 外部锚表与注 | 项目符号缩进正常，表内年份 2011–2022 完整 | PASS |
| appendix p06 | S6.8 同时性分类表与注 | 八行三列分类与边际值完整，236 格 CSV 指向清楚 | PASS |

## 四、目检发现与版面说明

1. Table 1 在 main p11 与 p12 之间分页，p12 重复表头，表注随表于 p12，属 Word 自动分页可接受范围。
2. Table 2 Panel C 在 main p12 与 p13 之间分页，重复表头，表注随表于 p13。
3. Table 3 完整落在 main p13 一页内，未跨页，表注紧随其后。
4. main p01 页末 “What this study adds” 小标题与其正文分处 p01 与 p02，属 Word 自动分页的可接受换页，不影响内容与阅读，投稿终稿排版可按 JOH 模板微调。
5. 20 页均未发现表格溢出边距、文字重叠、公式截断、图注缺失、页眉页脚异常或乱码。

## 五、结论

门 A（v1 JOH）：**PASS**。主稿 14 页与附录 6 页共 20 页逐页渲染目检完成，版面、表格、图注、声明与数字一致性未发现阻断问题。下一步：门 B 三家不同厂商独立对抗审稿与复评 P0 清零，同步 JOH 版 STROBE、公开仓库、Cover Letter 与投稿包。
