# Keren Wang (王柯人)

[中文](README.zh-CN.md) · [Website](https://my1ab.fyi/en) · [Google Scholar](https://scholar.google.com/citations?user=JcM2vQ4AAAAJ&hl=en) · [Visual Guide](docs/visual-guide.md) · [Downloads](docs/downloads.md) · [All Repositories](https://github.com/Patr1ck2005?tab=repositories)

Physics undergraduate (Sichuan University, Class of 2027) working at the intersection of **non-Hermitian nanophotonics** and **AI-native scientific research infrastructure**.

- **Photonics Research**: 10 published journal papers + 1 accepted **Physical Review Letters** (sole first author, LS20692), with 6 first/co-first-author works across *PRL*, *Nature Communications*, *Opto-Electronic Advances* (Cover), *Laser & Photonics Reviews*, *Nano Letters*, and *ACS Photonics* (plus 7 manuscripts under review).
- **AI for Science & Research Infrastructure**: Building reproducible infrastructure connecting LLMs, multi-machine compute scheduling, explicit epistemic state tracking, and full-wave physics verification.

---

## Featured Work

### 1. AI-Native Research Infrastructure
| Repository | Focus |
|---|---|
| [research-state](https://github.com/Patr1ck2005/research-state) | Agent-readable specification for tracking multi-topic research with explicit epistemic status (`author intent`, `verified data`, `agent inference`, `unverified`) and a 5-lens [live Research Atlas demo](https://patr1ck2005.github.io/research-state/demo/). |
| [rcn](https://github.com/Patr1ck2005/rcn) | **Research Compute Network**: multi-machine compute scheduling, fault recovery, traceable run manifests, and an owner-controlled member client for scientific jobs. |

### 2. Photonics & Scientific Computing Toolchain
| Repository | Focus |
|---|---|
| [eigenmode-analysis](https://github.com/Patr1ck2005/eigenmode-analysis) | Schema-neutral eigenmode path/grid tracking, candidate grouping, polarization analysis, and diagnostics. |
| [plot-foundation](https://github.com/Patr1ck2005/plot-foundation) & [plot-workflows](https://github.com/Patr1ck2005/plot-workflows) | Reusable publication-grade scientific plotting primitives and analysis-to-figure workflows (bands, Q-factors, polarization, multi-slice views). |
| [campaign-data](https://github.com/Patr1ck2005/campaign-data) | Inspection, coverage auditing, conflict detection, and merging for parameter-scan datasets. |
| [gds-layout-kit](https://github.com/Patr1ck2005/gds-layout-kit) & [MyOptics](https://github.com/Patr1ck2005/MyOptics) | Parameterized GDS layout generation/inspection for photonic devices and numerical wave-optics propagation utilities. |

---

## Architecture of the Research Stack

```mermaid
flowchart LR
    A[Physics Problem & Hypotheses] --> B[research-state: epistemic tracking]
    B --> C[rcn: multi-machine compute scheduling]
    C --> D[campaign-data & eigenmode-analysis]
    D --> E[plot-foundation / plot-workflows]
    E --> F[Verified Figures & Papers]
```

[How the tools fit together](docs/tools-overview.md) · [Three-minute captioned tour](docs/demo/research-tools-tour.mp4) · [Verified package downloads](docs/downloads.md)

![Independently generated synthetic examples of optical fields, analytical branches and data coverage](docs/assets/portfolio-overview.png)

*Synthetic numerical illustrations generated from the [included source](scripts/render_overview.py). These are mathematical examples, not unpublished research results or benchmarks. Each public repository independently documents its own scope, license, and verified examples.*

---

<details>
<summary><strong>More Repositories (Exploratory AI Experiments, Interactive Demos & Archive)</strong></summary>

**Exploratory Multi-Agent Math Verification Experiments** *(AI-driven workflow experiments, not primary research specialization)*
- [planar-angle-endpoints](https://github.com/Patr1ck2005/planar-angle-endpoints) · [triangle-free-maxcut-stability](https://github.com/Patr1ck2005/triangle-free-maxcut-stability) — experimental multi-agent Lean 4 / exact-integer verification runs.

**Interactive Physics, Local Tools & Retired Prototypes**
- [EM-Flow](https://github.com/Patr1ck2005/EM-Flow) · [EM-Visulization](https://github.com/Patr1ck2005/EM-Visulization) — interactive electromagnetic-wave exploration and visual examples.
- [wechat-qq-access](https://github.com/Patr1ck2005/wechat-qq-access) · [wechat-qq-ai-panel](https://github.com/Patr1ck2005/wechat-qq-ai-panel) — local messaging access layer with explicit authorization boundaries.
- [clw](https://github.com/Patr1ck2005/clw) — retired Windows agent harness prototype (archived for reference).
- [spirefall](https://github.com/Patr1ck2005/spirefall) · [Physics-Puzzle](https://github.com/Patr1ck2005/Physics-Puzzle) · [Golf-Exploration](https://github.com/Patr1ck2005/Golf-Exploration) · [Guandan-Intelligent](https://github.com/Patr1ck2005/Guandan-Intelligent) — game and interactive simulation experiments.

**Earlier Coursework, Experiments & Forks**
- [MyExperimentToolkit](https://github.com/Patr1ck2005/MyExperimentToolkit) · [cs-demo-analyzer](https://github.com/Patr1ck2005/cs-demo-analyzer) · [numerical-psychology](https://github.com/Patr1ck2005/numerical-psychology) · [PhotonicTutorials](https://github.com/Patr1ck2005/PhotonicTutorials) · [Schoolworks-ComputationalPhysics](https://github.com/Patr1ck2005/Schoolworks-ComputationalPhysics) · [FpsMaster-CS](https://github.com/Patr1ck2005/FpsMaster-CS) · [RL-CS](https://github.com/Patr1ck2005/RL-CS) · [ModernOpticsDeepDeblur](https://github.com/Patr1ck2005/ModernOpticsDeepDeblur) · [ripplegl](https://github.com/Patr1ck2005/ripplegl) · [chaos-battle](https://github.com/Patr1ck2005/chaos-battle).

</details>

---

## Contact & Collaboration

Open to research collaborations, **AI for Science / Research Infrastructure**, and **photonics / computational optics R&D** opportunities.

- Email: `patrickwkr200555@outlook.com`
- Website: [my1ab.fyi](https://my1ab.fyi/en)
- Google Scholar: [Keren Wang](https://scholar.google.com/citations?user=JcM2vQ4AAAAJ&hl=en)
