INSERT INTO agent_handoff_logs (
 entry_file, created_at, machine_id, member_role, branch_or_worktree, ai_tool,
 ai_usage_scope, task_summary, decision_rationale, evidence_refs, assumptions_added,
 files_changed, verification_status, verification_detail, blocking_or_open, next_handoff_note
) VALUES (
  '20261201_2030_CODEX_seminar_m1_evidence.sql',
  '2026-12-01T20:30:17+08:00',
  'Windows-local',
  'SYS',
  'agent/codex -> main (shared report)',
  'OpenAI Codex',
  '校验 M1 新交付的固定基线，按完整 CSV 逐行复算金额、类别、国家、退款与财年指标；修订报告和共享规范。',
  '更新 20261201_2017_CODEX_lab_seminar_crosscheck.sql 与辅助提交 5746193 的证据截止点：保留书面对照，补入刚发布的 M1 实数及钻取区说明。',
  '始终区分课堂原文、M1 的桌面证据、本报告的 CSV 复算与成员本人签收。税前示例、航空精确类别和国家枚举已有数据证据，P7 的实机钻取仍待复测。',
  'main 基线 01b87cf9ce70b547d158179f7cbc47165899125c；role/M1 94081a527e810a0236cf5873dcca6a48bc20de00 的 Model_Baseline_Freeze.md、Evidence/、Data_Verification.json 及 Baseline_Summary_Exports/TRANSACTIONS_full.csv（SHA-256 d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56）。指南 pp.1–6、评分表 p.1、Lab pp.5–17 与整理版纪要的来源见本报告。',
  '按 M1 的原件哈希和既有缓存解释本批数据；采用税前金额，对角色签收和后续 UAT 保留本人实测。',
  'README.md | 00_先读我_总览与待核实清单.md | 01_指南深度解析与批判性对比报告.md | 02_最终版PowerBI架构蓝图与技术规范.md | 03_八人傻瓜式分工SOP与AI_Prompt手册.md | 05_AI思考约束边界_课程对齐Prompt.md | Assessment 3 中文解析与实施方案.md | Assessment 3 Lab Seminar交叉校验报告.docx | handoff_logs/entries/20261201_2030_CODEX_seminar_m1_evidence.sql',
  'PARTIAL',
  '本轮逐行聚合 49,008 行、11 列、464 人。税前 6,876,303.63，税额 30,284.84，含税 6,906,588.47。USA 47,791、INT 1,217；精确航空退款员工 348/362/198；财年超限 10 人、散点门槛 70 类。基线副本与原件 SHA 相符。已查阅四张 M1 桌面查询截图，Word 原生打开并检查四页及 12 个固定证据文件链接。最终 DOCX SHA-256 61e22fa7e0c5b8f530da6211f94b4e0ee384d723ae3ce5d4fa84f2286683e4d1。',
  'M1 列属性截图和 TAX 格式重开、M2 正式对账、M6 钻取入口、M8 跨机与 D4/D5 尚待相应成员完成。本轮未执行 Power BI Desktop 交互或 Moodle 上传。',
  'M2 从 94081a5 的源行独立签收；M6 对比直接打开和钻取到 P7 备用页；M8 按 U08/U10/U12 核对。正式报告和共享规范集成到 main，成员基线通过固定提交引用。'
);
