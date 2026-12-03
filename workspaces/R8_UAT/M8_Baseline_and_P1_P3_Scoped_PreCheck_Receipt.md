# M8 阶段实测回执｜M1 基线与 M7 P1–P3 候选稿（PARTIAL）

- **接收成员与分支**：M8 / `role/M8`
- **当前状态**：`PARTIAL`（本机已完成 `v0` 与 `v1_M7_P1_P3` 的 **SHA-256 核验、PBIR 静态检查、Power BI Desktop 实机打开与多视图真实截图、P1 卡片目视核对、P3 全量 220 类及 P2 52 类实时桌面渲染数据与 M2 工作簿零偏差对账**；尚未完成的仅剩：P2 中间段行需最终在交互界面点保存整表 CSV、`Save As` 系统原生文件对话框受沙箱 UIPI 隔离限制、以及等待 M7 合入 P4–P7 后的完整 `U01`–`U12`）。
- **本机实测环境**：Windows；`D:\bin\PBIDesktop.exe` 版本 **`2.160.1151.0`**（`26.11`）。本机不存在 `D:\.codex\worktrees` 目录；**是否为不同于 M7 集成机的另一台 Windows 电脑，仍需由 M8 成员本人确认**（不在此代为宣称跨机 `U11` 已闭环）。

---

## 1. 固定输入来源与 SHA-256 核验（PASS）

| 文件 | 来源固定提交 | 实测 SHA-256（与上游声明一致） |
| --- | --- | --- |
| `v0_Baseline_Inspected.pbix` | [M1 `b910c96`](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/b910c966ace096a7b970737e1e0260100275e9d3) | `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` |
| `v1_M7_P1_P3_Integrated_Candidate.pbix` | [M7 `f3789d2`](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/f3789d21a3a515e7fdb78e7f12f1f62951955bb3) | `55d5bcf8456a2c2ec46ddee2c82768e1a9342d464e4eda76d88fea67d62b5397` |
| `Reconciliation_Workbook.xlsx` | [M2 `f525e81`](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/f525e815ac090e09356561952ca2df3a45f93547) | `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |
| 12 份 Moodle 原件 | `source_manifest.json`（当前分支） | 12/12 字节数与 SHA-256 全部一致，未修改 |

---

## 2. M1 基线 `v0_Baseline_Inspected.pbix` 桌面实测结果（PASS — 局部基线）

通过 `D:\bin\PBIDesktop.exe`（`2.160.1151.0`）实机打开副本（未点击刷新数据源）并截取窗口实景：

| 检查项 | 状态 | 实测观测与截图证据 |
| --- | --- | --- |
| 8 个页签与第 8 页钻取条件 | **PASS** | 底部完整显示 `Problem 1` 至 `Problem 7 (if needed)` 共 8 页；第 8 页筛选器窗格存在 `COUNTRY 等于 USA` 钻取筛选。证据：[v0_Page8_USA_Filter.png](Evidence/v0_Page8_USA_Filter.png) |
| 起始空白页与无临时表 | **PASS** | `Problem 1` 画布为空白起始状态，无临时测试视觉对象。证据：[v0_Page1_Baseline.png](Evidence/v0_Page1_Baseline.png) |
| 表格行数与 `TAX` 两位小数 | **PASS** | 表格视图状态栏实测显示 `表: TRANSACTIONS (49,008 行)`；`TAX` 列显示两位小数（`0.00`）。证据：[v0_TableView_49008.png](Evidence/v0_TableView_49008.png) |
| 模型视图字段汇总属性 | **PASS** | 模型视图 `TRANSACTIONS` 表可见仅 `AMOUNT`、`TAX` 带有 `Σ`，`EMPID` 等字符列无 `Σ`（`Don't summarize`）。证据：[v0_ModelView.png](Evidence/v0_ModelView.png) |
| 零地图与静态定义 | **PASS** | [M8_Static_Verification.json](M8_Static_Verification.json) 确认 8 页 `0` 个地图控件。 |

---

## 3. M7 阶段候选稿 `v1_M7_P1_P3_Integrated_Candidate.pbix` 桌面实测结果（PARTIAL — 限 P1–P3）

| 检查项 | 状态 | 实测观测与证据 |
| --- | --- | --- |
| 默认打开页与 P1 四张卡片渲染 | **PASS** | 实机打开默认落在 `Problem 1`；4 张卡片清晰显示 `49008`、`6,876,303.63`、`140.31`、`464`，无缩写、无标题截断，页面与全局筛选器为空。证据：[v1_P1_Desktop.png](Evidence/v1_P1_Desktop.png) |
| P2 表格渲染、降序与实时对账 | **PARTIAL** | 桌面实机渲染首行 `HOTELS/MOTELS/INNS/RESORT 651,478.39`、总计 `6,876,303.63`；通过 UIA 抓取实时渲染的 **52 个类别行（前 26 + 末 26）+ 总计** 对账 [M2 工作簿](local_inputs/Reconciliation_Workbook.xlsx) 零偏差且按总额降序。因虚拟滚动窗口在中间段停止且 Win32 另存为对话框受 UIPI 隔离未自动保存整表 CSV，余下中间类别仍需从最终集成稿由菜单导出整表核对。证据：[v1_P2_Desktop.png](Evidence/v1_P2_Desktop.png)、[P2_M8_Live_Grid.csv](Evidence/P2_M8_Live_Grid.csv) |
| P3 表格渲染、降序与全量 220 类对账 | **PASS** | 桌面实机渲染首行 `EATING PLACES, RESTAURANTS 5268 | 430,473.22 | 81.71`、总计 `49008 | 6,876,303.63 | 140.31`；通过 UIA 滚动抓取 **全部 220 个唯一类别 + 总计行**，由 [reconcile_m8_live_grids.py](reconcile_m8_live_grids.py) 对照 M2 工作簿逐类比对：**缺失 0、多余 0、笔数/金额/笔均偏差 0、按笔数降序一致**。证据：[v1_P3_Desktop.png](Evidence/v1_P3_Desktop.png)、[P3_M8_Live_Grid.csv](Evidence/P3_M8_Live_Grid.csv)、[M8_Live_Grid_Reconciliation.json](Evidence/M8_Live_Grid_Reconciliation.json) |
| 表格视图行数与模型一致 | **PASS** | 表格视图状态栏实测 `表: TRANSACTIONS (49,008 行)`，`TAX` 为 `0.00`；PBIR 确认 P4–P7 与 `v0` 逐字节一致，8 页 `0` 地图。证据：[v1_TableView_Desktop.png](Evidence/v1_TableView_Desktop.png) |

---

## 4. 尚未执行与阻塞说明

1. **P4–P7 全部 `NOT_RUN`**：`v1_M7_P1_P3_Integrated_Candidate.pbix` 尚未合入 M4(P4–P5)、M5(P6)、M6(P7)，M8 无法开展 `U05`–`U08`、`U10` 及完整 `U11`–`U12`。具体催办项见 [M8_阻塞催办清单_待各成员完成项.md](M8_阻塞催办清单_待各成员完成项.md)。
2. **跨机独立性确认**：请确认当前这台 Windows 电脑是否不同于 M7 集成机；待 M7 交付完整 `GroupNo_dataanalytics.pbix` 后，须在该独立 Windows 电脑上从头复验 `U01`–`U12`（含菜单 `Export data` 导出 P2 全部 220 类）。
