# 门 A 逐页目检记录 v2 · Manuscript_en_v2_BMCPH.md 与 Appendix_en_v2_BMCPH.md

> 日期：2026-12-27 ｜ 任务：B-18 ｜ 方法：docx 经 Word 导出 PDF，`pdftoppm` 逐页渲染 PNG（910×1287），用 `read_image` 逐页看，不只看文本。

## 一、受检文件与快照

- 主稿：`Manuscript_en_v2_BMCPH.md`（292 行，63,933 字符，主文 6,425 词，摘要 350 词，31 条参考文献，3 表 3 图）
- 附录：`Appendix_en_v2_BMCPH.md`（224 行，20,438 字节，Tables A1–A6 含 A6.1–A6.8）。另 `simultaneous_bounds_all236.csv`（26,709 字节，236 行，Additional file 3）
- 证明 PDF：
  - `GateA_proof_Manuscript_en_v2_BMCPH.pdf`，**17 页**，269,947 字节，SHA-256 `428eb46320473c4c2daf03952b1c843a17db106ea62058b637a3163a2c0b238c`
  - `GateA_proof_Appendix_en_v2_BMCPH.pdf`，**6 页**，339,328 字节，SHA-256 `8fd4ac5a69c04e6b40c1ef7e1f5dbce4b3343a9d918996eace14601dd62ca120`
  - 同名 docx 在阶段 3 目录，源文件 SHA-256 与 `_src/round019_blsfw/stage3/gate_a_proof_v2_meta.json` 记录一致，当前 md 与证明源哈希一致。
- 页面 PNG：`_src/round019_blsfw/stage3/gate_a_pages_v2/`（main_p01–p17.png，appendix_p01–p06.png）
- 构建脚本：`_src/round019_blsfw/stage3/build_gate_a_proof_v2.py`（文本检查主稿 48/48、附录 22/22，缺失 key 0。正文主文 6,425 词，摘要 350 词）与 `render_gate_a_pages_v2.py`。

## 二、文本层机械检查

- 主稿 48 个关键串全部出现：题名、摘要四段、6 关键词、Methods 各节、Results 各节、39 组数字串、31 条参考文献、3 个表题、Table 3 全部 8 行、Figure 1–3 图注、STROBE 声明、Declarations 各项、AI 使用披露、6,341 词头注。
- 附录 22 个关键串全部出现：A1–A6 标题、A6.1–A6.8、simultaneous、unallocated、私有行业标签修正、A6.8 八行关键组、30/30 事件说明。
- 未出现空缺标记、待办标记、未替换变量或未渲染的 Markdown 标记。

## 三、逐页目检结果（23 页全看）

