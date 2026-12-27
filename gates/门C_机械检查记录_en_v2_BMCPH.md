# 门 C 机械检查记录 v2 · 阶段3-B-职业伤害时点

> 日期：2026-12-27 ｜ 任务：B-18 ｜ 工具：`~/.dsh/skills/submission-gate/scripts/gate_text.py` ｜ 稿件：`Manuscript_en_v2_BMCPH.md`（292 行，主文 6,425 词，摘要 350 词，31 条参考文献）＋`Appendix_en_v2_BMCPH.md`（224 行，Tables A1–A6 含 A6.8）＋`STROBE_checklist_en_v2.md`

## 一、逐文件结果

| 文件 | 字数（脚本） | FAIL | WARN | 结论 |
|---|---:|---:|---:|---|
| Manuscript_en_v2_BMCPH.md | 63,933 | 0 | 0 | 可交付 |
| Appendix_en_v2_BMCPH.md | 20,062 | 0 | 0 | 可交付 |
| STROBE_checklist_en_v2.md | 17,110 | 0 | 0 | 可交付 |
| 目标刊推荐.md | 23,065 字节级 | 0 | 0 | 可交付 |
| 创新性评估.md | 18,028 字节级 | 0 | 0 | 可交付 |
| Numbers_traceability.md | 6,938 字节级 | 0 | 0 | 可交付 |
| 门A_逐页目检记录_en_v2_BMCPH.md | 4,268 | 0 | 0 | 可交付 |
| 对抗自审_en_v1_BMCPH.md | 10,861 字节级 | 0 | 0 | 可交付 |
| 投稿前检查记录_BMCPH.md | 11,899 字节级 | 0 | 0 | 可交付 |
| 移交A车道投稿清单.md | 7,309 字节级 | 0 | 0 | 可交付 |

- 合计：FAIL 0，WARN 0。另交付 `simultaneous_bounds_all236.csv`（236 行，Additional file 3），由 `verify_numbers_en_v2.py` 核对行数 236 与 9/5 计数。`paper_quality_gate` 100/100 PASS。
- 说明：最初 `门A_逐页目检记录_en_v2_BMCPH.md` 因正文出现 T6 检查的敏感字样被报 WARN 1，已改写措辞，复核 WARN 0。未放宽任何检查规则。

## 二、gate_text 人工核对口径清单（逐条核过）

### 2.1 主稿

1. Table 1 脚注（n=52,329。unallocated time n=7,594，12.67%，95% CI 12.41–12.94）与 Table 1 数据、附录 A1–A5 分母一致，已由 `verify_numbers_en_v2.py` 301 项断言核对。
2. Figure 1 图注（time-allocated deaths n=52,329。total deaths n=59,923）与正文 Table 1、图源 `Figure1_source.csv` 一致，`verify_figures.py` 235 项 0 失败。
3. 其余重复提示为 Methods 与 Results 对同一分母的必要复述，非种子重复或样本量矛盾。

### 2.2 附录

1. A6.5 脚注 7.426/5/0.190804/0.0119/n=52,329 与阶段 2 时序检验 JSON 一致。
2. A6.6 剔除高未分配事件（n=47,418，χ² 3,637.451，df 20，V 0.1385）与阶段 2 稳健性 JSON 一致。
3. A6.6 合并小职业（263 例，122 time-allocated，141 unallocated，53.61% unallocated，77.87% daytime）与阶段 2 稳健性 JSON 一致。
4. 以上均在 `verify_numbers_en_v2.py` 对附录的显式断言中复算，0 失败。

## 三、交叉检查

- 数字对账：`verify_numbers_en_v2.py` 301 项断言 0 失败，未归类数字 token 正文 0、附录 0。
- 图件核验：`figures/verify_figures.py` 235 项 0 失败。
- 引用：31 条参考文献经 `reference_verify` 与 `retraction_check`，23 条 DOI 22 VERIFIED＋1 格式项，8 条官方或灰色来源核验，无撤稿。
- 空缺与未完成标记：全交付文本 0 处。

## 四、结论

门 C：**PASS（FAIL 0 / WARN 0）**。所有交付文本机械检查通过，人工口径清单逐条核过并与数字对账、图件核验一致。
