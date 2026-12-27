# Time of day of fatal occupational injuries in the United States, 2011–2022: a consistency and availability audit of the time-of-injury field in the NIOSH Worker Health Charts

**Authors:** Chengxuan Wang

**Affiliation:** School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Corresponding author:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. E-mail: 16263597@cumt.edu.cn. ORCID: 0009-0002-9609-2968

**Article type:** Original Article

**Word count:** 3,988 words (main text, Introduction through Discussion, excluding section headings, abstract, key points, references, tables and figure legends)

**Number of figures and tables:** 3 tables and 3 figures in the main text, plus Supplementary Tables S1–S6, the STROBE checklist and the 236-cell classification file

## Abstract

**Objectives:** Counts of fatal occupational injuries by time of day inform prevention, but the public time-of-injury field has not been audited for availability and internal consistency. We quantified its distribution, unallocated time and coverage in the Worker Health Charts (2011–2022).

**Methods:** We analyzed 116 cached chart responses with Wilson intervals, heterogeneity tests, trend regressions, simultaneous worst-case bounds and coverage audits.

**Results:** Of 59,923 fatal occupational injuries, 52,329 (87.33%) had a time allocated and 7,594 (12.67%) did not. The 08:00–15:59 window held 29,697 time-allocated deaths (56.75%), or 49.56% of all deaths (upper bound 62.23%). Heterogeneity was significant but weak (Cramér's V 0.1072–0.1475). Unallocated time ranged from 4.38% to 77.30% across event types and showed a descriptive rise from 8.25% in 2011 to 15.86% in 2021. Under unadjusted simultaneous bounds, three of eight illustrative groups had lower bounds only marginally above the national upper bound, three only under a one-sided comparison and two crossed it. Composition was similar in 2011–2019 and 2020–2022 (P = 0.191). In 2020–2022, industry coverage was 94.18% to 94.42% and occupation coverage 98.63% to 98.80%, and the event-filter time chart missed 253 time-allocated deaths. Published annual totals matched in 12 of 12 years and event totals in 30 of 30 cells.

**Conclusions:** Public time-of-injury charts support a national description only when the allocated-time denominator, unallocated time, simultaneous bounds and coverage gaps are reported together. Counts are not time-specific risk, and recorded times were not validated for accuracy.

**Keywords:** occupational injuries; fatal occupational injuries; time of day; surveillance; data completeness; United States

## Key points

**What is already known on this topic**

Fatal occupational injuries in the United States cluster in daytime hours in absolute counts, and national surveillance counts are known to depend on reporting and recognition practice.

**What this study adds**

Across 59,923 fatal occupational injuries in 2011–2022, 12.67% had no time allocated, the descriptive unweighted unallocated share rose from 8.25% in 2011 to 15.86% in 2021, and industry chart coverage fell to about 94% in 2020–2022. Only three of eight illustrative subgroup patterns had lower bounds only marginally above the national worst-case bounds, and the event-filter time chart missed 253 time-allocated deaths.

**How this study might affect research, practice, or policy**

Analyses of public occupational injury timing should report the allocated-time denominator, unallocated time, simultaneous extreme bounds and annual chart coverage together. Recorded clock times were not validated for accuracy, so the charts support availability and consistency checks rather than time-specific risk claims.

## Introduction

Fatal occupational injuries in the United States are tracked by the Census of Fatal Occupational Injuries (CFOI) of the Bureau of Labor Statistics (BLS), which verifies work-related deaths from death certificates, workers' compensation records and administrative sources [1,2]. The National Institute for Occupational Safety and Health (NIOSH) republishes selected counts as interactive charts through the Worker Health Charts (WHC) [3]. National counts serve as a public health and policy indicator [4], inform economic burden estimates [5] and guide prevention priorities. Their usefulness depends on how events are recorded and reported: underreporting is common [6], surveillance systems are evaluated on completeness, accuracy, timeliness and comparability [7,8], and linking data systems recovers missed cases [9]. The recorded count also depends on recognition and ascertainment practice: disapproval of Korean workers' compensation claims varies with work-relatedness evidence [10], compensation systems differ in coverage and attributability [11], and detection of hand–arm vibration syndrome in a Swedish surveillance system fell from 100% to 47% when fewer than four sensory perception methods were used [12]. Availability and internal consistency are separate from accuracy, because recorded times cannot be checked without an independent person-level source.

Time of day is an appealing prevention dimension because work schedules, staffing, supervision and fatigue vary across the 24-hour cycle. Early studies reported that occupational accidents and work-related fatalities cluster in late morning and afternoon, and that the ranking of clock hours changes when exposure or working population is taken into account [13,14]. Later studies described hour-of-day patterns in Australia, Kenya and Slovak military forestry [15–17]. The CFOI has been used to study rest breaks and ladder falls [18], law enforcement deaths [19], road construction fatalities [20], heat-related mortality [21] and first-hour injuries in mining [22]; 2011–2022 data have supported national descriptions by event type [23], sex-specific trends [24] and regional patterns [25]. A CPWR bulletin reported the time of day of construction falls from restricted-use CFOI data [26]. Fatigue and long working hours are plausible mechanisms [27,28], although ecological counts cannot separate exposure, schedule and reporting.

What has not been examined is the measurement behavior of the public time-of-injury field. The WHC interface reports six 4-hour bins, but a death can enter with an unknown time, and responses are aggregated without a documented analytic protocol. Three questions follow: how large is the unallocated-time margin and does it vary by year, event type, industry, occupation or source; how wide are the bounds when unallocated time is placed at its extreme, and which subgroup patterns survive; and do the public charts add up, and did annual coverage change during 2011–2022?

We therefore audited the consistency and availability of the WHC fatal-injury time-of-day data for 2011–2022: the national distribution under two denominators, heterogeneity, unallocated time, extreme bounds for eight illustrative groups, temporal stability and chart consistency. The study is retrospective and descriptive; it does not estimate time-specific injury rates (no hours-worked denominator exists) and makes no causal claims about 2020–2022.

## Methods

### Data source and study period

We used the public NIOSH WHC fatal-injury chart interface for BLS CFOI data (bls-fw; https://wwwn.cdc.gov/NIOSH-WHC/chart/bls-fw/injury), accessed on 27 December 2026. The interface returns JSON series through query parameters for chart type (T), value type (V), year range and filters. We requested count charts (V=C) for the annual total (T=ZY), the six time bins (T=I), event type, industry, occupation and source, the time chart with each filter in turn, and a filtered sex chart (T=GE). All 116 responses were cached with URL, byte size and SHA-256 digest (375,484 bytes). The interface returned 2011–2022 (12 years); a 2023 query returned only those 12 years and a single-year 2023 time chart was empty. The study used public aggregate data without identifiers; no ethics approval was required.

CFOI cross-references state and federal source documents, including death certificates, workers' compensation reports and administrative records [1,2]. The WHC republishes aggregated counts without person-level microdata. Category absence can reflect no deaths, small-cell suppression or chart construction, which the interface does not distinguish. We therefore call the residual total minus the six time bins unallocated time of injury and do not treat it as verified missing time. The audit assesses availability and internal consistency; it cannot validate recorded clock times. BLS states that, from the 2019 reference year, CFOI modernized its disclosure methodology [29]; we treat this as time background only.

### Definitions and derived measures

The six 4-hour bins are 00:00–03:59 (I1X), 04:00–07:59 (I2X), 08:00–11:59 (I3X), 12:00–15:59 (I4X), 16:00–19:59 (I5X) and 20:00–23:59 (I6X); the wider windows are night (00:00–07:59), daytime (08:00–15:59), evening (16:00–23:59) and late evening (20:00–23:59). For each group, total is the chart count, time_known is the sum of the six bins and time_missing is total minus time_known. The unallocated share is 100 × time_missing/total; the percentage in a bin or window among time-allocated deaths is n/time_known × 100. All-death bounds place all unallocated deaths outside (lower, n/total × 100) or inside (upper, (n+time_missing)/total × 100) the window. Wilson 95% confidence intervals (CIs) were computed for proportions among time-allocated deaths [30]. Events form seven categories, industries 20, occupations 23 and sources nine; other chart dimensions were examined for coverage only. Group-level percentages are conditional on chart totals; omitted deaths are not located by group, so these shares are not national missingness estimates.

### Statistical analysis

We described counts and percentages with Wilson 95% CIs. The data are administrative census counts, not a probability sample, so Wilson, chi-square and ordinary least squares (OLS) P values are descriptive summaries rather than sampling error. Effect sizes (Cramér's V and percentage-point differences) are reported alongside P values. For heterogeneity, we formed a six-bin by dimension contingency table and computed Pearson's chi-square statistic, degrees of freedom, cells with expected counts below 5, and Cramér's V as sqrt(chi-square/(n × (min(r,c) − 1))); the largest standardized residuals identify departing group-window cells.

We summarized the annual unallocated share and daytime share by OLS regression on year, reporting slope, standard error, t value, two-sided P value, 95% CI and R². We compared six-bin composition across 2011–2019, 2020 and 2021–2022 with chi-square tests. The regression is unweighted, treats the 12 annual percentages as independent and includes no autocorrelation or change-point term.

Eight illustrative groups were selected from a substantive profile examined earlier and were not confirmatory hypotheses: construction (daytime), falls (daytime), exposure (daytime), transportation and warehousing (night), retail trade (late evening), accommodation and food services (late evening), violence (evening), and health care and social assistance (night). A group was above the national share under simultaneous worst-case bounds only when its lower bound exceeded the national upper bound for the same window, and below only when its upper bound was below the national lower bound; the one-sided comparison is also reported. The calculation covered all 59 groups across four windows (236 combinations).

### Chart consistency audit, sensitivity analyses and external comparisons

The consistency audit compared each dimension's group sum with the national total and its time-allocated sum with the national time chart, computed annual coverage of the industry and occupation charts, compared the filtered sex chart with the main charts, and examined the remaining dimensions. Gaps are interpreted as public chart allocation rather than source-data completeness, and the filtered sex chart was not used as a denominator. Five robustness analyses were performed: reallocating the 253 time-allocated deaths omitted by the event-filter time chart proportional to event-group counts and to national six-bin shares; comparing daytime rankings under time-allocated and lower-bound denominators; excluding groups with more than 30% unallocated time and raising the minimum group size from 100 to 500; merging computer and mathematical (129) and legal (134) occupations; and refitting annual trends excluding 2020 and in 2011–2019 only.

We compared WHC annual totals for 2011–2022 with BLS published national totals and WHC event totals for 2016, 2017, 2020, 2021 and 2022 with BLS published event tables [29,31–33] (30 event cells: five years times six published event categories). Construction and falls results were compared with the CPWR March 2024 data bulletin as a directional anchor [26]. The analysis used Python 3.14 with NumPy and SciPy. Reporting follows the STROBE statement [34] as far as the aggregate design permits; the checklist is Supplementary Material.

## Results

### Data completeness and consistency checks

The 116 cached responses summed to 59,923 fatal occupational injuries (annual totals 4,693 in 2011 to 5,486 in 2022; Supplementary Table S5). Both re-requested charts returned HTTP 200 with bytes and counts identical to the cache, and interface percentages agreed with counts computed from the same response to within 0.000004 percentage points in every bin.

### Overall time-of-day distribution

Of the 59,923 fatal injuries, 52,329 were allocated to a time bin (87.33%; 95% CI 87.06–87.59) and 7,594 were not (12.67%; 12.41–12.94). Among time-allocated deaths, 3,491 occurred in 00:00–03:59 (6.67%), 6,069 in 04:00–07:59 (11.60%), 14,728 in 08:00–11:59 (28.15%), 14,969 in 12:00–15:59 (28.61%), 8,565 in 16:00–19:59 (16.37%) and 4,507 in 20:00–23:59 (8.61%) (Table 1, Figure 1). The daytime window 08:00–15:59 accounted for 29,697 time-allocated deaths (56.75%; 95% CI 56.33–57.17); using all deaths as the denominator, this was 49.56%, with an extreme upper bound of 62.23% if every unallocated death fell in the window. Night accounted for 9,560 time-allocated deaths (18.27%), evening for 13,072 (24.98%) and late evening for 4,507 (8.61%).

### Heterogeneity across event, industry, occupation and source

Time composition differed across all four dimensions (Table 2). Events included 52,076 time-allocated deaths in seven groups (chi-square 3,973.157, df 30, P < 0.001, Cramér's V 0.1235, three cells with expected counts below 5). Industry included 51,406 deaths in 20 groups (chi-square 5,588.347, df 95, P < 0.001, V 0.1475, six cells below 5). Occupation included 51,794 deaths in 23 groups (chi-square 5,539.857, df 110, P < 0.001, V 0.1463, three cells below 5). Source included 52,277 deaths in nine groups (chi-square 3,005.808, df 40, P < 0.001, V 0.1072, no cells below 5). All V values were small; significance reflected sample size.

The largest standardized residuals showed violence concentrated in 20:00–23:59 (1,331 vs 665.32 expected; residual 25.81), falls concentrated in 08:00–11:59 (3,028 vs 2,225.26; 17.02), transportation incidents in 04:00–07:59 (3,685 vs 2,647.15; 20.17), transportation and warehousing in 00:00–03:59 (1,285 vs 638.06; 25.61), and accommodation and food services in 20:00–23:59 (407 vs 139.43; 22.66).

The full group tables (Supplementary Tables S1–S4) show the scale of these profiles. Falls had 74.16% of time-allocated deaths in daytime, contact with objects and equipment 69.04%, exposure 62.19% and transportation incidents 50.67%. Construction had 71.85% in daytime; retail trade 34.79% in evening and 16.08% in late evening; accommodation and food services 44.77% and 24.62%; transportation and warehousing 31.10% at night; construction and extraction 71.08% in daytime; protective service 30.83% at night; and tools, instruments and equipment 80.50% in daytime.

### Unallocated time of injury

Unallocated time was not uniform. Among events, it ranged from 4.38% for transportation incidents (1,048 of 23,951) to 77.30% for overexertion and bodily reaction (109 of 141), a difference of 72.92 percentage points (chi-square 4,090.588, df 6, P < 0.001, V 0.2614; Table 2). Overexertion had only 32 time-allocated deaths, so its 77.30% is a small-denominator extreme; the same caveat applies to small occupation groups. Among industries, unallocated time was 7.78% in transportation and warehousing (819 of 10,526) and highest at 26.55% in finance and insurance (77 of 290). Among occupations, it ranged from 7.31% in transportation and material moving (1,210 of 16,562) to 57.36% in computer and mathematical occupations (74 of 129). Among sources, it ranged from 5.06% for vehicles (1,302 of 25,706) to 37.94% for chemicals and chemical products (1,471 of 3,877).

Across years, the unallocated share rose from 8.25% (387 of 4,693) in 2011 to 15.86% (823 of 5,190) in 2021 and was 15.04% in 2022 (825 of 5,486) (Table 2, Figure 2), jumping to 11.21% in 2012 before slower growth. The unweighted slope was +0.5765 percentage points per year (SE 0.0624, t = 9.235, P = 3.28×10⁻⁶, 95% CI 0.4374–0.7156, R² = 0.895). This unweighted regression is descriptive; it assumes independent observations, ignores heteroskedasticity and autocorrelation, and reflects the 2011–2012 level shift. Pooled unallocated time was 5,252 of 44,483 (11.81%; 11.51–12.11) in 2011–2019 and 2,342 of 15,440 (15.17%; 14.61–15.74) in 2020–2022, a difference of 3.36 percentage points (SE 0.33, 95% CI 2.72–4.00, P = 7.90×10⁻²⁵).

### Extreme bounds for illustrative groups

Table 3 and Figure 3 show the eight illustrative groups. Under simultaneous worst-case bounds, three groups had lower bounds above the national upper bound, although narrowly: construction (71.85% time-allocated daytime; bounds 62.67–75.44 against national 49.56–62.23; +15.10 percentage points), transportation and warehousing (31.10% night; 28.68–36.46 against 15.95–28.63; +12.83), and accommodation and food services (24.62% late evening; 20.27–37.95 against 7.52–20.19; +16.01). Those values are differences from the national time-allocated share, not upper-bound margins. The margins above the national upper bounds were 0.44, 0.05 and 0.08 percentage points using rounded values. These narrow margins are perturbation-sensitive, so the three classifications are directional. Three further groups exceeded the national time-allocated share under the one-sided comparison but not the national upper bound: falls (74.16%, lower bound 60.60 vs 56.75 and 62.23), retail trade (16.08%, 13.96 vs 8.61 and 20.19), and violence (34.94%, 28.53 vs 24.98 and 34.49); they are indeterminate under simultaneous bounds. Exposure (62.19%, bounds 44.06–73.21) and health care and social assistance (18.94%, bounds 15.10–35.38) crossed the national time-allocated share. Across all 236 group-window combinations, 9 were above and 5 below the national bounds, 40 were above and 10 below only against the national time-allocated share, and 172 crossed it.

### Temporal stability

The six-bin composition was similar in 2011–2019 and 2020–2022 (chi-square 7.426, df 5, P = 0.191, V 0.0119, n = 52,329). This comparison describes chart-represented deaths only; selective omission of time-allocated deaths cannot be excluded from the public aggregates. Daytime held 57.00% of time-allocated deaths in 2011–2019 versus 55.99% in 2020–2022 (difference −1.01 percentage points; 95% CI −1.99 to −0.03; P = 0.0436), 56.88% in 2020 alone and 55.59% in 2021–2022. These are boundary signals rather than a trend: the annual daytime slope was −0.0742 percentage points per year (SE 0.0594, t = −1.249, P = 0.240), and night (+0.0300), evening (+0.0442) and late evening (+0.0300) slopes were not significant. The highest annual late-evening share was 9.68% in 2022 and the highest night share 19.52% in 2012 (Supplementary Table S5).

### Chart consistency audit of the public interface

The public charts did not all sum to the national total (Supplementary Table S6). The event chart covered 59,843 of 59,923 deaths (99.87%; gap 80), and its time chart 52,076 of 52,329 time-allocated deaths (99.52%; gap 253, or 0.48%). The industry chart covered 59,016 (98.49%; gap 907) and its time chart 51,406 (98.24%; gap 923, or 1.76%); the occupation chart 59,694 (99.62%; gap 229) and its time chart 51,794 (98.98%; gap 535, or 1.02%); the source chart 59,923 (100.00%) and its time chart 52,277 (99.90%; gap 52, or 0.10%). The event-by-industry cross is unavailable because filters cannot be combined.

Annual coverage was stable before 2020 and fell sharply in 2020–2022 (Figure 2D). In 2011–2019, the industry gap totaled 23 deaths and the occupation gap 27 (mean coverage 99.95% and 99.94%). In 2020–2022, the industry gap totaled 884 deaths (266, 302 and 316; coverage 94.42%, 94.18% and 94.24%; mean 94.28%, accounting for 5.73% of the 15,440 deaths), and the occupation gap 202 (65, 71 and 66; coverage 98.64%, 98.63% and 98.80%; mean 98.69%, 1.31%). The jump from at most 8 industry deaths in 2019 to 266 in 2020 coincided with the BLS statement that disclosure methodology was modernized from the 2019 reference year [29]; aggregate charts cannot show whether the change caused the gap.

The filtered sex chart (T=GE) was lower than the main chart wherever it differed: industry 59,016 vs 58,416 (8 of 20 groups), occupation 59,694 vs 59,554 (10 of 23) and source 59,923 vs 59,426 (6 of 9); the largest differences were mining (1,539 vs 1,120; −27.23%) and parts and materials (2,357 vs 2,134; −9.46%), and the mining series was empty in 2020 and 2022. Coverage of other dimensions varied from complete to incomplete.

### Robustness and external comparisons

Reallocating the 253 omitted time-allocated deaths in two ways changed within-event window shares by at most 0.18 percentage points and overall contribution shares by at most 0.12 percentage points. Event-group daytime rankings were sensitive to the denominator: under the time-allocated denominator, overexertion (93.75%, 32 allocated deaths) ranked first, followed by falls (74.16%), contact with objects and equipment (69.04%), exposure (62.19%) and fires (60.22%); under the total-death lower bound, overexertion dropped out of the top five and contact with objects and equipment ranked first (60.83%), followed by falls (60.60%), fires (52.96%), transportation (48.45%) and exposure (44.06%).

Removing the two event groups with the most unallocated time left 47,418 time-allocated deaths and V 0.1385; removing only overexertion left 52,044 and V 0.1233; removing the five occupation groups above 30% unallocated left 51,142 and V 0.1454. Merging computer and mathematical with legal produced a group of 263 deaths (122 time-allocated; 53.61% unallocated; daytime 77.87%) and raised the occupation V to 0.1459, but being more than half unallocated it is not a stable high-daytime group. Raising the minimum group size from 100 to 500 changed the event, industry and occupation top-five lists but not source rankings. Excluding 2020 left the unallocated-time slope at +0.5775 percentage points per year (P = 1.56×10⁻⁵) and the daytime slope at −0.0855 (P = 0.219); in 2011–2019 alone, the slopes were +0.5950 (P = 0.000735) and +0.0720 (P = 0.229).

External aggregate totals matched, although no independent source validated time allocation or missingness: the 12 WHC annual totals matched BLS published totals in 12 of 12 years, and the 30 WHC event totals for 2016, 2017, 2020, 2021 and 2022 matched the BLS event tables in 30 of 30 cells. The CPWR bulletin reported most fatal falls at 10:00–12:59, averaging 38.3 per hour in 2022 [26]; our construction daytime share (71.85%, bounds 62.67–75.44) and falls daytime share (74.16%, 60.60–78.89) agree in direction, although CPWR used restricted-use construction-fall data.

## Discussion

### Principal findings

We audited the public time-of-injury field for 59,923 fatal occupational injuries in the United States over 12 years. Three findings stand out. Time was not allocated to a bin for 12.67% of deaths; the unallocated share rose over the period and varied widely by event type and source. The 08:00–15:59 window held 56.75% of time-allocated deaths, but the extreme bounds were 49.56% to 62.23% when every unallocated death is considered. After allowing for national unallocated time, three of eight illustrative groups had lower bounds only marginally above the national upper bounds: construction in daytime, transportation and warehousing at night, and accommodation and food services in late evening; three others exceeded the national time-allocated share only under a one-sided comparison, and two crossed it. The public charts also had allocation limits, most visibly a drop to about 94% industry coverage in 2020–2022 and a 253-death discrepancy between the event-filter and national time charts.

### Comparison with previous studies

The overall shape of the time distribution agrees with earlier work: absolute counts of work-related fatalities were highest in late morning and the afternoon, and the night share rose when working population was taken into account [13,14]. Our six-bin profile places 56.75% of time-allocated deaths in the two daytime bins, with a decline after 16:00. Three qualifications follow: the denominator matters, unallocated time is large and selective, and public aggregate charts have allocation limits. CPWR's restricted-use analysis of construction falls reported a 10:00–12:59 peak per hour in 2022 [26]; our construction (71.85% daytime) and falls (74.16% daytime) results point in the same direction, although four-hour bins cannot isolate that window. The findings also connect to surveillance evaluation: injury underreporting is widespread [6], evaluation frameworks specify completeness, timeliness, accuracy and comparability [7,8], and recorded counts are shaped by recognition and ascertainment practice [10–12].

### Interpretation of unallocated time and coverage gaps

Unallocated time rose from 8.25% in 2011 to 15.86% in 2021, with a linear slope of +0.5765 percentage points per year and a positive slope after excluding 2020. The fit is descriptive: it is unweighted, treats 12 annual points as independent and does not test a change point. We cannot identify the cause from aggregate charts. Four mechanisms are plausible: event-specific recording precision; small-cell suppression or chart construction; a shift in death composition toward events and sources with more unallocated time; and the 2019 CFOI disclosure change, although the slope was already positive in 2011–2019 (+0.5950 percentage points per year). None can be tested from aggregate charts.

The 2020–2022 coverage gap is a separate allocation issue. Industry groups summed to 94.42%, 94.18% and 94.24% of national totals, leaving 266, 302 and 316 deaths unrepresented, compared with at most 8 per year in 2011–2019; occupation coverage fell to 98.64%, 98.63% and 98.80%, leaving 65, 71 and 66. The timing matches the 2019 reference-year disclosure change [29], although this does not establish causation. Dividing the 2020–2022 industry chart by its 2011–2019 coverage will underestimate the national total, so comparisons across 2019 and 2020 need caution.

The filtered sex chart is a third caution. The T=GE chart returned lower totals than the main charts for every group where it differed, including a 27.23% gap for mining, and returned empty mining series for 2020 and 2022. This is consistent with a different disclosure rule, but the interface does not document the reason; the filtered chart cannot be used as a denominator.

### Implications for surveillance and prevention

For analysts using the public WHC time field, three practices follow. First, report both the time-allocated percentage and the all-death bounds: 56.75% of time-allocated deaths in daytime says something different from 49.56% of all deaths, and the upper bound of 62.23% shows how far a worst-case assignment of unallocated deaths could move the estimate. Second, report the unallocated share by year and subgroup: because it ranges from 4.38% to 77.30% across events, comparisons that ignore unallocated time compare groups with very different data quality, and subgroup comparisons with the national average should apply the simultaneous criterion. Third, check chart totals against the national total every year: the 2020–2022 industry gap matters for trend and composition analyses, and the event-filter and national time charts are not interchangeable.

For prevention planning, the daytime concentration of construction deaths, the night concentration in transportation and warehousing, and the late-evening concentration in accommodation and food services had lower bounds only marginally above the national upper bounds; the patterns for falls, retail trade and violence were directionally similar but indeterminate. They do not establish that a particular hour is more dangerous, because the data have no hours-worked denominator. The audit steps are portable to other occupational injury dashboards, although the specific gaps are WHC-specific; linking the time field to hours worked and shift schedules in restricted-use CFOI data is the next step.

### Strengths and limitations

The main strength is that every number comes from a cached public response and the analysis is reproducible from the cache and panels; the audit reports negative and unstable findings rather than selecting the robust ones. The limitations follow from the data. There is no person-time, hours-worked or employment denominator, so the percentages describe the composition of fatal injury times and cannot be read as rates or risks. Recorded clock times were not validated against an independent source, so accuracy cannot be assessed. The time field has only six 4-hour bins, so within-bin timing, shift boundaries and meal breaks cannot be identified. Time was unallocated for 12.67% of deaths, and the residual may mix true field missingness with small-cell suppression or chart construction; extreme bounds do not recover the true distribution. The 2020–2022 coverage gap and the 2019 disclosure change can only be described. Filters for event and industry cannot be combined, the filtered sex chart differs from the main charts, other chart dimensions have incomplete coverage, and the series ends at 2022. Group-level shares are chart-conditional, and the period comparison cannot exclude selective omission. STROBE was applied as far as the aggregate design permits.

### Conclusions

The public NIOSH Worker Health Charts time-of-injury data for 2011–2022 support a national description of timing only when the allocated-time denominator, unallocated time, simultaneous extreme bounds and coverage gaps are reported together. Among 59,923 fatal occupational injuries, 52,329 (87.33%) were allocated to a time bin, and 56.75% of those occurred in 08:00–15:59. Three of eight illustrative subgroup patterns had lower bounds only marginally above the national upper bounds under simultaneous worst-case bounds, three more only under a one-sided comparison, and two crossed it. Industry and occupation chart coverage fell to about 94% and 99% in 2020–2022, and the event-filter time chart missed 253 time-allocated deaths. The charts support consistency and availability audits, not time-specific risk claims.

## Acknowledgments

Not applicable.

## Author Contributions

Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review and editing. The author used an AI coding and writing assistant (DeepSeek Harness) to support data-analysis scripting, number reconciliation and language editing; the author checked all outputs, numbers and references and takes full responsibility for the content.

## Supplementary Data

Supplementary Table S1 (time-of-day distribution by event type), Supplementary Table S2 (by industry), Supplementary Table S3 (by occupation), Supplementary Table S4 (by source of injury), Supplementary Table S5 (annual series), Supplementary Table S6 (consistency audit), the STROBE checklist and the 236-cell simultaneous bounds classification file (simultaneous_bounds_all236.csv).

## Conflict of Interest

None declared.

## Data Availability Statement

All 116 cached query responses, derived panels, analysis code, figures and the manuscript are available in the public GitHub repository at https://github.com/wangchengxuanjunhui/blsfw-fatal-injury-time-of-day-audit. The source data are publicly available from the NIOSH Worker Health Charts at https://wwwn.cdc.gov/NIOSH-WHC/chart/bls-fw/injury. The repository contains no individual-level data.

## Study Funding

None.

## References

1. U.S. Bureau of Labor Statistics. Census of Fatal Occupational Injuries. Handbook of Methods. Washington, DC: BLS; 2026. Available from: https://www.bls.gov/opub/hom/cfoi/
2. U.S. Bureau of Labor Statistics. Census of Fatal Occupational Injuries news release, 2021 data (USDL-22-2309). Washington, DC: BLS; 16 December 2022. Available from: https://www.bls.gov/news.release/archives/cfoi_12162022.htm
3. National Institute for Occupational Safety and Health. Worker Health Charts: fatal injury charts (bls-fw). Atlanta, GA: NIOSH; 2026. Available from: https://wwwn.cdc.gov/NIOSH-WHC/chart/bls-fw/injury
4. Klos LS, Giordano FB, Stoffregen SA, Azuma MC, Lee J. It may cost an arm and a leg: workers value and occupational fatality rates in the U.S. BMC Public Health. 2021;21:1133. doi:10.1186/s12889-021-11117-9
5. Tompa E, Mofidi A, van den Heuvel S, et al. Economic burden of work injuries and diseases: a framework and application in five European Union countries. BMC Public Health. 2021;21:49. doi:10.1186/s12889-020-10050-7
6. Kyung M, Lee SJ, Dancu C, Hong O. Underreporting of workers' injuries or illnesses and contributing factors: a systematic review. BMC Public Health. 2023;23:558. doi:10.1186/s12889-023-15487-0
7. Yang L, Branscum A, Kincl L. Understanding occupational safety and health surveillance: expert consensus on components, attributes and example measures for an evaluation framework. BMC Public Health. 2022;22:498. doi:10.1186/s12889-022-12895-6
8. Mitchell RJ, Williamson AM, O'Connor R. The development of an evaluation framework for injury surveillance systems. BMC Public Health. 2009;9:260. doi:10.1186/1471-2458-9-260
9. Evoy R, Syron L, Case S, Lucas D. Traumatic injuries among Alaska's young workers: linking cases from four data systems. BMC Public Health. 2023;23:57. doi:10.1186/s12889-022-14676-7
10. Choi SB, Lee S, Lee W. Status and prediction of disapproval of the Korean workers' compensation insurance for diseases and injuries. J Occup Health. 2023;65(1):e12392. doi:10.1002/1348-9585.12392
11. Chua KL, Tan AKW, Mori K, Nagano C, Horie S, Koh DSQ. Comparison of workers' compensation systems in Singapore and Japan. J Occup Health. 2026;68(1):uiag038. doi:10.1093/joccuh/uiag038
12. Antonson C, Thorsén F, Nordander C. The clinical consequence of using less than four sensory perception examination methods in the Swedish surveillance system for Hand-Arm vibration syndrome. J Occup Health. 2022;64(1):e12343. doi:10.1002/1348-9585.12343
13. Williamson AM, Feyer AM. Causes of accidents and the time of day. Work & Stress. 1995;9(2–3):158–164. doi:10.1080/02678379508256550
14. Mason K. Accident patterns by time-of-day and day-of-week of injury occurrence. Journal of Occupational Accidents. 1979;2(2):159–176. doi:10.1016/0376-6349(79)90006-3
15. Backkonsnala LA. Occupational injuries by hour of day and day of week. Australian and New Zealand Journal of Public Health. 2007;31(1):88–89. doi:10.1111/j.1467-842x.2007.tb00896.x
16. Mailutha T, Nadoboi M. Variation of occupational accidents with time of day and worker fatigue in Kenya. International Academic Journal of Education and Literature. 2021;2(1):1–7. doi:10.47310/iarjel.2021.v02i01.004
17. Allman M, Dudakova Z, Jankovsky M. Occupational accidents in Slovak Military Forests and Estates: incidence, timing, and trends over 10 years. Frontiers in Public Health. 2024;12:1369948. doi:10.3389/fpubh.2024.1369948
18. Arlinghaus A, Lombardi DA, Courtney TK, Christiani DC, Folkard S, Perry MJ. The effect of rest breaks on time to injury: a study on work-related ladder-fall injuries in the United States. Scandinavian Journal of Work, Environment & Health. 2012;38(6):560–567. doi:10.5271/sjweh.3292
19. Tiesman HM, Hendricks SA, Bell JL, Amandus HA. Eleven years of occupational mortality in law enforcement: the Census of Fatal Occupational Injuries, 1992–2002. American Journal of Industrial Medicine. 2010;53(9):940–949. doi:10.1002/ajim.20863
20. Pegula S. An analysis of fatal occupational injuries at road construction sites, 2003–2010. Monthly Labor Review. 2013. doi:10.21916/mlr.2013.36
21. Gubernot DM, Anderson GB, Hunting KL. Characterizing occupational heat-related mortality in the United States, 2000–2010: an analysis using the Census of Fatal Occupational Injuries database. American Journal of Industrial Medicine. 2015;58(2):203–211. doi:10.1002/ajim.22381
22. De S, Almberg KS, Cohen RA, Friedman LS. Injuries during the first hour at work in the U.S. mining industry. American Journal of Industrial Medicine. 2020;63(12):1124–1133. doi:10.1002/ajim.23186
23. Tiesman HM, Hendricks SA. Suicides and overdoses at work: Census of Fatal Occupational Injuries, 2011–2022. American Journal of Preventive Medicine. 2025;68(3):527–534. doi:10.1016/j.amepre.2024.11.015
24. Hendricks KJ, Hendricks SA, Marsh SM. Workplace injury and death: a national overview of changing trends by sex, United States 1998–2022. American Journal of Industrial Medicine. 2024;68(2):194–201. doi:10.1002/ajim.23687
25. Dang G, Marsh SM, Victoroff TM, et al. Descriptive summary of fatal work-related injuries, Western States, 2011–2017. Journal of Occupational and Environmental Hygiene. 2024;21(3):189–201. doi:10.1080/15459624.2024.2302470
26. CPWR – The Center for Construction Research and Training. Fatal and nonfatal falls in the U.S. construction industry, 2011–2022. CPWR Data Bulletin. March 2024. Available from: https://www.cpwr.com/wp-content/uploads/DataBulletin-March2024.pdf
27. Wong IS, Popkin S, Folkard S. Working Time Society consensus statements: a multi-level approach to managing occupational sleep-related fatigue. Industrial Health. 2019;57(2):228–244. doi:10.2486/indhealth.sw-6
28. Rad EH, Hosseinnia M, Mousavi N, Shekari A, Kouchakinejad-Eramsadati L, Khodadadi-Hassankiadeh N. Fatigue in taxi drivers and its relationship with traffic accident history and experiences: a cross-sectional study in the north of Iran. BMC Public Health. 2024;24:530. doi:10.1186/s12889-024-18044-5
29. U.S. Bureau of Labor Statistics. Census of Fatal Occupational Injuries news release, 2022 data (USDL-23-2615). Washington, DC: BLS; 19 December 2023. Available from: https://www.bls.gov/news.release/archives/cfoi_12192023.htm
30. Wilson EB. Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association. 1927;22(158):209–212. doi:10.1080/01621459.1927.10502953
31. U.S. Bureau of Labor Statistics. Table A-7. Fatal occupational injuries by worker characteristics and event or exposure, all United States, 2021. Washington, DC: BLS; 2024. Available from: https://www.bls.gov/iif/fatal-injuries-tables/fatal-occupational-injuries-table-a-7-2021.htm
32. U.S. Bureau of Labor Statistics. Fatal occupational injuries chart data, 2017. Washington, DC: BLS; 2018. Available from: https://blsmon1.bls.gov/iif/fatal-injuries-tables/archive/fatal-occupational-injuries-chart-data-2017.htm
33. U.S. Bureau of Labor Statistics. Table A-7. Fatal occupational injuries by worker characteristics and event or exposure, all United States, 2020. Washington, DC: BLS; 2021. Available from: https://blsmon1.bls.gov/iif/fatal-injuries-tables/archive/fatal-occupational-injuries-table-a-7-2020.htm
34. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453–1457. doi:10.1016/S0140-6736(07)61602-X

## Tables

### Table 1. Time-of-day distribution of 59,923 fatal occupational injuries, United States, 2011–2022

| Time window | Deaths (n) | % of time-allocated deaths (95% CI) | % of all deaths, lower bound | % of all deaths, upper bound |
|---|---:|---|---:|---:|
| 00:00–03:59 | 3,491 | 6.67 (6.46–6.89) | 5.83 | 18.50 |
| 04:00–07:59 | 6,069 | 11.60 (11.33–11.87) | 10.13 | 22.80 |
| 08:00–11:59 | 14,728 | 28.15 (27.76–28.53) | 24.58 | 37.25 |
| 12:00–15:59 | 14,969 | 28.61 (28.22–28.99) | 24.98 | 37.65 |
| 16:00–19:59 | 8,565 | 16.37 (16.05–16.69) | 14.29 | 26.97 |
| 20:00–23:59 | 4,507 | 8.61 (8.38–8.86) | 7.52 | 20.19 |
| Night, 00:00–07:59 | 9,560 | 18.27 (17.94–18.60) | 15.95 | 28.63 |
| Daytime, 08:00–15:59 | 29,697 | 56.75 (56.33–57.17) | 49.56 | 62.23 |
| Evening, 16:00–23:59 | 13,072 | 24.98 (24.61–25.35) | 21.81 | 34.49 |
| Late evening, 20:00–23:59 | 4,507 | 8.61 (8.38–8.86) | 7.52 | 20.19 |

Note. Time-allocated deaths, n = 52,329; unallocated time, n = 7,594 (12.67%; 95% CI 12.41–12.94). Percentages among time-allocated deaths use 52,329 as the denominator and Wilson 95% confidence intervals. Lower and upper bounds use all 59,923 deaths: the lower bound places all unallocated-time deaths outside the window, and the upper bound places all unallocated-time deaths inside the window. The late-evening row repeats the 20:00–23:59 bin.

### Table 2. Heterogeneity in time composition and unallocated time of injury by dimension, 2011–2022

**Panel A. Heterogeneity of the six-bin time composition**

| Dimension | Groups | Time-allocated deaths | Chi-square | df | P | Cramér's V | Min expected | Cells with expected <5 |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| Event type | 7 | 52,076 | 3,973.157 | 30 | <0.001 | 0.1235 | 2.103 | 3 |
| Industry | 20 | 51,406 | 5,588.347 | 95 | <0.001 | 0.1475 | 0.526 | 6 |
| Occupation | 23 | 51,794 | 5,539.857 | 110 | <0.001 | 0.1463 | 3.608 | 3 |
| Source | 9 | 52,277 | 3,005.808 | 40 | <0.001 | 0.1072 | 54.963 | 0 |

**Panel B. Unallocated time of injury by dimension**

| Dimension | Chart total | Allocated | Unallocated | Unallocated % | Chi-square (df) | P | Cramér's V | Lowest and highest unallocated, groups with ≥100 deaths |
|---|---:|---:|---:|---:|---:|---|---:|---|
| Event type | 59,843 | 52,076 | 7,767 | 12.98 | 4,090.588 (6) | <0.001 | 0.2614 | Transportation 4.38% to overexertion 77.30% |
| Industry | 59,016 | 51,406 | 7,610 | 12.89 | 796.077 (19) | <0.001 | 0.1161 | Transportation and warehousing 7.78% to finance and insurance 26.55% |
| Occupation | 59,694 | 51,794 | 7,900 | 13.23 | 1,891.042 (22) | <0.001 | 0.1780 | Transportation and material moving 7.31% to computer and mathematical 57.36% |
| Source | 59,923 | 52,277 | 7,646 | 12.76 | 4,309.932 (8) | <0.001 | 0.2682 | Vehicles 5.06% to chemicals 37.94% |

**Panel C. Annual unallocated time of injury**

| Year | Total | Time allocated | Unallocated | Unallocated % (95% CI) |
|---|---:|---:|---:|---|
| 2011 | 4,693 | 4,306 | 387 | 8.25 (7.49–9.07) |
| 2012 | 4,628 | 4,109 | 519 | 11.21 (10.34–12.16) |
| 2013 | 4,585 | 4,099 | 486 | 10.60 (9.74–11.52) |
| 2014 | 4,821 | 4,286 | 535 | 11.10 (10.24–12.02) |
| 2015 | 4,836 | 4,304 | 532 | 11.00 (10.15–11.91) |
| 2016 | 5,190 | 4,533 | 657 | 12.66 (11.78–13.59) |
| 2017 | 5,147 | 4,436 | 711 | 13.81 (12.90–14.78) |
| 2018 | 5,250 | 4,548 | 702 | 13.37 (12.48–14.32) |
| 2019 | 5,333 | 4,610 | 723 | 13.56 (12.66–14.50) |
| 2020 | 4,764 | 4,070 | 694 | 14.57 (13.59–15.60) |
| 2021 | 5,190 | 4,367 | 823 | 15.86 (14.89–16.88) |
| 2022 | 5,486 | 4,661 | 825 | 15.04 (14.12–16.01) |

Note. The annual unallocated share rose by 0.5765 percentage points per year (SE 0.0624; t = 9.235; P = 3.28×10⁻⁶; 95% CI 0.4374–0.7156; R² = 0.895). Pooled unallocated time was 11.81% in 2011–2019 (5,252 of 44,483) and 15.17% in 2020–2022 (2,342 of 15,440). Panel B percentages are conditional on each dimension's chart total and are not national missingness estimates.

### Table 3. Extreme bounds and simultaneous worst-case classification for the eight illustrative groups

| Group | Window | Total deaths | Unallocated % | % in window among time-allocated (95% CI) | Extreme bounds, all deaths | National window % (known; all-death bounds) | Simultaneous classification |
|---|---|---:|---:|---|---:|---|---|
| Construction | Daytime 08:00–15:59 | 11,732 | 12.77 | 71.85 (70.97–72.71) | 62.67–75.44 | 56.75 (49.56–62.23) | Above national bounds |
| Falls, slips, trips | Daytime 08:00–15:59 | 9,654 | 18.29 | 74.16 (73.19–75.12) | 60.60–78.89 | 56.75 (49.56–62.23) | Above national share, one-sided only |
| Exposure to harmful substances or environments | Daytime 08:00–15:59 | 6,529 | 29.15 | 62.19 (60.79–63.58) | 44.06–73.21 | 56.75 (49.56–62.23) | Indeterminate (crosses) |
| Transportation and warehousing | Night 00:00–07:59 | 10,526 | 7.78 | 31.10 (30.19–32.03) | 28.68–36.46 | 18.27 (15.95–28.63) | Above national bounds |
| Retail trade | Late evening 20:00–23:59 | 3,324 | 13.18 | 16.08 (14.78–17.46) | 13.96–27.14 | 8.61 (7.52–20.19) | Above national share, one-sided only |
| Accommodation and food services | Late evening 20:00–23:59 | 2,008 | 17.68 | 24.62 (22.61–26.76) | 20.27–37.95 | 8.61 (7.52–20.19) | Above national bounds |
| Violence and other injuries by persons or animals | Evening 16:00–23:59 | 9,492 | 18.34 | 34.94 (33.88–36.01) | 28.53–46.87 | 24.98 (21.81–34.49) | Above national share, one-sided only |
| Health care and social assistance | Night 00:00–07:59 | 1,662 | 20.28 | 18.94 (16.92–21.14) | 15.10–35.38 | 18.27 (15.95–28.63) | Indeterminate (crosses) |

Note. National window columns give the national time-allocated percentage and the all-death extreme bounds in the same window. Simultaneous classification: "Above national bounds" means the group lower bound exceeds the national upper bound; "Above national share, one-sided only" means the group lower bound exceeds the national time-allocated share but not the national upper bound; "Indeterminate (crosses)" means the group bounds cross the national time-allocated share. Across all 236 group-window combinations, 9 were above and 5 below the national bounds under the simultaneous criterion, 40 were above and 10 below only against the national time-allocated share, and 172 crossed it. Six of eight groups exceeded the national time-allocated share in the earlier one-sided comparison, but only three of eight did so under simultaneous bounds. For the three groups above the national upper bounds, the lower-bound margins are 0.44, 0.05 and 0.08 percentage points using rounded values. In this table, simultaneous means that group and national unallocated time are both set at their worst case for the same window, without adjustment across the 236 cells.

## Figure legends

**Figure 1.** Time-of-day distribution of fatal occupational injuries, United States, 2011–2022. (A) Time-allocated deaths in six 4-hour bins, with the percentage of time-allocated deaths and Wilson 95% confidence interval. (B) Four wider windows: percentage of time-allocated deaths (points) and lower and upper bounds across all deaths (bars). Time-allocated deaths, n = 52,329; total deaths, n = 59,923.

**Figure 2.** Unallocated time of injury and chart coverage, 2011–2022. (A) Annual unallocated-time percentage with a fitted linear trend (+0.5765 percentage points per year; P = 3.28×10⁻⁶). (B) Unallocated-time percentage by event type. (C) Unallocated-time percentage by source of injury. (D) Coverage of the industry and occupation charts relative to national annual totals, defined as the annual chart sum divided by the national annual total, showing the 2020–2022 gaps.

**Figure 3.** Extreme bounds and simultaneous worst-case classification for the eight illustrative groups. Points show the percentage in the specified window among time-allocated deaths; black horizontal lines show Wilson 95% confidence intervals; colored horizontal bars show the lower and upper bounds across all deaths. Small gray brackets mark the national all-death bounds for the same window. Blue points mark groups whose lower bound exceeds the national upper bound (above national bounds); rust points mark groups whose bounds are indeterminate against the national bounds. Groups are ordered as in Table 3.
