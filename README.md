# 100 Days of PCIe

> 从宏观到细节，100 个 session 系统掌握 PCIe 架构、LTSSM/PHY、Transaction/Data Link 和 UVM 验证。

**对外课程 · 100 sessions · 20 weeks · 从宏观到细节 · 讲清楚才算学会**

## 课程定位

这是一个 100 sessions 的 PCIe 学习仓库：从拓扑/配置空间/TLP 到 PHY/LTSSM、Data Link、UVM 验证和 capstone；每天有主题、产出和 git 提交入口。

这不是“资料合集”，而是一门可以跟着学、也可以拿去讲的课。每节课都按同一标准交付：

> **一句话定义 → 一张图 → 一个机制 → 一个反例/常见坑 → 一个验证点/断言 → 一个 lab → 一个小测。**

当前版本：**v0.1**（100 天计划 + 100 天 workbook + Day 001 样板 lesson/slides/quiz；其余按 [`ROADMAP.md`](ROADMAP.md) 逐步补齐）。

## 适合谁

- 数字芯片验证/设计工程师（1–3 年经验），做过 IP/子系统，想把 PCIe 架构、PHY/LTSSM、Transaction/Data Link 和 UVM 验证系统化，并能讲给别人听。
- 想准备平头哥、壁仞、字节、理想等高速接口/互连验证岗位面试的人；
- 想通过“讲给别人听”来检验自己是否真的学会的人。

## 先修要求

- 数字电路基础、Verilog/SystemVerilog、UVM 基础、至少一个 IP/子系统验证项目；不要求先学完 PCIe。
- 能读英文 spec；不会的内容可以查，但不要跳过。

## 100 个 session 之后你应该能

- 画出 PCIe 拓扑、分层、配置空间、TLP/DLLP 和 LTSSM 的完整地图
- 解释 Detect→Polling→Configuration→L0、L0s/L1/L2、Recovery、equalization
- 讲清 TLP/DLLP、ACK/NAK/replay、flow control、completion、MSI/MSI-X、AER
- 写出 LTSSM/Data Link 相关断言、覆盖点和 1 个可运行 lab
- 用 30–60 秒回答 PCIe 架构/PHY/LTSSM/验证高频面试题

## 课程形式

- **100 sessions = 20 weeks × 5 sessions/week**。周末复盘、补 lab、上传 GitHub。
- 每个 session：**20–30 分钟讲解 + 1 张图 + 1 个 lab/小测 + 3 个面试问答**。
- 每节课材料：`lessons/`（讲师讲义）、`slides/`（Marp/PPT）、`quizzes/`（小测+答案）、`notes/`（学员 workbook）、`labs/`（动手实验）。
- 可以录成 10–15 分钟视频；也可以做直播/内部分享。讲稿标准见 [`TEACHING_GUIDE.md`](TEACHING_GUIDE.md)。

## 课程结构

| Phase | Weeks | 主题 | 重点 |
|---|---|---|---|
| 1 | Weeks 1–4 | 系统与协议地图 | 拓扑/分层/配置空间/TLP/DLLP |
| 2 | Weeks 5–8 | PHY / LTSSM | 编码、LTSSM、PIPE、equalization、bring-up |
| 3 | Weeks 9–11 | Transaction / Data Link 深入 | Completion、flow control、MSI/MSI-X、AER、PM、Gen3–6 |
| 4 | Weeks 12–17 | 验证与系统 | UVM、LTSSM/Data Link/Transaction 验证、RTL/FPGA、CXL |
| 5 | Weeks 18–20 | 项目 / 面试 / Capstone | 项目、模拟面试、capstone、发布 |

## 课程材料

