# 本刊自引检索与核验 · BMC Public Health

> 日期：2026-12-27 ｜ 目标刊：BMC Public Health（ISSN 1471-2458）｜ 要求：至少 3 条本刊自身文章，近 5 年优先，主题直接相关，经 DOI 核实并在正文实质引用（2026-12-27 用户令）
> 产物：`本刊自引核验.json`、`本刊自引检索与核验_BMCPH.md`

## 一、检索方式

- 2026-12-27 用 Europe PMC REST 检索接口（`https://www.ebi.ac.uk/europepmc/webservices/rest/search`）检索 BMC Public Health 内与职业伤害、职业死亡、伤害监测与数据质量相关的文章。使用的检索式为：
  1. `(JOURNAL:"BMC Public Health") AND (TITLE:"occupational injur*" OR TITLE:"work-related injur*" OR TITLE:"fatal occupational" OR TITLE:"occupational fatal*" OR TITLE:"occupational accident*" OR TITLE:"work injury")`
  2. `(JOURNAL:"BMC Public Health") AND ("fatal occupational injuries" OR "occupational fatalities" OR "work-related fatal")`
  3. `(JOURNAL:"BMC Public Health") AND (TITLE:injur* OR TITLE:work*) AND (TITLE:surveillance OR TITLE:completeness OR TITLE:underreport* OR TITLE:"data quality")`
  4. `(JOURNAL:"BMC Public Health") AND (TITLE:"work-related" OR TITLE:"occupational") AND (TITLE:"fatal*" OR TITLE:"mortality" OR TITLE:"death*" OR TITLE:"surveillance")`
  5. `(JOURNAL:"BMC Public Health") AND ("time of day" OR "time-of-day" OR "hour of day" OR "shift work" OR "night shift") AND (injur* OR accident* OR fatal*)`
  6. `(JOURNAL:"BMC Public Health") AND ("Bureau of Labor Statistics" OR "CFOI" OR "fatal occupational injuries" OR "fatal work")`
- 说明：第 2 组与第 6 组返回较多非主题命中，逐条按题名筛选。未检到 BMC Public Health 上以美国 2011–2022 年 CFOI 公开发布时点分箱做全国测量的同题文章。
- 逐条元数据用 Crossref API（`https://api.crossref.org/works/<doi>`）复核题名、作者、卷、期、文章号与年份。

## 二、入选与核验结果

7 条 BMC Public Health 自身文章全部入选，具体如下。

| 序号 | 文献 | 年 | 卷 | 文章号 | DOI | reference_verify | retraction_check | 正文引用角色 |
|---|---|---:|---|---:|---|---|---|---|
| 1 | Kyung M, Lee SJ, Dancu C, Hong O. Underreporting of workers' injuries or illnesses and contributing factors: a systematic review | 2023 | 23 | 558 | 10.1186/s12889-023-15487-0 | VERIFIED | clear | Background 与 Discussion：工人层面对职业伤害与疾病的低报及其原因，支撑把缺失与不完整作为监测测量问题 |
| 2 | Yang L, Branscum A, Kincl L. Understanding occupational safety and health surveillance: expert consensus on components, attributes and example measures for an evaluation framework | 2022 | 22 | 498 | 10.1186/s12889-022-12895-6 | VERIFIED | clear | Background 与 Discussion：职业安全健康监测系统的属性与评价框架，对应本文完整性、覆盖与可比性审计 |
| 3 | Mitchell RJ, Williamson AM, O'Connor R. The development of an evaluation framework for injury surveillance systems | 2009 | 9 | 260 | 10.1186/1471-2458-9-260 | VERIFIED | clear | Background：伤害监测系统评价框架的早期来源，支撑公开监测数据的可用性与口径审查 |
| 4 | Klos LS, Giordano FB, Stoffregen SA, Azuma MC, Lee J. It may cost an arm and a leg: workers value and occupational fatality rates in the U.S. | 2021 | 21 | 1133 | 10.1186/s12889-021-11117-9 | VERIFIED | clear | Background：美国职业死亡率作为公共卫生与政策指标，说明全国死亡计数的重要性 |
| 5 | Evoy R, Syron L, Case S, Lucas D. Traumatic injuries among Alaska's young workers: Linking cases from four data systems | 2023 | 23 | 57 | 10.1186/s12889-022-14676-7 | VERIFIED | clear | Background 与 Discussion：单一数据源会漏掉病例，多系统链接可补充，支撑对公开图表覆盖缺口的讨论 |
| 6 | Tompa E, Mofidi A, van den Heuvel S, van Bree T, Michaelsen F, Jung Y, Porsch L, van Emmerik M. Economic burden of work injuries and diseases: a framework and application in five European Union countries | 2021 | 21 | 49 | 10.1186/s12889-020-10050-7 | VERIFIED | clear | Background：疾病与伤害经济负担测算依赖完整可比的监测计数，命名数据完整性对负担估计的意义 |
| 7 | Rad EH, Hosseinnia M, Mousavi N, Shekari A, Kouchakinejad-Eramsadati L, Khodadadi-Hassankiadeh N. Fatigue in taxi drivers and its relationship with traffic accident history and experiences: a cross-sectional study in the north of Iran | 2024 | 24 | 530 | 10.1186/s12889-024-18044-5 | VERIFIED | clear | Discussion：疲劳与长工时作为时段模式的背景文献，仅作背景，不作本文风险证据 |

## 三、核验工具原始结论

- `reference_verify`（7 条）：7 verified，0 to check，0 not found。逐条返回 VERIFIED，题名、第一作者、年份与 DOI 记录一致。
- `retraction_watch`（7 个 DOI）：7 DOI，0 changed。其中 1 个 DOI 未能自动分类（unknown is not the same as clean），随后逐条 `retraction_check` 复核，7 条均为 clear。
- `retraction_check`（逐条 7 次）：7/7 clear。工具警告 clear 仅表示 Crossref 未登记更新通知，不等同于论文有效性的证明。
- 计数：入选 7 条，其中 2021–2024 年近 5 年 6 条，2009 年 1 条。满足“至少 3 条”的硬性要求。

## 四、正文引用安排

- 正文按 BMC Public Health 温哥华编号制，随其他参考文献按首次引用顺序统一编号，不单独重排。7 条均在正文段落中承担明确论点：低报与监测完整性（[1][2]）、伤害监测评价框架（[3]）、美国职业死亡计数与政策意义（[4]）、多数据系统链接（[5]）、负担测算依赖完整计数（[6]）、疲劳与时段背景（[7]）。
- 任何新增或替换文献须重跑 `reference_verify` 与 `retraction_check` 并更新 `本刊自引核验.json`。
- 核验时间：2026-12-27。
