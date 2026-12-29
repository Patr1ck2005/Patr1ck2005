<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-zh-dark.svg">
  <img src="docs/assets/hero-zh-light.svg" width="100%" alt="王柯人（Keren Wang）。非厄米微纳光子学与 AI 原生科研基础设施。PRL 唯一一作已接收，已发表 10 篇加已接收 1 篇，7 篇在审，四川大学物理学，2027 级直博拟录取。">
</picture>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="https://my1ab.fyi/zh">个人网站</a> ·
  <a href="https://scholar.google.com/citations?user=JcM2vQ4AAAAJ&hl=en">Google Scholar</a> ·
  <a href="docs/visual-guide.md">功能图导览</a> ·
  <a href="docs/downloads.md">已核验下载</a> ·
  <a href="https://github.com/Patr1ck2005?tab=repositories">全部仓库</a>
</p>

四川大学物理学（强基计划）2023 级大四（2027 级直博拟录取），工作聚焦于**非厄米微纳光子学**与 **AI 原生科研基础设施**。

**光子学研究。** 已发表期刊论文 10 篇，另有 1 篇 **Physical Review Letters** 唯一一作已接收（LS20692）。6 篇第一／共同第一作者成果覆盖 *PRL*、*Nature Communications*、*Opto-Electronic Advances*（封面）、*Laser & Photonics Reviews*、*Nano Letters* 与 *ACS Photonics*。另有 7 篇稿件在审。

**科研基建与科学可视化。** 按“物理量 × 参数空间”解耦计算物理工作流，构建高校课题组机主可控的互助算力网络，将完整期刊级科学绘图思维工程化，并探索面向 Agent 时代的规范化软件发布方式。

<sub>头图是一个严格结果。对 E² = (k<sub>x</sub> + iγ)² + k<sub>y</sub>²，Re E 的等值线是椭圆（蓝），Im E 的等值线是双曲线（红）。两族曲线共焦，焦点正是两个例外点。</sub>

## 核心公开作品

<table>
<tr>
<td width="54%">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Patr1ck2005/research-state/main/docs/images/terrain-dark.png">
  <img src="https://raw.githubusercontent.com/Patr1ck2005/research-state/main/docs/images/terrain-light.png" width="100%" alt="科研全景在线演示，以领域地形展示虚构课题">
</picture>

</td>
<td width="46%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/research-state">research-state</a></h3>
<p>两个重点并行推进。</p>
<p><strong>看清大量并发课题。</strong>科研全景提供 5 个视图、渐进披露、短奏折收件箱与变化回放，让研究者几秒定位关键进展与待决项。</p>
<p><strong>发布规范，而非写死的成品。</strong>探索 AI 时代的新分发模式。仓库发布给 Agent 读的规范，由各自的 Agent 在异构本地数据上长出定制工具。</p>
<p><a href="https://patr1ck2005.github.io/research-state/demo/"><strong>打开在线 Demo</strong></a>（课题均为虚构）</p>

</td>
</tr>
</table>

<table>
<tr>
<td width="54%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/rcn">rcn</a></h3>
<p><strong>Research Compute Network。</strong>面向高校课题组的互助算力网络，每台机器始终由机主控制。</p>
<p>成员共享闲置 PC 算力，自主设预算，随时暂停排空。运行支持容错恢复与结果哈希溯源，并提供 Agent CLI。</p>
<p>科学定义仍归原课题独立维护。</p>

</td>
<td width="46%">

<a href="https://github.com/Patr1ck2005/rcn"><img src="https://github.com/Patr1ck2005/rcn/releases/download/v0.15.0-alpha.1/rcn-overview-demo.png" width="100%" alt="RCN 控制台总览，机器与任务均为合成演示数据"></a>

</td>
</tr>
</table>

### 科学绘图思维体系与光子学工具链

