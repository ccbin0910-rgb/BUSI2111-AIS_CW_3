# M2 复核回执：M3 P1–P3 交付（2026-12-02）

复核人：M2（macOS）。分支：`role/M2`。接收人：M3、M7。  
整体状态：`PARTIAL`。CSV 数值、排序及 PBIX 内嵌数据、度量值和页面配置检查通过。Power BI Desktop 显示和导出来源尚未独立验证。

## 固定输入

- [M3 交付提交 d95d82c](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/d95d82ca4917ce37e441d7decb133b185d67a0ca) 和 [原交接计划](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/d95d82ca4917ce37e441d7decb133b185d67a0ca/workspaces/R3_P1_P3/HANDOFF_PLAN.md)。
- [M1 基线 b910c966](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/b910c966ace096a7b970737e1e0260100275e9d3)。基线 PBIX SHA-256 为 `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b`。原始交易 CSV SHA-256 为 `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56`。
- [M2 对账工作簿 f525e81](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx)。以 `Overview` 和 `P2-P3 Categories` 为独立对照。

## 文件标识和换行差异

| M3 文件 | 固定 Git 提交的 SHA-256 | 与交接计划比对 |
| --- | --- | --- |
| `v1_P1_P3.pbix` | `3b52fc0b1b6f20998d67aed8a91969ba30c9f411db7dc870911709f42640340e` | 一致，ZIP 成员 CRC 检查通过 |
| `P2_Desktop_Export.csv` | `4d44358fea9ede1c9473a46df09985bf4a686135a32847b2f338e3c941298c91` | 仅还原为 CRLF 即得到计划值 `70eb86d3f9e65cc7e91b3b60f018691bd02836d3843e164a90d18b034efb75c4` |
| `P3_Desktop_Export.csv` | `4053f1043f5d6bd239d87e08b11e7ea60860ca3d5a2bfe214f9c9d797ff21f69` | 仅还原为 CRLF 即得到计划值 `89d0f1b8e79a43c1b7b778e5227a0cc67fc275adbafe2aad7e809e4e05e51439` |

两份 CSV 在 Git 提交中均为 LF。仓库的 `.gitattributes` 对 CSV 使用 `text=auto`。仅将换行从 LF 转为 CRLF 即可逐字节命中交接计划的原始哈希，因此本次差异可归因于换行转换。转发 GitHub 固定链接时，可同时保留上表中两个版本的哈希。M2 未改动源文件。

## 数值与排序

从 M1 固定提交的 49,008 行，以 Python `Decimal` 按 `CATEGORY` 重新汇总带正负号的税前 `AMOUNT`，再和 M2 工作簿、M3 两份桌面导出及两份离线预期表逐类比较。M3 的两份离线预期 CSV 哈希与其 JSON 记录一致。

| 检查 | 实际结果 | 状态 |
| --- | --- | --- |
| P1 四项基准 | **49,008** 笔、总支出 **$6,876,303.63**、笔均 **$140.31**、持卡人 **464**。原始数据复算、M2 工作簿和 M3 内嵌交易数据一致 | 数据通过，卡片实际渲染未测 |
| P2 | 220 个唯一类别，无缺失、重复或额外类别。逐类金额差 **$0.00**，合计 **$6,876,303.63**。按金额降序，220 个位置与工作簿和 M3 预期表一致 | CSV 通过 |
| P3 | 220 个唯一类别，合计 **49,008** 笔、**$6,876,303.63**。逐类笔数和金额无差异，笔均四舍五入到分后无差异。未舍入笔均最大绝对差约 **$1.67 × 10⁻¹³**。按笔数降序，220 个位置与工作簿和 M3 预期表一致 | CSV 通过 |
| 并列排序 | 两份 CSV 均无同值类别位置差异。PBIX 只指定主排序字段，桌面重新排序后同值内部次序仍未独立验证 | 已记录 |

[逐类对账与排序对照 CSV](M3_P2_P3_Category_Comparison.csv) 含全部 220 个类别。差异列按 **M3 − M2** 计算，顺序以 1 为起点。

## PBIX 内嵌模型和页面配置

1. 用 PBIXRay 0.15.5 在 macOS 只读提取 M1 基线和 M3 交付的 `TRANSACTIONS`，按交易号对齐。**49,008 行 × 11 列逐值及字段类型一致**。M3 基线工作副本与 M1 基线 PBIX 的 SHA-256 相同。
2. 从 M3 PBIX 的模型直接读出四个新增度量值。它们与 `P1_P3_Measures.dax` 一致，分别为 `COUNTROWS(TRANSACTIONS)`、`SUM(TRANSACTIONS[AMOUNT])`、总额除以交易数、`DISTINCTCOUNT(TRANSACTIONS[EMPID])`。原有三个 Scatter 度量值的表达式保持一致。
3. 从 PBIX 的 `Report/definition/` 读内部配置。P1 有四张卡，两张表分别在 P2、P3。P2 绑定类别和总支出，按支出降序。P3 绑定类别、笔数、总支出和笔均，按笔数降序。报告没有保存的全局筛选谓词，P1–P3 无保存的页面筛选，视觉对象只有字段筛选占位项，无实际筛选谓词。
4. P4–P7 的页面和视觉对象定义与 M1 基线一致，包括 P7 备用页原有的 USA 钻取条件。该条件未参与本次 P1–P3 核对。

## 结论与待办

- **M3 可采纳本次 P2/P3 数值、排序以及 PBIX 模型／配置检查。** 没有发现需要因本次数值对账而修复的问题。两份 CSV 需注明 Git 版和 Windows 原导出对应的换行及哈希。
- **M7 可按固定哈希接收该 PBIX 作为 P1–P3 集成输入。** M3 本轮跳过截图，M2 未在 Windows Power BI Desktop 打开文件运行。因此，卡片实际显示、表格渲染与桌面再次导出的一致性留给 M7/M8。集成时以 P1 四项基准及 P2/P3 逐类对照验收。整体保持 `PARTIAL`。
