# 100 Days of PCIe

> 从宏观到细节，100 个 session 系统掌握 PCIe 架构、LTSSM/PHY、Transaction/Data Link 和 UVM 验证。

这是一个 100 sessions 的 PCIe 学习仓库：从拓扑/配置空间/TLP 到 PHY/LTSSM、Data Link、UVM 验证和 capstone；每天有主题、产出和 git 提交入口。

## 适合谁

- 数字芯片验证工程师，已有 USB/接口经验，想把 PHY/PIPE/LTSSM 体系化；
- 准备面试平头哥、壁仞、字节、理想等高速接口/互连验证岗位；
- 希望每天有一个可检查的产出，而不是“收藏资料”。

## 100 个 session 之后你应该能

- 画出 PCIe 拓扑、分层、配置空间、TLP/DLLP 和 LTSSM 的完整地图
- 解释 Detect→Polling→Configuration→L0、L0s/L1/L2、Recovery、equalization
- 讲清 TLP/DLLP、ACK/NAK/replay、flow control、completion、MSI/MSI-X、AER
- 写出 LTSSM/Data Link 相关断言、覆盖点和 1 个可运行 lab
- 用 30–60 秒回答 PCIe 架构/PHY/LTSSM/验证高频面试题

## 课程结构

100 sessions = **20 weeks × 5 sessions/week**。周末做周复盘、补 lab、上传 GitHub。  
如果想把 100 sessions 压成 100 天，直接每天一个 session；如果每天只有 1 小时，建议拉长到 150 天。

| Phase | Weeks | 主题 | 重点 |
|---|---|---|---|
| 1 | Weeks 1–4 | 系统与协议地图 | 拓扑/分层/配置空间/TLP/DLLP |
| 2 | Weeks 5–8 | PHY / LTSSM | 编码、LTSSM、PIPE、equalization、bring-up |
| 3 | Weeks 9–11 | Transaction / Data Link 深入 | Completion、flow control、MSI/MSI-X、AER、PM、Gen3–6 |
| 4 | Weeks 12–17 | 验证与系统 | UVM、LTSSM/Data Link/Transaction 验证、RTL/FPGA、CXL |
| 5 | Weeks 18–20 | 项目 / 面试 / Capstone | 项目、模拟面试、capstone、发布 |

## 仓库结构

```text
100-days-pcie/
├── README.md
├── PLAN.md                 # 20 周 / 100 sessions 计划
├── PROGRESS.md             # 100 个 checkbox，完成一天勾一个
├── DAILY_WORKFLOW.md       # 每天怎么学、怎么提交
├── resources.md            # 书 / spec / GitHub / 代码 lab
├── notes/                  # day-001.md ... day-100.md
├── templates/              # 日笔记 / 周复盘 / lab report / 面试问答模板
├── labs/                   # 每周 artifact / 小实验
├── projects/               # capstone
├── diagrams/               # 自己画的图
├── qa/                     # 面试问答卡
├── scripts/
│   ├── commit_day.sh       # 标记进度 + commit + push
│   ├── mark_progress.py
│   └── progress.py
├── references/             # 参考资料 / PDF
└── .gitignore
```

## 快速开始

1. 读 [`PLAN.md`](PLAN.md)，知道 20 周怎么走。
2. 打开 [`notes/day-001.md`](notes/day-001.md)，按里面的 checklist 学。
3. 每天完成：笔记 + 图/断言/代码 + 3 个问答 + 一个 lab 步骤。
4. 提交当天：
   ```bash
   ./scripts/commit_day.sh 1 "USB 全景"
   ```
   脚本会自动把 `PROGRESS.md` 的 Day 001 勾上，并提交、推送到 `origin`。
5. 周末看 [`PROGRESS.md`](PROGRESS.md)，做周复盘，补 lab。

## 每天上传 GitHub

```bash
# 看状态
git status

# 自动标记 Day N + commit + push
./scripts/commit_day.sh 1 "USB 全景"

# 如果只想手动提交
git add .
git commit -m "day-001: USB 全景"
git push
```

## 远端仓库

本仓库默认远端：

```bash
git remote -v
origin  https://github.com/coding2world/100-days-pcie.git
```

首次推送（GitHub 上先建空仓库，不要勾 README）：

```bash
git push -u origin main
```

如果使用 SSH：

```bash
git remote set-url origin git@github.com:coding2world/100-days-pcie.git
```

更详细的 GitHub 建仓步骤见 [`docs/GITHUB_SETUP.md`](docs/GITHUB_SETUP.md)。

## 资料

- [`resources.md`](resources.md)：书 / spec / GitHub / lab
- PCIe GitHub 资源清单见 [`resources.md`](resources.md)

- [`DAILY_WORKFLOW.md`](DAILY_WORKFLOW.md)：每天的时间盒和提交规范

## 课程原则

1. **spec first**：结论以官方 spec 为准；GitHub/博客只做辅助。
2. **output driven**：每天至少一个图/断言/代码/问答，不产出不算学。
3. **one primary lab**：每个阶段只选一个主 lab，不要同时 clone 十几个仓库。
4. **own words**：笔记用你自己的话；AI 可以用来出题/审查，但不要让它替你读 spec。
5. **commit daily**：每天一个 commit，`day-XXX: ...`，让进度可见。
