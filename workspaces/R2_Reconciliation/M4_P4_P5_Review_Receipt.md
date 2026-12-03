# M2 对 M4 的 P4–P5 独立复核回执

2026-12-03，macOS，`role/M2`。结论为 **采纳导出数字、内嵌度量值和保存的页面配置**。桌面交互及显示由 Windows 端实测。

## 固定输入

- [M4 原始交付 88a3136](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/88a3136954d0280e1cebde60aec61b5b985acff0)，含 `v1_P4_P5.pbix`、`P4_P5_Measures.dax` 和三份 Desktop 导出。
- [M1 逐笔数据 b910c96](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv)，CSV SHA-256 为 `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56`。
- [M2 对账工作簿 f525e81](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx)，SHA-256 为 `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272`。

| M4 文件 | Git 固定提交 SHA-256 |
| --- | --- |
| `v1_P4_P5.pbix` | `5656da3b2360547455f019379b19edd21ea4f0d071b231e7840700b6041d2a44` |
| `P4_Employees_Desktop.csv` | `35d2d3f84c6b1e600b59bd39d268555fc2f85fe4abcfd00a2187b6cc8b8a8f50` |
| `P4_Detail_Desktop.csv` | `dbb25bb410f0a781bb26b6014a966fd7b18d209326e4f1eadb1e80906dd1668c` |
| `P5_OverLimit_Desktop.csv` | `3afcc7c12d09b90e430e5e7b720e209eb8776afb11ce5d6883dbc27825767bf6` |
| `P4_P5_Measures.dax` | `9d190667e70bde0790eba40d4609efb7036513a64117e6fd2b95cad98f2a648d` |

## 逐笔复算和导出对照

**P4 航空退款。** 从原始行精确筛 `CATEGORY = AIRLINES`、税前 `AMOUNT < 0`，按员工保留至少三笔。导出、工作簿与复算一致。将导出日期中的午夜时间统一成日期后，29 条明细的交易号、商户、入账日期与退款金额逐行相符。

| EMPID | 笔数 | 退款净额 USD |
| --- | ---: | ---: |
| 348 | 20 | −5,947.20 |
| 362 | 6 | −1,109.37 |
| 198 | 3 | −4,117.21 |

198 的三笔交易为 9124、33878、33879。M7 的桌面回执也已记录点击 198 后只保留这三笔。这是 M7 提供的交互证据，M2 本轮未重放。[M7 集成回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/ee32e6acda8305007d503813802e07a040e59766/workspaces/R7_Integration/M7_Full_Integration_Receipt.md)

**P5 财年超支。** 按银行入账日取 `2017-07-01 <= DATE < 2018-07-01`，汇总每人的带符号税前金额。限额严格为大于 $50,000，超额为净支出减去 $50,000。十人的名单、总支出、超额到分和降序完全一致。CSV 未舍入值的最大尾差为 $0.00000000001。

| 顺序 | EMPID | 财年净支出 USD | OVERSPENT USD |
| ---: | --- | ---: | ---: |
| 1 | 190 | 190,484.79 | 140,484.79 |
| 2 | 327 | 86,372.71 | 36,372.71 |
| 3 | 46 | 72,779.30 | 22,779.30 |
| 4 | 77 | 64,971.42 | 14,971.42 |
| 5 | 308 | 64,947.32 | 14,947.32 |
| 6 | 66 | 61,398.04 | 11,398.04 |
| 7 | 12 | 60,031.32 | 10,031.32 |
| 8 | 270 | 52,077.08 | 2,077.08 |
| 9 | 158 | 52,020.93 | 2,020.93 |
| 10 | 141 | 51,917.47 | 1,917.47 |

## PBIX 检查与签收范围

PBIX SHA-256 与交接计划一致，ZIP CRC 检查通过。用 PBIXRay 0.15.5 按交易号对齐，原始 49,008 行 × 11 列与 M1 基线逐值及类型一致。M4 源文件及 M7 候选的四个度量值，与 M4 交付的 DAX 一致。P4 两表绑定员工、退款笔数和所需明细列。退款度量值同时限定航空、负值及员工资格。P5 表绑定员工、财年净支出和 OVERSPENT，按 OVERSPENT 降序并筛非空。没有发现需修正的金额或保存配置。

**M2 核对通过，桌面范围保留 PARTIAL。** M8 可按 M7 已发布的候选版继续独立验收，并实测员工联动、财年表显示和排序。
