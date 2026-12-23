# Syllabus — 100 Days of PCIe

## 课程信息

- 形式：100 sessions / 20 weeks × 5 sessions
- 单 session：90–120 分钟（讲授 20–30 min + 阅读/图/笔记 30–40 min + lab/小测 20–30 min）
- 目标：系统掌握 + 能讲清楚 + 能动手验证，不是“100 天成为专家”
- 语言：中文（保留英文术语）

## 适合谁

1–3 年数字验证/设计工程师；想把 PCIe 架构、PHY/LTSSM、Transaction/Data Link 和验证系统化并对外讲清楚。

## 先修

数字电路基础、Verilog/SystemVerilog、UVM 基础、一个 IP/子系统验证项目。

## 学习成果

- 画出 PCIe 拓扑、分层、配置空间、TLP/DLLP 和 LTSSM 的完整地图
- 解释 Detect→Polling→Configuration→L0、L0s/L1/L2、Recovery、equalization
- 讲清 TLP/DLLP、ACK/NAK/replay、flow control、completion、MSI/MSI-X、AER
- 写出 LTSSM/Data Link 相关断言、覆盖点和 1 个可运行 lab
- 用 30–60 秒回答 PCIe 架构/PHY/LTSSM/验证高频面试题

## 20 周安排

| Phase | Weeks | 主题 | 重点 |
|---|---|---|---|
| 1 | Weeks 1–4 | 系统与协议地图 | 拓扑/分层/配置空间/TLP/DLLP |
| 2 | Weeks 5–8 | PHY / LTSSM | 编码、LTSSM、PIPE、equalization、bring-up |
| 3 | Weeks 9–11 | Transaction / Data Link 深入 | Completion、flow control、MSI/MSI-X、AER、PM、Gen3–6 |
| 4 | Weeks 12–17 | 验证与系统 | UVM、LTSSM/Data Link/Transaction 验证、RTL/FPGA、CXL |
| 5 | Weeks 18–20 | 项目 / 面试 / Capstone | 项目、模拟面试、capstone、发布 |

完整每天计划见 [`PLAN.md`](PLAN.md)。

## 评估

- 每周小测（10 题，来自每日 quiz）
- 每周 lab artifact（代码/图/断言/报告）
- 期末 capstone（Week 18–20）
- 口头答辩：**不看稿讲 10 分钟**，并回答 3 个追问

详见 [`ASSESSMENT.md`](ASSESSMENT.md)。

## 教师材料

- [`TEACHING_GUIDE.md`](TEACHING_GUIDE.md)：讲课/录课/提问/作业
- [`lessons/day-001.md`](lessons/day-001.md)：样板课
- [`slides/day-001.md`](slides/day-001.md)：样板幻灯片
- [`quizzes/day-001.md`](quizzes/day-001.md)：样板小测
