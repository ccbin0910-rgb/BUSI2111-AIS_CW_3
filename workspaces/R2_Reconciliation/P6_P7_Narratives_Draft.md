# CW3 M2 · P6 / P7 英文分析草稿

数据依据：[M1 固定交付 94081a5](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/tree/94081a527e810a0236cf5873dcca6a48bc20de00/workspaces/R1_Baseline/Baseline_Summary_Exports) 的完整交易 CSV，由 M2 独立复算。以下英文稿供小组按最终 Power BI 图表核对后采用。

## Problem 6 · Scatter chart

状态：已按 100 笔门槛复算，待 M5 核对桌面散点图。英文正文如下。

<!-- P6_BODY_START -->
The scatter chart compares transaction frequency and average pre-tax transaction amount for merchant categories with at least 100 transactions. Two categories illustrate why NASDAX should review both dimensions.

Eating places and restaurants recorded 5,268 transactions at an average of $81.71, for total net spend of $430,473.22. Hotels, motels, inns and resorts recorded 2,166 transactions at a much higher average of $300.77, for total net spend of $651,478.39. The lodging category generated more spend with fewer than half as many transactions. Finance could sample restaurant purchases for recurring documentation issues and review larger lodging charges against travel approvals and negotiated rates.

Miscellaneous publishing and printing shows a different pattern. Its average of $450.72 was the highest among the eligible categories, but 172 transactions produced total net spend of $77,524.34. A review based only on total spend might overlook this category. A review based only on average value might overstate its budget importance. NASDAX can use the scatter chart to decide where to look more closely, then inspect invoices, approvals and refunds to understand what caused the pattern.
<!-- P6_BODY_END -->

M5 的核对点：至少 100 笔，共 70 个类别。确认轴、颜色口径与数字一致，截取上述三类的图形或 Tooltip。平均值按每个类别净额除以交易笔数。

## Problem 7 · Proposed dashboard and English commentary

状态：这是给 M6 的可复算方案，最终文案跟随 M6 的实际图表。建议使用无地图柱状图展示 USA/INT，使用折线图展示月度金额及交易笔数，或用同一日期页的指标卡切换查看笔数和笔均。国家视图用完整数据期间，月度论述限定 FY2017–18。英文正文如下。

<!-- P7_BODY_START -->
The proposed dashboard combines a monthly spending view with a comparison of the two country codes. Both views use posting dates and net pre-tax amounts, including refunds.

For fiscal year 2017–18, April 2018 had the highest monthly spend at $407,623.65 across 2,656 transactions. June closed at $260,943.34 across 2,057 transactions, 35.98% below April. Average spend per transaction also fell, from $153.47 to $126.86. Both lower volume and a lower average therefore contributed to the difference. Finance can use the month view to compare the underlying categories and check whether posting dates or refunds explain the change before drawing conclusions about purchasing activity.

Across the full data period, USA accounted for 47,791 transactions and $6,626,319.15 in net spend. INT accounted for 1,217 transactions and $249,984.48, just 3.64% of total spend, but averaged $205.41 per transaction compared with $138.65 for USA. This suggests that a sample focused only on transaction frequency could miss higher-value international purchases. Finance could sample INT invoices separately and compare the items and approvals before deciding whether a different review threshold is useful.
<!-- P7_BODY_END -->

M6 的核对点：确认国家对照没有把 INT 排除。月度图以银行入账日归月，验证 2018 年 4 月和 6 月，标明财年。若选择其他仪表板主题，以该仪表板实际数字改写英文正文。

英文正文词数（按英文及数字词元计数，连字符复合词算一词）：P6 176 词、P7 175 词。