<table>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/plot-foundation">plot-foundation</a> + <a href="https://github.com/Patr1ck2005/plot-workflows">plot-workflows</a></h3>
<a href="https://github.com/Patr1ck2005/plot-workflows"><img src="https://raw.githubusercontent.com/Patr1ck2005/plot-workflows/main/docs/assets/showcase/hero.png" width="100%" alt="共用同一参数路径的能带、Q 与偏振合成示例"></a>
<p><strong>将整套期刊级科学绘图思维工程化。</strong>严格解耦原始数据维度与可视化视图，拒绝用显示插值修饰粗网格。配色由物理意义驱动（光强黑白、红蓝二分、同色深浅）。排版错落有致，按终稿栏宽实寸直出。标注去框，就地直标并沿曲线弯排，配合结构缩略图与跨面板同源联动。</p>

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/campaign-data">campaign-data</a> + <a href="https://github.com/Patr1ck2005/eigenmode-analysis">eigenmode-analysis</a></h3>
<a href="https://github.com/Patr1ck2005/eigenmode-analysis"><img src="https://raw.githubusercontent.com/Patr1ck2005/eigenmode-analysis/public-release/docs/assets/showcase/hero.png" width="100%" alt="本征模候选追踪前后的合成示例，缺失采样保持缺失"></a>
<p><strong>针对科研前期离散、非规整的探索任务。</strong><code>campaign-data</code> 以纯标准库只读审计扫参覆盖与网格冲突。<code>eigenmode-analysis</code> 做模式无关的复本征模路径／图追踪，显式保留缺失采样，不强行插值掩盖。</p>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/MyOptics">MyOptics</a></h3>
<a href="https://github.com/Patr1ck2005/MyOptics"><img src="https://raw.githubusercontent.com/Patr1ck2005/MyOptics/main/docs/showcase/gaussian-propagation.png" width="100%" alt="用 MyOptics 计算的高斯光束传播合成示例"></a>
<p><strong>CUDA/CuPy GPU 加速的傅里叶光学库。</strong>标量 Fresnel／严格角谱传播、矢量 Richards–Wolf 聚焦、多层膜 TMM。</p>

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/gds-layout-kit">gds-layout-kit</a></h3>
<a href="https://github.com/Patr1ck2005/gds-layout-kit"><img src="https://raw.githubusercontent.com/Patr1ck2005/gds-layout-kit/main/docs/showcase/layout-overview.png" width="100%" alt="由导出 GDS 回读渲染的参数化圆环、焊盘与对准标记"></a>
<p><strong>参数化 GDSII 版图生成与导出回读核验。</strong>核对包围盒、面积、多边形数与配套预览，明确区分于代工厂 DRC。</p>

</td>
</tr>
</table>

## 科研工具链架构

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/architecture-zh-dark.svg">
  <img src="docs/assets/architecture-zh-light.svg" width="100%" alt="四层架构。全景：research-state。算力：rcn。物理计算：MyOptics、gds-layout-kit、campaign-data 与 eigenmode-analysis。成图：plot-foundation 与 plot-workflows。">
</picture>

<sub>箭头表示概念上的交接关系。各公开仓库独立维护其适用边界、许可证与已验证算例。</sub>

[工具体系介绍](docs/tools-overview.zh-CN.md) · [三分钟双语字幕导览](docs/demo/research-tools-tour.mp4) · [已核验软件下载](docs/downloads.md)

## 绘图原则的实际样子

![三个联动的合成面板，分别为涡旋干涉图样、例外点处的本征值分支与扫参覆盖矩阵](docs/assets/portfolio-overview.png)

**a**，一对相反的光学涡旋与倾斜参考波干涉。下方截线穿过两个涡旋核心，条纹对比度在核心处消失。**b**，2×2 非厄米模型的本征值分支在例外点相接，未采样区间保持断开。**c**，**b** 所属的完整扫描，每个网格点画成一格，缺失采样与冲突重复直接可见。

<sub>以上为由<a href="scripts/render_overview.py">附带代码</a>生成的合成数值示意，属于数学示例，并非未发表研究结果或性能测试。</sub>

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