| 材料 | 路径 | 说明 |
|---|---|---|
| 课程大纲 | [`SYLLABUS.md`](SYLLABUS.md) | 先修 / 目标 / 20 周安排 / 评估 |
| 100 天计划 | [`PLAN.md`](PLAN.md) | 20 周 × 5 sessions，每天主题和 artifact |
| 讲师指南 | [`TEACHING_GUIDE.md`](TEACHING_GUIDE.md) | 怎么讲、怎么录、怎么提问、怎么检查“讲清楚” |
| 评估标准 | [`ASSESSMENT.md`](ASSESSMENT.md) | 周测 / lab / capstone / 口头答辩 |
| 讲师讲义 | [`lessons/day-001.md`](lessons/day-001.md) | 样板课；其余按 ROADMAP 补齐 |
| 幻灯片 | [`slides/day-001.md`](slides/day-001.md) | Marp 格式样板 |
| 小测 | [`quizzes/day-001.md`](quizzes/day-001.md) | 5 题 + 答案样板 |
| 学员 workbook | [`notes/day-001.md`](notes/day-001.md) | 每天填写的学习工作台 |
| 进度 | [`PROGRESS.md`](PROGRESS.md) | 100 个 checkbox |
| 资源 | [`resources.md`](resources.md) | spec / 书 / GitHub / lab |
| 路线图 | [`ROADMAP.md`](ROADMAP.md) | v0.1 → v1.0 内容生产计划 |
| 更新记录 | [`CHANGELOG.md`](CHANGELOG.md) | 课程版本变化 |

## 怎么学

1. 读 [`SYLLABUS.md`](SYLLABUS.md) 和 [`PLAN.md`](PLAN.md)。
2. 打开 `lessons/day-001.md` 先看讲解，再用 `notes/day-001.md` 做自己的笔记。
3. 做 `quizzes/day-001.md` 的小测，再完成 `labs/` 里的本周 artifact。
4. 每天提交：`./scripts/commit_day.sh 1 "..."`。
5. 每周找一个“讲给同事/朋友听”的机会：能不看稿讲 10 分钟，才算过。

## 怎么教

- 先用 2 分钟讲“今天解决什么问题”，再给图，再进机制。
- 讲完每个概念，停 30 秒问一个“为什么/不这样会怎样”。
- 最后用 3 道小测检查听众，而不是问“听懂了吗”。
- 录课后回看：有没有一页超过 3 个新概念？有没有一张图？有没有一个反例？
- 详细流程见 [`TEACHING_GUIDE.md`](TEACHING_GUIDE.md)。

## 每天上传 GitHub

```bash
# 在仓库根目录，自动标记进度 + commit + push
./scripts/commit_day.sh 1 "PCIe 全景"

# 或手动
git add .
git commit -m "day-001: USB 全景"
git push
```

## 远端仓库

```bash
git remote -v
# origin  git@github.com:coding2world/100-days-pcie.git
```

首次推送（GitHub 上先建空仓库，不要勾 README）：

```bash
git push -u origin main
```

如果使用 HTTPS：

```bash
git remote set-url origin https://github.com/coding2world/100-days-pcie.git
```

更详细的建仓步骤见 [`docs/GITHUB_SETUP.md`](docs/GITHUB_SETUP.md)。

## 资料与延伸


- [`resources.md`](resources.md)：完整清单
- [`DAILY_WORKFLOW.md`](DAILY_WORKFLOW.md)：每天时间盒和提交规范

## 许可证

- 课程内容（`lessons/`、`slides/`、`notes/`、`diagrams/`、README 等文字与图）：**CC BY-NC-SA 4.0** — 见 [`LICENSE`](LICENSE)
- 代码示例与脚本（`scripts/`、`labs/` 中的代码）：**MIT** — 见 [`LICENSE-CODE`](LICENSE-CODE)

> 注：GitHub 的自动许可证识别对 CC BY-NC-SA 4.0 可能显示为 “Other”；以 `LICENSE` 文本为准，代码许可见 `LICENSE-CODE`。

署名：`coding2world / 100 Days of PCIe`，并附原仓库链接。  
免费用课、非商业教学、内部分享可以；**禁止直接搬运整套课程去卖**；商业使用请联系作者。

## 反馈

- 发现错误：开 issue，写清“哪一天/哪一节/哪一句 + 你的依据（spec 章节/页码）”。
- 想贡献：先看 [`CONTRIBUTING.md`](CONTRIBUTING.md)。
- 课程原则：**spec first，lab second，输出 third，讲清楚 fourth。**
