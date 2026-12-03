# M5 工作目录 · Problem 6

固定分支：`role/M5`。状态：`PARTIAL / KNOWN_LIMITATION` —— 数据、散点筛选、导出比对、文本粘贴已完成；文本框 12pt 下不能一屏完整显示，两个“是(全部)”空筛选器保留，均记录为已知限制。

## 先看

- [P6_Verification_Report.md](P6_Verification_Report.md)：核验结果、Desktop 实测记录、已知限制。
- [P6_Desktop_Manual_Steps.md](P6_Desktop_Manual_Steps.md)：中文操作清单（含 M5 人工批注）。
- [P6_Analysis_Text_EN.md](P6_Analysis_Text_EN.md)：245 词英文终稿 + 数字来源表。
- [compare_p6_export.py](compare_p6_export.py)：异构导出比对脚本（`--self-test` 已通过）。
- [P6_Scatter_Expected_70.csv](P6_Scatter_Expected_70.csv)：70 个 ≥100 笔类别的期望值。
- `P6_Scatter_Desktop_Export.csv`：Desktop 导出的 70 行数据。
- `截图留证.png`：P6 页面截图（13:08，早于占位符删除）。

## 输入与文件

- `v1_P6.pbix`：从 M1 `v0_Baseline_Inspected.pbix` 复制并在 Desktop 保存；最终 SHA-256 `7febcde6c68ce4b01867753099b26f9d5da16e28bda9d0d01413df082c6d49f7`。
- 输入基线版本：`origin/role/M1` @ `b910c96`。
- M2 英文草稿：`origin/role/M2` @ `f525e81`；数字已由 M5 独立复算。

## Desktop 结果

- 散点图与 `ScatterNumberTransactions >= 100` 筛选保留；页面/报表筛选为空。
- 导出 70 行；`compare_p6_export.py` 输出 PASS（70/70 类）。
- 文本框已删除占位并粘贴 245 词正文。
- 已知限制：12pt 下正文不能一屏完整显示；两个空筛选器 `CATEGORY`、`ScatterAverageAmount` 为“是(全部)”，不排除任何值。清理待办已关闭：直接编辑 PBIX 会导致文件损坏，已回滚原版，保留原状。

## 复核人

- M2：逐项核对数字与英文稿。
- M6：核对图表可读性、Tooltip 与排版。
- M7：决定是否缩短文字或调整文本框（空筛选器保留，清理待办已关闭）。
- M8：最终跨机验收。

## 规则

具体步骤与验收依据见 [03 八人 SOP](../../03_八人傻瓜式分工SOP与AI_Prompt手册.md) 的 M5 章节。跨角色交接复制 [模板](../HANDOFF_TEMPLATE.md)，记录来源固定提交、SHA-256、实际验证与未测范围；未实际执行前不得把计划写成完成。首次让 AI 接手时，按 [CW3 组员 AI 接入教程](../../AI_AGENT_ONBOARDING.md) 填写编号、分支、设备与固定输入版本。