| 页 | 内容 | 目检发现 | 判定 |
|---|---|---|---|
| main p01 | 题名、作者块、字数 6,425、摘要（350 词）、三个附加文件说明 | | 版面无溢出，摘要四段完整，关键词与附加文件行正常 | PASS |
| main p02 | 关键词、Background 四段 | 引文编号与页面排版正常，无孤行 | PASS |
| main p03 | Methods 数据源、定义 | 修正后为 "verified missing time in the source microdata"，无重复词 | PASS |
| main p04 | 定义续、统计、关键组选择 | 维度标签修正为 "the T=1 industry chart"，无 private industry 残留 | PASS |
| main p05 | 一致性审计与外部比较 | 段落与标题间距正常 | PASS |
| main p06 | Results 数据完整性与一致性检查、总体分布、异质性 | 表格引用正确，数字排版正常 | PASS |
| main p07 | 未分配时间、关键组界 | 新增边际句 "0.44, 0.05 and 0.08 percentage points" 与同时性结论衔接正常 | PASS |
| main p08 | 关键组续、时间稳定性、覆盖审计 | Figure 2D 引用已改，段落完整 | PASS |
| main p09 | 覆盖审计续、稳健性与外部比较（事件时间分配贡献表述修正） | 数字与图注对应，无溢出 | PASS |
| main p10 | Discussion 开头、既有研究比较 | 三发现段与同时性分类一致 | PASS |
| main p11 | 未分配与覆盖解释、监测含义 | T=9 句改引 [2]，无旧 [31]。文字完整 | PASS |
| main p12 | 预防含义、优势与局限、结论开头 | 修正后 "true field missingness"、"missingness at random" 表述正确 | PASS |
| main p13 | 结论尾、Declarations（含 Additional file 3）、References 1–5 | | AI 使用披露段已出现，为 2 行，版式正常。参考起始位置正常 | PASS |
| main p14 | References 6–28 | 编号连续，DOI 与 URL 换行正常，无溢出 | PASS |
| main p15 | References 29–31、Tables 标题、Table 1、Table 2A、2B 表头与首行 | 表格宽度未超边距，表头未错位 | PASS |
| main p16 | Table 2B 续、2C、Table 3 前六行 | 表格跨页表头重复，数值对齐 | PASS |
| main p17 | Table 3 后三行与注（含边际与同时性定义）、Figure legends 1–3 | 表注与 Figure 2 覆盖率定义完整，图注未截断 | PASS |
| appendix p01 | 标题、说明、Table A1、A2 上半 | 中文路径已移除，替换为英文 stage 2 panels。表格正常 | PASS |
| appendix p02 | A2 续、A3、A4 表头 | 表头重复正常，列宽正常 | PASS |
| appendix p03 | A4 续、A5、A6 起与 A6.1 | 年度缺失率两位小数，脚注完整 | PASS |
| appendix p04 | A6.2、A6.3、A6.4、A6.5 起 | 行业图标签为 industry chart (T=1)，脚注修正 | PASS |
| appendix p05 | A6.5 注、A6.6、A6.7 表与注 | 同时性分类段完整，外部锚注补五年×六类说明 | PASS |
| appendix p06 | A6.8 同时性分类表与注（含 236 行 CSV 指向） | 新增 Allocated in window (n) 与 margin 列，8 行数值与 A6.8 注完整，列宽未超边 | PASS |

## 四、目检发现并当场修正的问题（均已在最终证明中复查）

1. 全局术语替换遗留 5 处不自然表达：verified unallocated time → verified missing time。government industry and private industry → the T=1 industry chart。not combined with private industry → the T=1 industry chart。true field unallocated time → true field missingness。assume unallocated time at random → assume missingness at random。已在 p3、p4、p9、p12 修正并复查。
2. 英文附录页眉含中文来源路径：已改为英文 stage 2-B occupational injury time-of-day panels，附录 p1 复查。
3. DeepSeek v2 复评 P2 提出的四点：边际同时性分类补 0.44/0.05/0.08 与 A6.8 计数、边际列。Figure 2C 改 2D。中文路径。T=9 引文由 [31] 改 [2]。全部落入 p7、p8、p11、appendix p1、p6 并复查。
4. Kimi v2 复评后补入的 P1 修订：八组统一改称 illustrative groups。Methods 写明 Wilson 区间为近似、不作抽样假设。Discussion 补审计逻辑可迁移段。Limitations 补聚合接口不能识别缺口所属行业或职业。Conclusions 用 illustrative subgroup。Declarations 与页首补 Additional file 3（236-cell CSV）。附录 A6.8 注与标题同步。已在 p1、p7、p10、p13、p16、p17、appendix p6 复看。
5. DeepSeek 定稿确认的 P2 修正：Results 小标题改 consistency checks。摘要与结论改 above the national upper bounds。事件残差重分配句改 event time-allocated contributions to the national time-allocated total。Table 3 注补边际值与同时性定义（不做 236 格多重校正）。FIG 与附录不变。已复看 p1、p6、p9、p13、p17。
6. Table 3 跨页在 p16 与 p17 之间断开，重复表头正常，表注随表于 p17，属于 Word 自动分页可接受范围。BMC 投稿图件另以 TIFF 单图上传，不受表格分页影响。

## 五、结论

门 A（v2）：**PASS**。主稿 17 页与附录 6 页共 23 页逐页渲染目检完成，版面、表格、图注、声明与数字一致性未发现阻断问题，发现并修正的 5 类 21 处均在最终 PDF 中复看确认。p1、p6、p9、p13、p17 与附录 p6 在最后几次重排后单独复看。
