# 100 Days of PCIe — 100-Day Plan

> 100 sessions = 20 weeks × 5 sessions/week；周末复盘、补 lab、push。

## Phase 总览

| Phase | Weeks | 主题 | 重点 |
|---|---|---|---|
| 1 | Weeks 1–4 | 系统与协议地图 | 拓扑/分层/配置空间/TLP/DLLP |
| 2 | Weeks 5–8 | PHY / LTSSM | 编码、LTSSM、PIPE、equalization、bring-up |
| 3 | Weeks 9–11 | Transaction / Data Link 深入 | Completion、flow control、MSI/MSI-X、AER、PM、Gen3–6 |
| 4 | Weeks 12–17 | 验证与系统 | UVM、LTSSM/Data Link/Transaction 验证、RTL/FPGA、CXL |
| 5 | Weeks 18–20 | 项目 / 面试 / Capstone | 项目、模拟面试、capstone、发布 |

## 20 周计划

### Week 01 — PCIe 全景

**Phase 1 · 系统与协议地图**

**本周目标**：建立 PCIe 系统/分层/代际的完整地图。

**Sessions**

- [ ] Day 001 — [PCIe 生态/拓扑：RC/Switch/Endpoint/Bridge；与 PCI/PCIe 区别](notes/day-001.md)
- [ ] Day 002 — [分层架构：Transaction/Data Link/Physical；TLP/DLLP/Ordered Set](notes/day-002.md)
- [ ] Day 003 — [Gen1–Gen7 演进：速率、编码、带宽、FLIT/PAM4](notes/day-003.md)
- [ ] Day 004 — [配置空间/BAR/Capability 全景](notes/day-004.md)
- [ ] Day 005 — [枚举/地址映射/Route String 初步 + 周复盘](notes/day-005.md)

**本周 artifact**：PCIe 系统图 + 代际对比表

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 02 — 配置空间与枚举

**Phase 1 · 系统与协议地图**

**本周目标**：掌握配置空间、BAR、Capability、枚举流程。

**Sessions**

- [ ] Day 006 — [PCIe 配置空间头（Type0/Type1）](notes/day-006.md)
- [ ] Day 007 — [BAR/ROM/Expansion ROM、地址译码、I/O](notes/day-007.md)
- [ ] Day 008 — [Capability 链表：PM/PCIe/MSI/MSI-X/AER/ATS/SR-IOV](notes/day-008.md)
- [ ] Day 009 — [枚举流程：根总线/桥/设备号/功能号、Bus/Device/Function](notes/day-009.md)
- [ ] Day 010 — [Linux lspci/配置空间读写、枚举调试](notes/day-010.md)

**本周 artifact**：一个设备的配置空间解读 + 枚举流程

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 03 — TLP 基础

**Phase 1 · 系统与协议地图**

**本周目标**：掌握 TLP 格式/类型/路由。

**Sessions**

- [ ] Day 011 — [TLP 格式：Header/Fmt/Type/TC/Attr/Length/Requester/Completer](notes/day-011.md)
- [ ] Day 012 — [TLP 类型：MRd/MWr/Cfg/Cpl/Msg](notes/day-012.md)
- [ ] Day 013 — [地址路由/ID 路由/隐式路由](notes/day-013.md)
- [ ] Day 014 — [字节序/对齐/长度/4KB 边界/ECRC](notes/day-014.md)
- [ ] Day 015 — [周复盘：手工解析一个 TLP](notes/day-015.md)

**本周 artifact**：3 个 TLP 的逐字段解析

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 04 — Data Link

**Phase 1 · 系统与协议地图**

**本周目标**：掌握 DLLP、ACK/NAK、replay、flow control。

**Sessions**

- [ ] Day 016 — [DLLP 类型：ACK/NAK/InitFC/UpdateFC/PM](notes/day-016.md)
- [ ] Day 017 — [ACK/NAK 与 replay、seq/CREDITS](notes/day-017.md)
- [ ] Day 018 — [Flow Control：posted/non-posted/completion、credits](notes/day-018.md)
- [ ] Day 019 — [CRC/LCRC、DLLP 错误、重传](notes/day-019.md)
- [ ] Day 020 — [Data Link 验证/scoreboard/checker](notes/day-020.md)

