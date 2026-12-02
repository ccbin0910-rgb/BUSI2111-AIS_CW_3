# M7 集成回执｜M3 的 P1–P3

分支 `role/M7`，接收人 M3，后续独立验收人 M8。P1–P3 候选稿通过本机检查，发布经 M7 成员确认。

## 固定输入

| 来源 | 输入与 SHA-256 |
| --- | --- |
| [M1 `b910c96`](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/b910c966ace096a7b970737e1e0260100275e9d3) | `v0_Baseline_Inspected.pbix` · `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` |
| [M3 `d95d82c` 交接计划](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/d95d82ca4917ce37e441d7decb133b185d67a0ca/workspaces/R3_P1_P3/HANDOFF_PLAN.md) | `v1_P1_P3.pbix` · `3b52fc0b1b6f20998d67aed8a91969ba30c9f411db7dc870911709f42640340e` |
| [M2 `f525e81` 对账工作簿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx) | `Reconciliation_Workbook.xlsx` · `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |
| [M2 `953cfbd` 复核回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/953cfbdc7cebc5afe103d91eb428672c1fe477a1/workspaces/R2_Reconciliation/M3_P1_P3_Review_Receipt.md) | 采纳已通过的 220 类对账、排序和模型检查。M2 回执列出的桌面显示缺口由 M7 补查。 |

M3 的两份 CSV 在 GitHub 中为 LF，恢复 CRLF 后均精确命中交接单的原始 SHA-256。M7 使用原样下载的 CSV 对账。来源 PBIX 和 M1 集成前备份保存在本地 `local_inputs/`，可按上表固定版本重新取得。

## 集成方法与结果

比较 M3 源文件和 M1 基线后，确认 M3 在基线上增加 P1–P3 六个原生视觉对象与四个度量值。采用 M3 的独立副本作为本轮候选底稿。P4–P7 的页面与视觉定义逐字节匹配 M1。Power BI Desktop 2.160.1151.0 中将 P1 两个大数卡片设为完整数字显示，拉宽平均金额卡片以显示完整标题，并将 P1 保存为打开时的起始页。

[M7 P1–P3 候选 PBIX](v1_M7_P1_P3_Integrated_Candidate.pbix) SHA-256 `55d5bcf8456a2c2ec46ddee2c82768e1a9342d464e4eda76d88fea67d62b5397`。

| 项目 | 实测结果 | 证据 |
| --- | --- | --- |
| P1 | 桌面可见四张卡片分别为 49008、6,876,303.63、140.31、464。保存后重新打开的 Desktop 本地引擎复算一致，未舍入笔均为 140.309819417238。 | [P1 桌面截图](Evidence/P1_Desktop.jpg) |
| P2 | 桌面表按总金额降序，首行 HOTELS/MOTELS/INNS/RESORT 为 651,478.39，合计 6,876,303.63。M3 导出和 M7 重开的本地引擎查询各 220 类，逐类金额与 M2 一致。 | [P2 桌面截图](Evidence/P2_Desktop.jpg) |
| P3 | 桌面表按笔数降序，首行 EATING PLACES, RESTAURANTS 为 5268 笔，全表总计 49008 笔、6,876,303.63，笔均 140.31。M3 导出和 M7 本地引擎查询各 220 类，逐类笔数、金额和按分四舍五入的笔均与 M2 一致。M3 两份导出与 M2 排序位置全部一致。 | [P3 桌面截图](Evidence/P3_Desktop.jpg) |
| 模型和筛选 | 4 个新增度量的表达式与 M3 DAX 一致，3 个原有 Scatter 度量保持一致。M7 保存后模型二进制与 M3 相同，49,008 × 11 个交易数据值和关键列属性等于 M1。在所比对的 M4 `88a3136`、M5 `da28006`、M6 `c8b2b85` 版本中，4 个新增度量均无同名。P1–P3 无实际应用的视觉级、页面级或报表级筛选，八页零地图。 | [静态及数值复核](Evidence/P1_P3_Static_and_M2_Reconciliation.json) |

## 签收边界

建议 M3 采纳 P1–P3 集成回执及屏幕证据。M7 对当前电脑完成三页渲染检查，对重新打开的候选稿完成本地分析引擎复算。P2/P3 的 220 类核对使用 M3 的视觉导出和 M7 的引擎 DAX 查询。通过候选稿视觉菜单重新导出整表的操作留给 M8。M8 还需跨机验证，完整 P4–P7 集成和交件验收属于后续轮次。候选稿的 P7 备用页仍带起始模板原有的 USA 钻取条件，完整集成应采用已复核的 M6 页面并另测。

SQL 日志按仓库 schema 校验通过。使用 [M3 固定版本的仓库检查器](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/d95d82ca4917ce37e441d7decb133b185d67a0ca/scripts/verify_cw3_repo.py) 检查候选稿，零失败，P7 备用页条件产生一条提醒。全仓检查的两项失败也在干净的 M7 基线复现，分别为课程对齐文档中的八个本机 D 盘链接和缺少一项 Antigravity 归档忽略规则。
