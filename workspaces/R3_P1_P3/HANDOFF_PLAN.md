# M3 交接计划｜P1–P3 已交回等待 M2 核对与 M7 集成

状态：**已交付 `v1_P1_P3.pbix` 与导出 CSV（截图按成员指示跳过未附）**。发起人 M3，分支 `role/M3`。同批输入为 M1 [b910c966 基线](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/b910c966ace096a7b970737e1e0260100275e9d3) 与 M2 [f525e815 口径](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/f525e815ac090e09356561952ca2df3a45f93547)，输入哈希见 `M3_输入接收记录.md`。

关键交付物 SHA-256：
- `workspaces/R3_P1_P3/v1_P1_P3.pbix`: `3b52fc0b1b6f20998d67aed8a91969ba30c9f411db7dc870911709f42640340e`
- `workspaces/R3_P1_P3/P2_Desktop_Export.csv`: `70eb86d3f9e65cc7e91b3b60f018691bd02836d3843e164a90d18b034efb75c4`
- `workspaces/R3_P1_P3/P3_Desktop_Export.csv`: `89d0f1b8e79a43c1b7b778e5227a0cc67fc275adbafe2aad7e809e4e05e51439`

## 接收人 M2｜独立核对 P1–P3

- 问题和原因：M3 构建的页面数字及分类排名须与 M2 的独立对账零偏差。
- 输入文件及来源提交：本轮 `role/M3` 推送后的固定提交内，`v1_P1_P3.pbix`、P2/P3 桌面导出 CSV、`P2_P3_Desktop_Comparison.json`、M3 离线预期 CSV 与 `P2_P3_Expected_Verification.json`、`P1_P3_Measures.dax`、本计划（注：桌面截图按成员指示跳过未附）。
- 执行步骤与验收依据：用 M2 `Reconciliation_Workbook.xlsx` 逐类别比较 220 类金额、笔数、笔均；P1 对 49,008 / 6,876,303.63 / 140.31 / 464；检查 P2 金额降序、P3 笔数降序，记录同值排序差异和视觉筛选范围。
- 交回文件、目录与证据：在 `workspaces/R2_Reconciliation/` 写 M3 核对回执、差异表/截图与 SQL 日志；回传 M2 固定提交给 M3，结论交 M3 与 M7。M3 等待期间可做本机页面构建与自检。

## 接收人 M7｜单文件集成

- 问题和原因：P1–P3 成品必须人工并入最终单文件，PBIX 二进制不能 Git 自动合并。
- 输入文件及来源提交：M3 发布后的固定提交中 `v1_P1_P3.pbix`、DAX、截图、CSV，以及 M2 对账回执固定提交；发布前补填每个 SHA-256。
- 执行步骤与验收依据：在 M7 独立副本集成页面与度量值；核对 P1 四基准、P2/P3 220 类总数与排序、无地图和意外筛选；确认与其他角色的同名度量值不冲突。
- 交回文件、目录与证据：`workspaces/R7_Integration/` 中来源副本、集成前备份、最终候选 PBIX、实测截图、来源 SHA 和 SQL 回执。交 M3 核对、M8 独立终验。M7 等待期间可集成已收到的其他成员成果。

M3 收到回执后逐项记“采纳／需补测／待决定”。如成品尚未完成，此计划只用于准备依赖，不代表 M2/M7 已收到任务。