**本周 artifact**：DLLP/ACK 时序图 + 1 个 replay 场景

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 05 — Physical Layer / 编码

**Phase 2 · PHY / LTSSM**

**本周目标**：掌握 PCIe 物理层编码、扰码、弹性缓冲。

**Sessions**

- [ ] Day 021 — [差分信号、lane、链路宽度、speed negotiation](notes/day-021.md)
- [ ] Day 022 — [8b/10b（Gen1/2）与 128b/130b（Gen3+）](notes/day-022.md)
- [ ] Day 023 — [scrambling、SKP、弹性缓冲、clock compensation](notes/day-023.md)
- [ ] Day 024 — [128b/130b sync header、block alignment](notes/day-024.md)
- [ ] Day 025 — [PAM4/FLIT/Gen6 初步](notes/day-025.md)

**本周 artifact**：编码对比表 + 物理层框图

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 06 — LTSSM 建链

**Phase 2 · PHY / LTSSM**

**本周目标**：掌握 11 状态和 Detect→Polling→Configuration→L0。

**Sessions**

- [ ] Day 026 — [LTSSM 11 状态总览](notes/day-026.md)
- [ ] Day 027 — [Detect/Polling（TS1/TS2/bit/symbol lock）](notes/day-027.md)
- [ ] Day 028 — [Configuration：lane width/lane reversal/lane numbering](notes/day-028.md)
- [ ] Day 029 — [L0、Link width/speed、equalization 初步](notes/day-029.md)
- [ ] Day 030 — [周复盘：画 LTSSM 建链流程](notes/day-030.md)

**本周 artifact**：LTSSM 状态图 + 建链时序

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 07 — LTSSM 低功耗/恢复

**Phase 2 · PHY / LTSSM**

**本周目标**：掌握 L0s/L1/L2、Recovery、Hot Reset、equalization。

**Sessions**

- [ ] Day 031 — [L0s/L1/L2、ASPM、PME](notes/day-031.md)
- [ ] Day 032 — [Recovery：触发、retrain、speed change](notes/day-032.md)
- [ ] Day 033 — [Hot Reset/Disabled/Loopback；LTSSM 异常路径](notes/day-033.md)
- [ ] Day 034 — [Equalization：Gen3/4/5 4-phase、preset/coefficient](notes/day-034.md)
- [ ] Day 035 — [LTSSM 验证/断言/覆盖](notes/day-035.md)

**本周 artifact**：LTSSM 异常路径图 + 10 条断言

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 08 — PIPE / PHY

**Phase 2 · PHY / LTSSM**

**本周目标**：理解 PCIe PIPE/PHY bring-up 和验证。

**Sessions**

- [ ] Day 036 — [PIPE 接口：信号、P0-P3、PhyStatus、Rate/Width](notes/day-036.md)
- [ ] Day 037 — [PCIe PHY 架构：PCS/PMA、SerDes、CDR](notes/day-037.md)
- [ ] Day 038 — [PHY bring-up 与常见问题](notes/day-038.md)
- [ ] Day 039 — [PHY 验证：elastic buffer/de-skew/8b10b/scrambler](notes/day-039.md)
- [ ] Day 040 — [跑 blackskyi/pcie-phy-verification / LTSSM sim](notes/day-040.md)

**本周 artifact**：PHY bring-up checklist + 1 个 sim 跑通记录

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 09 — Transaction Layer

**Phase 3 · Transaction / Data Link 深入**

**本周目标**：掌握 Completion、ordering、flow control 和 TLP 调度。

**Sessions**

- [ ] Day 041 — [Completion 语义、CplD/UR/CA/CRS](notes/day-041.md)
- [ ] Day 042 — [Ordering rules、posted/non-posted、relaxed ordering](notes/day-042.md)
- [ ] Day 043 — [Flow control/credit 机制与 TLP 调度](notes/day-043.md)
- [ ] Day 044 — [TLP 路由/ID/Requester/Completer 检查](notes/day-044.md)
- [ ] Day 045 — [周复盘：读一个 MRd/Cpl 事务](notes/day-045.md)

