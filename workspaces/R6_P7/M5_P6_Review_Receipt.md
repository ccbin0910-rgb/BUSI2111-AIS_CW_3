# M6 给 M5、M2、M7 的 Problem 6 互审回执

2026-12-03，成员六在 Windows Power BI Desktop 2.160.1151.0 x64 打开 M5 固定副本。**采纳散点图数据及两条英文发现。原文件的 12pt 右栏需要滚动。在 M6 的排版试验副本上，保留 245 词和 12pt 后可在一屏读完。** 请 M7 将此做法用于集成候选，并在自己的显示设置下重开复点。[正式 P6 来源][p6] · [原版首屏](Evidence/50_P6_M6_Reopened.jpg) · [试排首屏](Evidence/53_P6_M6_Layout_Trial.jpg)

## 固定输入

以下 SHA-256 按 Git 提交中的文件字节计算。M6 的逐类复核使用 M1 全量数据，M2 的工作簿用于交叉核对。

| 输入 | 提交 | SHA-256 |
| --- | --- | --- |
| [M5 的 P6 成品][p6] | `da28006` | `7febcde6c68ce4b01867753099b26f9d5da16e28bda9d0d01413df082c6d49f7` |
| [M5 的 Desktop 散点导出][m5csv] | `da28006` | `b402f98bf206874a7269dddd2f749523c4f74a5318025635be47d6e80cc0f0f6` |
| [M5 的 70 类预期表][expected] | `da28006` | `10547e301e882a29408b32f5af009dfccb87b4fa8e5bb9de5aa59b09f3d4c99e` |
| [M5 的两条英文发现][narrative] | `da28006` | `6091713e03d3962a8f7a93f8a4714fc71649dc5e98663434d115a6e6916c0223` |
| [M1 原始逐笔 CSV][raw] | `b910c96` | `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56` |
| [M2 对账工作簿][workbook] | `f525e81` | `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |

## 数值与英文

按银行入账日覆盖 2017-03-01 至 2018-11-30、两国全期。从 M1 的 49,008 行按原始 `CATEGORY` 对 220 个类别分组，以交易行计数，以带符号税前 `AMOUNT` 计算净额和笔均。按至少 100 笔筛选后，70 类合计 **45,299 笔、$5,936,678.40**。

M6 从本次重开的模型通过 ADOMD 执行 DAX，以原有三个 `Scatter*` 度量逐类导出。70 个类别名、整数笔数及精确到美分的净额和显示笔均，与逐笔复算、M5 的两份 CSV、M2 工作簿 `P6-P7 Evidence!A4:E73` 各自一致。Git 中的 CSV 使用 LF 行尾，SHA-256 为 `ee048051daf241edcab593a301ba8420c57f0f45644362a6c8cca8da23aa5329`。Windows 原始导出使用 CRLF，SHA-256 为 `36dd3d36c59a465533443fd020e4e9c5425b272e6cca78c16e402e405fba1a4c`。[M6 本次重开导出](Evidence/P6_M6_Reopened_Scatter.csv)

| 在 70 类中的位置 | 原始类别 | 笔数 | 笔均 | 净额 |
| --- | --- | ---: | ---: | ---: |
| 笔数最多 | EATING PLACES, RESTAURANTS | 5,268 | $81.71 | $430,473.22 |
| 净额最高 | HOTELS/MOTELS/INNS/RESORT | 2,166 | $300.77 | $651,478.39 |
| 笔均最高 | MISCELLANEOUS PUBLISHING AND PRINTING | 172 | $450.72 | $77,524.34 |

**采纳。** 第一条发现区分高频凭证抽查和高金额差旅审批。第二条用印刷类说明高笔均可以与较小支出总额并存，建议定向核发票和审批。图上点的笔数、笔均及按总净额着色与这两条发现吻合。M6 在实机悬停印刷类别复点了 172 笔与 $450.72。抽取成品文本框正文，内容与 M5 英文粘贴稿一致，按仓库口径为 **245 词**，低于 P6 独立的 600 词上限。[印刷类别实测](Evidence/51_P6_M6_Tooltip.jpg)

## 12pt 显示与集成操作

1. **复现原件。** M6 的显示器为 2560×1440，Desktop 最大化窗口图像为 2560×1392，报表适应页面显示 153%。进入 `Problem 6 Analysis`，首屏到第二条发现中段即截断。向下滚动能读到最后一句 `before drawing conclusions.`。本回执截图直接取自占位提示已移除的固定成品。[原件首屏](Evidence/50_P6_M6_Reopened.jpg) · [原件滚动至末段](Evidence/52_P6_M6_Text_End.jpg)
2. **在 M7 候选中试排。** 在 Desktop 的“格式 → 常规 → 属性”调整散点图与文本框。1280×720 画布上，M6 试排保存的散点图为 `X 9.16 / Y 0 / W 763.68 / H 678.61`，右栏为 `X 780.70 / Y 0 / W 499.30 / H 678.61`。只接受整数时可设散点图 `9 / 0 / 764 / 679`、右栏 `781 / 0 / 499 / 679`。在同一窗口、同一 153% 缩放，245 词首句和末句在同一屏内可读。保存前后已核对查询、筛选定义、正文和 Arial 12pt 格式。[M6 独立试排](Evidence/53_P6_M6_Layout_Trial.jpg)
3. **需补测。** M7 在候选稿上记录 Desktop 版本、显示分辨率、报表缩放，并保存同时可见首句和末句的截图。复点印刷类工具提示及 70 类门槛，再把候选固定提交和哈希交 M8 做 U07、U10、U11。M2 可引用本次逐类证据审定英文。M5 可凭本回执登记互审结果。

**筛选器处置。** 当前散点图的有效筛选为 `ScatterNumberTransactions >= 100`。`CATEGORY` 和 `ScatterAverageAmount` 各有一张“全部”卡，两者均无筛选谓词。M5 在 `1921283` 已记录恢复到原哈希并保留这两张卡。M6 在恢复后的同字节副本重开，并复核了 70 类。若 M7 在候选中调整卡片，应重开候选、重导 70 类并比较数值。[M5 的处置日志][filter]

[p6]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/da28006a1b8b0e898772ca74ebbc4eb2b7cd6a70/workspaces/R5_P6/v1_P6.pbix
[m5csv]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/da28006a1b8b0e898772ca74ebbc4eb2b7cd6a70/workspaces/R5_P6/P6_Scatter_Desktop_Export.csv
[expected]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/da28006a1b8b0e898772ca74ebbc4eb2b7cd6a70/workspaces/R5_P6/P6_Scatter_Expected_70.csv
[narrative]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/da28006a1b8b0e898772ca74ebbc4eb2b7cd6a70/workspaces/R5_P6/P6_Analysis_Text_EN.md
[raw]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv
[workbook]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx
[filter]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/1921283938ebad4ff2206f8dc4ed4f977f139007/handoff_logs/entries/20261203_1345_M5_filter_todo_closed.sql
