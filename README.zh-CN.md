# 王柯人 (Keren Wang)

[English](README.md) · [个人网站](https://my1ab.fyi/zh) · [Google Scholar](https://scholar.google.com/citations?user=JcM2vQ4AAAAJ&hl=en) · [功能图导览](docs/visual-guide.md) · [已核验下载](docs/downloads.md) · [全部仓库](https://github.com/Patr1ck2005?tab=repositories)

四川大学物理学（强基计划）2023 级本科生，工作聚焦于**非厄米微纳光子学**与**AI 原生科研基础设施**。

- **光子学研究**：已发表期刊论文 10 篇，另有 1 篇 **Physical Review Letters** 唯一一作已接收（LS20692），第一／共同第一作者成果覆盖 *PRL*、*Nature Communications*、*Opto-Electronic Advances*（封面）、*Laser & Photonics Reviews*、*Nano Letters* 与 *ACS Photonics*（另有 7 篇稿件在审）。
- **AI for Science 与科研基础设施**：搭建连接大模型、多机算力调度、显式认知状态管理与全波物理验证的可复现科研系统。

---

## 核心公开作品

### 1. AI 原生科研基础设施
| 仓库 | 说明 |
|---|---|
| [research-state](https://github.com/Patr1ck2005/research-state) | 面向 Agent 的多课题研究状态规范，显式区分“作者原意／作者确认／实测原始数据／Agent 推断／待核”五级认知状态，附五视图 [在线科研全景 Demo](https://patr1ck2005.github.io/research-state/demo/)。 |
| [rcn](https://github.com/Patr1ck2005/rcn) | **Research Compute Network**：多机共享计算调度、容错恢复、可追溯运行清单与成员客户端。 |

### 2. 光子学与科学计算工具链
| 仓库 | 说明 |
|---|---|
| [eigenmode-analysis](https://github.com/Patr1ck2005/eigenmode-analysis) | 模式无关的复本征模路径／网格追踪、候选分组、偏振分析与诊断工具。 |
| [plot-foundation](https://github.com/Patr1ck2005/plot-foundation) & [plot-workflows](https://github.com/Patr1ck2005/plot-workflows) | 可复用的论文级科学绘图原语与能带、品质因子、偏振、多切片自动化出图工作流。 |
| [campaign-data](https://github.com/Patr1ck2005/campaign-data) | 参数扫描 CSV／TXT 数据集的覆盖率审计、重叠冲突检查、合并与拆分工具。 |
| [gds-layout-kit](https://github.com/Patr1ck2005/gds-layout-kit) & [MyOptics](https://github.com/Patr1ck2005/MyOptics) | 光子器件参数化 GDS 版图生成／核验工具与数值波动光学传播实验库。 |

---

## 科研工具链架构

```mermaid
flowchart LR
    A[物理问题与假设] --> B[research-state: 显式认知状态追踪]
    B --> C[rcn: 多机仿真计算调度]
    C --> D[campaign-data & eigenmode-analysis]
    D --> E[plot-foundation / plot-workflows]
    E --> F[可验证图表与论文]
```

[工具体系介绍](docs/tools-overview.zh-CN.md) · [三分钟双语字幕导览](docs/demo/research-tools-tour.mp4) · [已核验软件下载](docs/downloads.md)

![独立生成的光场、解析分支与数据覆盖合成数值示例](docs/assets/portfolio-overview.png)

*以上为由[附带代码](scripts/render_overview.py)生成的合成数值示意，属于数学示例，并非未发表研究结果或性能测试。各公开仓库独立维护其适用边界、许可证与已验证算例。*

---

<details>
<summary><strong>更多公开仓库（AI 探索性实验、交互演示与历史归档）</strong></summary>

**多 Agent 数学验证探索性实验** *(用于测试验证工作流，非个人主攻专业方向)*
- [planar-angle-endpoints](https://github.com/Patr1ck2005/planar-angle-endpoints) · [triangle-free-maxcut-stability](https://github.com/Patr1ck2005/triangle-free-maxcut-stability) — 多 Agent 结合 Lean 4 与精确整数程序的验证试验。

**交互物理、本地工具与已退役原型**
- [EM-Flow](https://github.com/Patr1ck2005/EM-Flow) · [EM-Visulization](https://github.com/Patr1ck2005/EM-Visulization) — 浏览器端电磁波交互模拟与可视化示例。
- [wechat-qq-access](https://github.com/Patr1ck2005/wechat-qq-access) · [wechat-qq-ai-panel](https://github.com/Patr1ck2005/wechat-qq-ai-panel) — 带显式会话授权边界的本地消息访问层与桌面面板。
- [clw](https://github.com/Patr1ck2005/clw) — 已退役的 Windows Agent Harness 早期原型（仅作历史留存）。
- [spirefall](https://github.com/Patr1ck2005/spirefall) · [Physics-Puzzle](https://github.com/Patr1ck2005/Physics-Puzzle) · [Golf-Exploration](https://github.com/Patr1ck2005/Golf-Exploration) · [Guandan-Intelligent](https://github.com/Patr1ck2005/Guandan-Intelligent) — 游戏与交互物理实验。

**早期课程、实验与 Fork 归档**
- [MyExperimentToolkit](https://github.com/Patr1ck2005/MyExperimentToolkit) · [cs-demo-analyzer](https://github.com/Patr1ck2005/cs-demo-analyzer) · [numerical-psychology](https://github.com/Patr1ck2005/numerical-psychology) · [PhotonicTutorials](https://github.com/Patr1ck2005/PhotonicTutorials) · [Schoolworks-ComputationalPhysics](https://github.com/Patr1ck2005/Schoolworks-ComputationalPhysics) · [FpsMaster-CS](https://github.com/Patr1ck2005/FpsMaster-CS) · [RL-CS](https://github.com/Patr1ck2005/RL-CS) · [ModernOpticsDeepDeblur](https://github.com/Patr1ck2005/ModernOpticsDeepDeblur) · [ripplegl](https://github.com/Patr1ck2005/ripplegl) · [chaos-battle](https://github.com/Patr1ck2005/chaos-battle)。

</details>

---

## 联系与合作

欢迎围绕 **AI for Science／科研基础设施**、**微纳光子学／计算光学研发** 开展科研合作、研究实习或具体技术问题交流。

- 邮箱：`patrickwkr200555@outlook.com`
- 网站：[my1ab.fyi](https://my1ab.fyi/zh)
- Google Scholar：[Keren Wang](https://scholar.google.com/citations?user=JcM2vQ4AAAAJ&hl=en)