**本周 artifact**：MRd/Cpl 端到端时序 + 10 问答

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 10 — 中断 / 错误 / PM

**Phase 3 · Transaction / Data Link 深入**

**本周目标**：掌握 MSI/MSI-X、AER、电源管理和错误注入。

**Sessions**

- [ ] Day 046 — [INTx、MSI、MSI-X](notes/day-046.md)
- [ ] Day 047 — [AER：correctable/non-fatal/fatal、DPC](notes/day-047.md)
- [ ] Day 048 — [PM：L0s/L1/L2、PME、电源管理](notes/day-048.md)
- [ ] Day 049 — [SR-IOV/ATS/PRI 初步（按目标岗位取舍）](notes/day-049.md)
- [ ] Day 050 — [错误注入/恢复验证](notes/day-050.md)

**本周 artifact**：MSI-X/AER 检查清单 + 1 个错误注入场景

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 11 — Gen3 / 4 / 5 / 6

**Phase 3 · Transaction / Data Link 深入**

**本周目标**：理解高速代际的编码、equalization、FLIT/PAM4。

**Sessions**

- [ ] Day 051 — [128b/130b 与 8b/10b 对比](notes/day-051.md)
- [ ] Day 052 — [Equalization 4-phase 细节](notes/day-052.md)
- [ ] Day 053 — [FLIT/PCIe 6、PAM4、FEC](notes/day-053.md)
- [ ] Day 054 — [速率/宽度变化、训练/恢复流程](notes/day-054.md)
- [ ] Day 055 — [高速 PHY 验证关注点](notes/day-055.md)

**本周 artifact**：Gen3–6 对比表 + equalization 笔记

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 12 — 验证方法

**Phase 4 · 验证与系统**

**本周目标**：掌握 UVM/断言/覆盖率/形式化。

**Sessions**

- [ ] Day 056 — [UVM 环境：agent/sequence/scoreboard/coverage](notes/day-056.md)
- [ ] Day 057 — [TLP/DLLP checker、协议断言](notes/day-057.md)
- [ ] Day 058 — [覆盖率：功能/代码/断言/形式化](notes/day-058.md)
- [ ] Day 059 — [形式化：控制/协议/仲裁](notes/day-059.md)
- [ ] Day 060 — [参考模型/scoreboard 可信性](notes/day-060.md)

**本周 artifact**：UVM 环境草图 + 1 份验证 plan

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 13 — LTSSM 验证

**Phase 4 · 验证与系统**

**本周目标**：用断言/错误注入/调试验证 LTSSM。

**Sessions**

- [ ] Day 061 — [LTSSM 状态机断言/cover](notes/day-061.md)
- [ ] Day 062 — [错误注入：TS1/TS2、lane、equalization](notes/day-062.md)
- [ ] Day 063 — [低功耗/复位/recovery 验证](notes/day-063.md)
- [ ] Day 064 — [LTSSM 调试：卡在 Polling/Configuration](notes/day-064.md)
- [ ] Day 065 — [周复盘：LTSSM 验证 plan](notes/day-065.md)

**本周 artifact**：LTSSM 验证 plan + 10 条属性

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 14 — Data Link 验证

**Phase 4 · 验证与系统**

**本周目标**：验证 ACK/NAK/replay/credit 和错误恢复。

**Sessions**

- [ ] Day 066 — [ACK/NAK/replay/credit 验证](notes/day-066.md)
- [ ] Day 067 — [DLLP 错误/重传/顺序](notes/day-067.md)
- [ ] Day 068 — [CRC/LCRC/错误注入](notes/day-068.md)
- [ ] Day 069 — [Flow control 背压/信用](notes/day-069.md)
- [ ] Day 070 — [Data Link testplan/检查器](notes/day-070.md)

**本周 artifact**：Data Link checker/scoreboard

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 15 — Transaction 验证

**Phase 4 · 验证与系统**

**本周目标**：端到端验证 TLP/路由/Completion/配置空间。

**Sessions**

