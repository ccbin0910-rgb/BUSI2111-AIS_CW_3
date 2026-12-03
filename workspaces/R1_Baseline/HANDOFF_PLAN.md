# M1 基线收尾交接计划与回执采纳

发起方：M1 / role/M1。输入版本为**本文件所在的固定提交**（转发时使用完整提交链接，不以可变分支地址代替）。同提交中的 [PBIX](v0_Baseline_Inspected.pbix) SHA-256：`721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b`。

M1 已完成本轮基线验证；本计划不代表其他成员已收到消息或已签收。未指定组内截止时间。

## 已接收：M2 数据对账

- 固定来源：[M2 f525e815](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/tree/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation)，核对 KPI_Calculation_Spec.md、recompute_m2.py 及该分支 20261201_2113_M2 独立对账日志。
- 输入：M1 `94081a527e810a0236cf5873dcca6a48bc20de00` 的原始导出 CSV。TRANSACTIONS_full.csv Git blob SHA-256：`d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56`。
- 实际方法：按 Git blob 原字节取出固定导出，重跑上述固定 M2 脚本；输出 [M2_Receipt_Verification.json](M2_Receipt_Verification.json)。七类 checks 均为空差异：全局、类别、航空、财年员工、超限员工、国家、散点资格。
- 结论：**采纳** M2 数据对账。49,008 笔、464 人、6,876,303.63 税前总额，航空合格员工 198/362/348，财年超限 10 人，散点资格 70 类均一致。M1 本次重跑是接收核对，独立来源是 M2 发布成果；不据此声称完成 Excel 成品全面审计或 Windows 独立验收。
- 交回 M2：本次页面 USA 行数证据及 TAX 保存后元数据可用于更新其交接记录，无需重复做相同原始 CSV 对账。M2 后续接收 M3–M6 成品视觉对象仍按其职责执行。

## 已采纳 / 待补测：M6 国家范围与钻取

- 接收人：M6 / role/M6 / workspaces/R6_P7；回执由 M1 登记，M7/M8 继续集成及独立验收。
- 固定输入：M6 提交 `c8b2b85647db8580573b1b7789fba8396110f2eb`；`v1_P7.pbix` SHA-256 `493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468`。
- 决定：M1 采纳 M6 的两国默认采购页与全公司两月比较页设计，以及 M6 在其 Desktop 上记录的交互结果。原备用页的 USA 页面筛选和旧钻取入口已在 M6 副本清理。详细逐项结果及证据出处见 [M1_D3_Receipt_M6_P7.md](M1_D3_Receipt_M6_P7.md)。
- 补测：本机 Power BI Desktop `2.160.1151.0`（64 位）可打开 M1 基线，但拒绝打开固定 M6 PBIX；复制详细信息返回 `MashupValidationError`，未给出具体查询或内层异常。M6 回执记录相同 Desktop 版本，故根因尚不能判定为版本不兼容或文件损坏。失败截图见 Evidence/14。M1 没有刷新、编辑或保存 M6 文件。M6 提交证据可采纳；旧 M6 源稿的本机重放仍受阻。M7 八页候选已在本机成功打开，并完成全公司、INT、四月、按钮往返和状态保留，见 [候选本机实测回执](M1_M7_Desktop_Receipt.md)。M7 八页候选模型已由 M1 静态抽检，结果见 [M7_Candidate_Model_Spotcheck.json](M7_Candidate_Model_Spotcheck.json)；这不是 Desktop 交互复测。不得把未执行的交互或跨机验收写成 PASS。

## 待回执：M8 独立打开基线

- 接收人：M8 / role/M8 / workspaces/R8_UAT；基线回执交 M1，后续成品验收交 M7。
- 原因：独立第二台 Windows 打开不由 M1 本机核验替代。
- 输入：本计划同提交的 PBIX、Saved_Baseline_Verification.json、M2 计算口径。
- 步骤：下载固定提交文件并核对 SHA-256；在另一台 Windows Power BI Desktop 打开，记录版本；不刷新原作者路径的数据源；核对 8 页、49,008 行、464 个员工、税前总额 6,876,303.63、TAX 两位小数及三个 ID 字段不汇总；确认无临时验证视觉对象和地图。
- 回传：在 M8 目录写设备/版本、来源提交与哈希、逐项实测结果、截图及未测范围，追加 SQL 日志并校验。当前 NOT_RUN。此项仅是基线接收，不等同于最终作业全套 U01–U12 通过。

## 给其他下游成员的使用说明

M3/M4/M5 在本人目录复制该基线开展指定题目；M7 人工集成各成员独立副本，不能通过 Git 合并 PBIX 二进制。P1–P5 原空白画布仍是起始基线，视觉构建由相应成员完成。M1 的静态 P6 定义检查不替代 M5 的成品图表与分析验收。

## M1 本轮关闭条件

- 页面 USA 实测、截图、撤销临时表：已完成。
- 保存后所有数据、DAX、Power Query 与原件一致：已完成，11 项检查通过（含 TAX 格式检查）。
- TAX 为 0.00、ID 不汇总、8 页及无地图/临时表：已完成。
- 文档状态修正、M2 回执采纳、正式交接计划：已完成。
- M6 D3 范围决定：已采纳 M6 固定提交与其 Desktop 证据；旧 M6 源稿本机重放未完成，弹窗错误码为 `MashupValidationError`、具体根因未确定；M7 八页候选的静态模型抽检和本机 D3 核心交互已完成。
- 外部依赖：M8 跨机回执、旧 M6 源稿打开问题的处置、组长 D5 全组实名映射仍待处理，不标成已完成，也不妨碍发布本次有边界的 D3 回执。
