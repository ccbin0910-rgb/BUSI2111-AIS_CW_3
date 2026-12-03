# M8 独立终验台账（U01–U12）

- **工作分支**：`role/M8`
- **当前总状态**：`BLOCKED / PARTIAL` —— 已完成 `v0` 与 `v1_M7_P1_P3`（`f3789d2`）的静态核对及 Power BI Desktop（`2.160.1151.0`）实机界面截图、P3 全量 220 类实时对账与 P2 52 类实时对账；但 **P4–P7 尚未合入单文件**，完整 `U01`–`U12` 终验仍被上游阻塞。

| 用例 ID | 检查维度 | 依赖前置 | 当前状态 | 已观测证据 / 阻塞原因 |
| --- | --- | --- | --- | --- |
| `U01` | 基线与模型完整性 | M1 + M7 终版 | **PARTIAL**（基线与P1–P3版已实机打开） | 已在 Power BI Desktop `2.160.1151.0` 实机验证 `v0` 与 `v1_M7_P1_P3` 均显示 `49,008` 行、`TAX 0.00`、`EMPID` 等不汇总、8 页无临时表（见 `v0_TableView_49008.png`、`v0_ModelView.png`、`v1_TableView_Desktop.png`）；合入 P4–P7 后的终版待重测。 |
| `U02` | `D1`–`D5` 闭环核查 | 全组 + 组长 | **NOT_RUN**（阻塞中） | M1 尚未登记 M6 新版 D3 回执；**`D4`（正式组号 `GroupNo` 与 Moodle 提交要求）与 `D5`（8 人实名分工）均未闭环**。 |
| `U03` | Problem 1 基准命中 | M7 P1–P3 / 终版 | **PASS（阶段预验） / 待终版复测** | 已在 Power BI Desktop 实机截屏验证默认打开 `Problem 1`、4 张卡片清晰显示 `49008`、`6,876,303.63`、`140.31`、`464` 且无缩写与截断（[v1_P1_Desktop.png](Evidence/v1_P1_Desktop.png)）；终版合入 P4–P7 后须复测。 |
| `U04` | Problem 2 & 3 对账与排序 | M7 P1–P3 / 终版 | **PARTIAL**（P3 全量通过，P2 抽52类通过） | 实机截图确认 P2/P3 首行与总计；P3 实时抓表 **220/220 类**对照 `Reconciliation_Workbook.xlsx` 零偏差且降序；P2 实时抓表 **52 类（前26+末26）+ 总计** 零偏差且降序（[M8_Live_Grid_Reconciliation.json](Evidence/M8_Live_Grid_Reconciliation.json)），完整 P2 `Export data` 220 类 CSV 留待终版人工保存核对。 |
| `U05` | Problem 4 航空退货下钻 | M4 → M2复核 → M7集成 | **NOT_RUN**（阻塞中） | M7 候选稿中 Problem 4 仍为空白基线页，M4 `v1_P4_P5.pbix` 尚未经 M2 复核并合入 M7。 |
| `U06` | Problem 5 财年与 `OVERSPENT` | M4 → M2复核 → M7集成 | **NOT_RUN**（阻塞中） | M7 候选稿中 Problem 5 仍为空白基线页，M4 `v1_P4_P5.pbix` 尚未合入 M7。 |
| `U07` | Problem 6 散点图与筛选 | M5 → M2/M6复核 → M7集成 | **NOT_RUN**（阻塞中） | M7 候选稿中 Problem 6 仍为起始占位状态；M5 当前存在 12pt 文本框截断与 2 个空筛选器待 M7 清理，尚未合入。 |
| `U08` | Problem 7 `COUNTRY` 筛选与交互 | M6 → M1/M2/M5复核 → M7集成 | **NOT_RUN**（阻塞中） | M7 候选稿中 Page 7 仍带起始 `COUNTRY IN ('USA')` 钻取筛选（已于 `v0_Page8_USA_Filter.png` 实机观测）；M6 双页 `v1_P7.pbix` 尚待下游回执且未合入 M7。 |
| `U09` | 禁用地图全局扫描 | M7 终版 | **PARTIAL**（阶段静态通过） | 静态扫描 `v0` 与 `v1_M7_P1_P3` 均确认 `0` 个地图控件；合入 P4–P7 后的 `GroupNo_dataanalytics.pbix` 须全文件重扫。 |
| `U10` | 文本词数与数字真实性 | M5 + M6 + M2 + M7终版 | **NOT_RUN**（阻塞中） | P6/P7 尚未合入最终文件；M6 新版英文与分母尚待 M2 复核，M5 文本框截断尚待处置。 |
| `U11` | **跨机 Windows 打开复测** | M7 终版 + 设备确认 | **NOT_RUN**（阻塞中） | 完整 `GroupNo_dataanalytics.pbix` 尚未交付，且须确认本机是否为不同于 M7 集成机的另一台 Windows 电脑。 |
| `U12` | `4×25` 评分表与 Moodle 回执 | `U01`–`U11` + `D4` | **NOT_RUN**（阻塞中） | 依赖 `U01`–`U11` 全通过及 `D4` 正式组号确认、Moodle 上传与下载回开验证（指南截止 `2026-12-11 15:00`）。 |