- [ ] Day 071 — [TLP parser/scoreboard](notes/day-071.md)
- [ ] Day 072 — [路由/地址/ID 检查](notes/day-072.md)
- [ ] Day 073 — [Completion/timeout/ordering](notes/day-073.md)
- [ ] Day 074 — [配置空间/BAR/枚举验证](notes/day-074.md)
- [ ] Day 075 — [周复盘：一个端到端 MRd/Cpl 用例](notes/day-075.md)

**本周 artifact**：TLP parser + 1 个端到端用例

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 16 — 系统 / RTL / FPGA

**Phase 4 · 验证与系统**

**本周目标**：从 RTL/FPGA/系统视角理解 PCIe 实现。

**Sessions**

- [ ] Day 076 — [alexforencich/verilog-pcie 结构](notes/day-076.md)
- [ ] Day 077 — [litepcie / xiongjianlan/pcie-fpga-demo 结构](notes/day-077.md)
- [ ] Day 078 — [Endpoint/Root Port 模型、DMA、BAR](notes/day-078.md)
- [ ] Day 079 — [PCIe 驱动/枚举/Linux 视角](notes/day-079.md)
- [ ] Day 080 — [FPGA/仿真环境搭建](notes/day-080.md)

**本周 artifact**：1 个 RTL/FPGA 框图 + 1 份环境笔记

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 17 — CXL（可选）

**Phase 4 · 验证与系统**

**本周目标**：理解 CXL 协议栈、设备类型、与 PCIe 的关系。

**Sessions**

- [ ] Day 081 — [CXL 生态/协议栈：CXL.io/CXL.cache/CXL.mem](notes/day-081.md)
- [ ] Day 082 — [CXL 1.1/2.0/3.0、设备类型](notes/day-082.md)
- [ ] Day 083 — [CXL 与 PCIe 的共享/差异](notes/day-083.md)
- [ ] Day 084 — [CXL 验证关注点](notes/day-084.md)
- [ ] Day 085 — [周复盘：PCIe/CXL 对比](notes/day-085.md)

**本周 artifact**：CXL 架构图 + PCIe/CXL 对比表

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 18 — 项目 / 调试

**Phase 5 · 项目 / 面试 / Capstone**

**本周目标**：完成一个可运行 capstone 的雏形。

**Sessions**

- [ ] Day 086 — [选 capstone：LTSSM sim/UVM env/PHY env](notes/day-086.md)
- [ ] Day 087 — [搭环境/跑通](notes/day-087.md)
- [ ] Day 088 — [断言/覆盖率/错误注入](notes/day-088.md)
- [ ] Day 089 — [调试/修复/回归](notes/day-089.md)
- [ ] Day 090 — [Lab report + 复盘](notes/day-090.md)

**本周 artifact**：1 个可运行项目 + lab report

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 19 — 面试冲刺

**Phase 5 · 项目 / 面试 / Capstone**

**本周目标**：高频题、模拟面试、简历 bullet。

**Sessions**

- [ ] Day 091 — [PCIe 架构/配置空间 30 问](notes/day-091.md)
- [ ] Day 092 — [LTSSM/equalization/PHY 30 问](notes/day-092.md)
- [ ] Day 093 — [TLP/DLLP/flow control 30 问](notes/day-093.md)
- [ ] Day 094 — [模拟面试 1](notes/day-094.md)
- [ ] Day 095 — [模拟面试 2 + 简历 bullet](notes/day-095.md)

**本周 artifact**：3 份模拟面试记录 + 简历 bullet

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。

### Week 20 — Capstone

**Phase 5 · 项目 / 面试 / Capstone**

**本周目标**：完成并发布 capstone，形成下一阶段路线。

**Sessions**

- [ ] Day 096 — [选题/设计](notes/day-096.md)
- [ ] Day 097 — [实现/仿真](notes/day-097.md)
- [ ] Day 098 — [报告/图](notes/day-098.md)
- [ ] Day 099 — [发布 GitHub + 简历](notes/day-099.md)
- [ ] Day 100 — [总复盘 + 下一步 CXL/UCIe](notes/day-100.md)

**本周 artifact**：capstone repo + 20 页知识库 + 发布

周末：周复盘 + 补 lab + 更新 `PROGRESS.md` + push。
