# PCIe Resources

## 主线资料（以 spec 为准）

- PCI Express Base Specification（PCI-SIG；按目标岗位看 Gen3/4/5/6）
- PCI Express Card Electromechanical Specification（如涉及板级/连接器）
- CXL Specification（可选；Week 17）
- MindShare, *PCI Express Technology 3.0*（推荐主线教材）
- MindShare, *PCI Express System Architecture*（更早期、系统架构视角）

## GitHub 学习/实验仓库

| 仓库 | 类型 | 适合阶段 | 注意 |
|---|---|---|---|
| [seanhwang10/PCIe-CXL](https://github.com/seanhwang10/PCIe-CXL) | PCIe/CXL 学习笔记 | 第 1 阶段 | 个人笔记，细节以 spec 为准 |
| [kindresy/pcie_researcher](https://github.com/kindresy/pcie_researcher) | PCIe 知识库 + 学习路线 | 第 1/3 阶段 | 偏驱动/系统视角；DV 补验证视角 |
| [microarch-flow/wiki](https://github.com/microarch-flow/wiki) | PCIE Wiki | 第 1 阶段大纲 | 中文、系统视角；可当索引 |
| [Philoallandatru/spec-analyze](https://github.com/Philoallandatru/spec-analyze) | LTSSM 中文详解 | 第 2 阶段 | 个人笔记；对照 spec |
| [fakhter-uvm014/pcie-ltssm-sim](https://github.com/fakhter-uvm014/pcie-ltssm-sim) | Python LTSSM 仿真器 | 第 2 阶段 lab | Gen1–Gen4、故障注入；小仓库 |
| [blackskyi/pcie-phy-verification](https://github.com/blackskyi/pcie-phy-verification) | PCIe PHY UVM 环境 | 第 2/4 阶段 | elastic buffer/de-skew/8b10b/scrambler；小仓库 |
| [saravana-kumar-T-J-A/PCIe-Gen4-Protocol-Verification-Environment](https://github.com/saravana-kumar-T-J-A/PCIe-Gen4-Protocol-Verification-Environment) | PCIe Gen4 UVM 环境 | 第 4 阶段 | TLP/LTSSM/coverage；MIT；注意原始仓库与完整性 |
| [alexforencich/verilog-pcie](https://github.com/alexforencich/verilog-pcie) | Verilog PCIe 组件 | RTL/FPGA lab | 成熟实现，不是课程 |
| [enjoy-digital/litepcie](https://github.com/enjoy-digital/litepcie) | LitePCIe core | 端到端 lab | 需要 FPGA 环境 |
| [xiongjianlan/pcie-fpga-demo](https://github.com/xiongjianlan/pcie-fpga-demo) | PCIe + FPGA 入门项目 | 第 5 阶段 | 看全链路的小 demo |
| [enjoy-digital/usb3_pipe](https://github.com/enjoy-digital/usb3_pipe) | USB3 PIPE/PHY/LTSSM 实现 | 方法参考 | 学 PHY/LTSSM 结构时可对照 |

## 使用原则

1. 这些仓库多是个人笔记/学生项目，星数低、质量参差；**spec 与 MindShare 书是主干**。
2. 每个阶段只选 1 个主仓库 + 1 个 lab，不要同时 clone 十几个。
3. 每个结论写“出处 + 一句话理解 + 验证点/断言”。
4. 学完 USB 课程后再学 PCIe 可以复用 LTSSM/PIPE 方法，但 Transaction/Data Link 要重新学。
