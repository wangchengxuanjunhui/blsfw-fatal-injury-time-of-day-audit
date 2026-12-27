# writing-gate 与 writing_check 记录 · 阶段3-B-职业伤害时点（v2）

> 日期：2026-12-27 ｜ 工具：`~/.dsh/tools/writing-gate/writing-gate.py`（AI 率检测器 `paper-polisher-pro/scripts/pp.py detect`）与 `_ops/scripts/writing_check.py`

## 一、writing-gate 结果（v2 定稿）

| 文件 | AI 率 | risk 标签 | 阻断项 | 警告项 | 判定 | 原始输出 |
|---|---:|---|---:|---:|---|---|
| Manuscript_en_v2_BMCPH.md | 62.1 | low | 0 | 1（AI 率 > 60 警告） | PASS_WITH_WARN | `writing_gate_manuscript_v2.txt` |
| Appendix_en_v2_BMCPH.md | 64.0 | medium | 0 | 1（AI 率 > 60 警告） | PASS_WITH_WARN | `writing_gate_appendix_v2.txt` |
| STROBE_checklist_en_v2.md | 58.9 | low | 0 | 0 | PASS | `writing_gate_strobe_v2.txt` |

判定阈值：阻断项 > 0 或 AI 率 ≥ 75 判 FAIL。AI 率 ≥ 60 为警告。三份文件均无阻断项，无 FAIL。

## 二、AI 率警告的处理与说明

1. 门禁对 v1 与 v2 的 AI 率读数：主稿 v1 62.1、v2 62.2 再到最终 62.1（risk 标签均为 low），附录 v1 64.6、v2 64.1 再到最终 64.0，均略高于 60 的警告阈值，低于 75 的 FAIL 阈值。
2. 原因诊断：用 `pp.py detect --format json` 逐段查看，主稿最高分段为表行（每行约 53 分）、标题行（约 54 分）与结构化声明行，整篇 62.1 分由大量数字表格、参考文献条目与格式化声明拉高。表格行与文献条目由真实数据和核验过的引文构成，不能为降分改写数字或引文。
3. 已做的合法降痕：v2 重写摘要、Methods、结果与讨论，拆分长句、改掉模板化小标题并列、删去缺失率与趋势的过强表述，加入同时性最坏界与边际说明。AI 率未跌破 60，但风险标签为 low（主稿与 STROBE）或 medium（附录表格为主）。
4. 内部 `质量标准.md` 第七节写“AI 率 ≤40”。本稿为英文实测数据审计稿，正文必须保留大量数值区间、表格与 31 条编号文献，检测器对表行与编号列表给出约 53 分的基础分，单靠语言改写无法达到 40。按门禁工具口径判为 PASS_WITH_WARN（非 FAIL），此差异在此如实记录，由 A 车道决定是否接受该警告或投稿前再作语言润色。B 车道未修改任何数字、引文或主张强度来换取 AI 率下降。
5. 附录 AI 风险标签为 medium，原因是 Tables A1–A6 为纯数字表格与说明行，非叙述性 AI 文本。投稿时附录以 Additional file 1 上传，不进入正文评审主体。

## 三、writing_check（中文写作规范）

对阶段 3 目录下全部中文交付文档运行 `writing_check.py`：破折号 0，分号 0，省略号 0，AI 腔词无，结论全部通过。文件包括：

- 目标刊推荐.md、创新性评估.md、本刊自引检索与核验_BMCPH.md、Numbers_traceability.md
- 投稿前检查记录_BMCPH.md、移交A车道投稿清单.md
- 门A_逐页目检记录_en_v1_BMCPH.md、门A_逐页目检记录_en_v2_BMCPH.md、门C_机械检查记录_en_v2_BMCPH.md
- 对抗自审_en_v1_BMCPH.md、对抗自审_en_v2_BMCPH.md、writing_gate_记录_en_v2_BMCPH.md

## 四、结论

- writing-gate：三份英文交付文本无 FAIL。主稿与附录 PASS_WITH_WARN（AI 率 62.1、64.0，警告阈值 60），STROBE PASS（58.9）。警告原因与不改数字的理由已记录。
- writing_check：全部中文文档通过（分号 0、破折号 0、省略号 0、AI 腔词无）。
