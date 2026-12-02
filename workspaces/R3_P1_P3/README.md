# M3 工作目录

固定分支：`role/M3`。拟议交付：v1_P1_P3.pbix、P1–P3 导出 CSV 与截图。独立复核：M2、M8。具体步骤与验收依据见 [03 八人 SOP](../../03_八人傻瓜式分工SOP与AI_Prompt手册.md) 的 M3 章节。真实成员认领仍待 D5 确认。

在此目录保存本人工作副本、交接计划、回执和证据。跨角色交接复制 [模板](../HANDOFF_TEMPLATE.md)，记录来源固定提交、SHA-256、实际验证与未测范围；每轮实质修改追加 SQL 日志并校验。未实际执行前不得把计划写成完成。

首次让自己的 AI 接手时，按 [CW3 组员 AI 接入教程](../../AI_AGENT_ONBOARDING.md) 填写本人编号、分支、设备和固定输入版本。

## 当前 M3 本地进度（未发布）

已核对 [M1 固定基线副本](M3_Baseline_Working_Copy.pbix)及 [M2 固定口径](M3_输入接收记录.md)，已用完整交易导出生成 P2/P3 两张[离线预期表](P2_P3_Expected_Verification.json)。[P1–P3 手把手指南](M3_P1_P3_手把手操作指南.md)和 [D 盘 Power BI 安装步骤](PowerBI_D盘安装_人工步骤.md)已备好。Power BI Desktop 2.160.1151.0 已由本机成员安装到 `D:\PowerBI（MS）\bin\PBIDesktop.exe`；三页视觉、桌面 CSV 和截图仍 **NOT_RUN**。[交接计划](HANDOFF_PLAN.md)仍是草稿，尚未转发。此段只有本地文件；GitHub 远端未更新。

未来拿到 P2/P3 桌面 CSV 后，可运行 [逐类自动核对脚本](compare_p2_p3_export.py)。脚本已用正确预期表、错误金额、错误排序和 UTF-16 TSV 样本自检；真实 Desktop 导出仍 `NOT_RUN`。

四个度量值可用 [一次粘贴 DAX 查询](M3_Measures_OnePaste.dax)加入模型；用户完成界面步骤后，Codex 从保存文件与截图核验。
