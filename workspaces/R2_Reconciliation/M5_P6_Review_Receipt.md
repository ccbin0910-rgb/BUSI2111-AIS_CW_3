# M2 对 M5 的 P6 独立复核与英文审定

2026-12-03，macOS，`role/M2`。**采纳 M5 的 245 词英文原稿和散点数据。** M7 已把同一正文放进八页候选，使用候选现有版面验证可读性。

## 固定输入

- [M5 固定交付 da28006](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/da28006a1b8b0e898772ca74ebbc4eb2b7cd6a70) 的 `v1_P6.pbix` SHA-256 为 `7febcde6c68ce4b01867753099b26f9d5da16e28bda9d0d01413df082c6d49f7`。导出 `P6_Scatter_Desktop_Export.csv` 为 `b402f98bf206874a7269dddd2f749523c4f74a5318025635be47d6e80cc0f0f6`，`P6_Analysis_Text_EN.md` 为 `6091713e03d3962a8f7a93f8a4714fc71649dc5e98663434d115a6e6916c0223`。
- [M1 逐笔数据 b910c96](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv)，CSV SHA-256 为 `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56`。
- [M2 工作簿 f525e81](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx)，SHA-256 为 `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272`。

## 数据、文案和文件复核

逐笔按类别聚合完整数据期（2017-03-01 至 2018-11-30），保留退款，税前净额为带符号 AMOUNT，笔均为净额除以笔数。220 个类别中有 **70 个**至少 100 笔。导出和 M2 工作簿的 70 个类别完整匹配，笔数、净额和笔均到分均无差异。以下数字覆盖英文稿的全部数据陈述。

| 正文类别 | 笔数 | 笔均 USD | 净额 USD | 核对结论 |
| --- | ---: | ---: | ---: | --- |
| EATING PLACES, RESTAURANTS | 5,268 | 81.71 | 430,473.22 | 70 类中笔数最高 |
| HOTELS/MOTELS/INNS/RESORT | 2,166 | 300.77 | 651,478.39 | 笔数不到餐厅一半，净额最高 |
| MISCELLANEOUS PUBLISHING AND PRINTING | 172 | 450.72 | 77,524.34 | 70 类中笔均最高 |

原稿的两条发现分别说明交易频率与总支出可能指向不同类别，以及高笔均可提示定向抽查。核对单据、审批和退款的建议与数据相符。按仓库分词规则，英文正文 **245 词**，与 M5 源 PBIX 和 M7 候选内嵌正文一致，低于 600 词。静态配置确认 `ScatterNumberTransactions >= 100`、黄至红总净额配色和原始散点度量值。M5 源稿另有两个无实际条件的筛选项，M7 候选的散点图仅保留一条有效门槛。

M7 候选将文本框由约 290 px 扩为 436 px，M7 的桌面回执记录 12 pt 同屏可读。建议沿用候选所用原稿。以下短稿供 M8 在实际缩放下仍看到截断时使用，保留两条发现、全部原数字及管理动作。M2 本轮为只读核对，未独立运行 Windows Desktop 或确认屏幕显示。[M7 复验和截图](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/ee32e6acda8305007d503813802e07a040e59766/workspaces/R7_Integration/M7_Full_Integration_Receipt.md)

## 可选一屏短稿（122 词）

```text
The chart compares transaction count and average pre-tax amount for 70 categories with at least 100 transactions. Bubble colour runs from yellow to red as net spend rises.

Restaurants had the most transactions (5,268), averaging $81.71 for $430,473.22 in net spend. Lodging had fewer than half as many transactions (2,166), averaged $300.77 and had the highest net spend ($651,478.39). Sample restaurant documentation and check lodging charges against travel approvals and negotiated rates.

Miscellaneous publishing and printing had the highest average ($450.72), but its 172 transactions generated only $77,524.34 in net spend. Sample its invoices and approvals separately. Use the chart to prioritise review, then confirm findings against invoices, approvals and refunds.
```
