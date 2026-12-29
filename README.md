<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-dark.svg">
  <img src="docs/assets/hero-light.svg" width="100%" alt="Keren Wang (王柯人). Non-Hermitian nanophotonics and AI-native research infrastructure. Sole first-author PRL accepted, 10 published papers plus 1 accepted, 7 under review, SCU Physics 2027, incoming Ph.D.">
</picture>

<p align="center">
  <a href="README.zh-CN.md">中文</a> ·
  <a href="https://my1ab.fyi/en">Website</a> ·
  <a href="https://scholar.google.com/citations?user=JcM2vQ4AAAAJ&hl=en">Google Scholar</a> ·
  <a href="docs/visual-guide.md">Visual guide</a> ·
  <a href="docs/downloads.md">Downloads</a> ·
  <a href="https://github.com/Patr1ck2005?tab=repositories">All repositories</a>
</p>

Physics undergraduate (Sichuan University, Class of 2027, incoming Ph.D.) working at the intersection of **non-Hermitian nanophotonics** and **AI-native scientific research infrastructure**.

**Photonics research.** 10 published journal papers and 1 accepted **Physical Review Letters** (sole first author, LS20692). 6 first or co-first-author works span *PRL*, *Nature Communications*, *Opto-Electronic Advances* (Cover), *Laser & Photonics Reviews*, *Nano Letters* and *ACS Photonics*. 7 more manuscripts are under review.

**Research infrastructure and visualization.** I decouple computational physics into "quantities × parameter spaces", design lab compute sharing that leaves owners in control, codify journal-grade visualization principles, and explore agent-readable specs as a new way to publish research tools.

<sub>The header is an exact result. For E² = (k<sub>x</sub> + iγ)² + k<sub>y</sub>², contours of Re E are ellipses (blue) and contours of Im E are hyperbolas (red). Both families share the two exceptional points as foci.</sub>

## Featured work

<table>
<tr>
<td width="54%">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Patr1ck2005/research-state/main/docs/images/terrain-dark.png">
  <img src="https://raw.githubusercontent.com/Patr1ck2005/research-state/main/docs/images/terrain-light.png" width="100%" alt="Research Atlas demo showing fictional topics as a terrain of research fields">
</picture>

</td>
<td width="46%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/research-state">research-state</a></h3>
<p>Two parallel focuses.</p>
<p><strong>See dozens of topics at once.</strong> A Research Atlas with five lenses, progressive disclosure, a short-brief inbox and change playback.</p>
<p><strong>Publish the spec, not the software.</strong> An experiment in AI-era publishing. The repository ships agent-readable specs, and each user's agent grows a customized tool on local data.</p>
<p><a href="https://patr1ck2005.github.io/research-state/demo/"><strong>Open the live demo</strong></a> (all topics fictional)</p>

</td>
</tr>
</table>

<table>
<tr>
<td width="54%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/rcn">rcn</a></h3>
<p><strong>Research Compute Network.</strong> Mutual compute sharing for research groups, with every machine under its owner's control.</p>
<p>Lab members pool idle PCs, set explicit budgets, and pause or drain when they choose. Runs leave traceable manifests and recover from faults. A personal Agent CLI is included.</p>
<p>Scientific definitions stay with the source projects.</p>

</td>
<td width="46%">

<a href="https://github.com/Patr1ck2005/rcn"><img src="https://github.com/Patr1ck2005/rcn/releases/download/v0.15.0-alpha.1/rcn-overview-demo.png" width="100%" alt="RCN console overview with synthetic demo machines and jobs"></a>

</td>
</tr>
</table>

### Visualization methodology and photonics toolchain

<table>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/plot-foundation">plot-foundation</a> + <a href="https://github.com/Patr1ck2005/plot-workflows">plot-workflows</a></h3>
<a href="https://github.com/Patr1ck2005/plot-workflows"><img src="https://raw.githubusercontent.com/Patr1ck2005/plot-workflows/main/docs/assets/showcase/hero.png" width="100%" alt="Synthetic band, Q and polarization panels sharing one parameter path"></a>
<p><strong>A complete journal-grade visualization philosophy, as code.</strong> Intrinsic data space is separated from its views, with no deceptive display interpolation. Color follows physics. Layouts are compact, asymmetric and rendered at final column width. Labels sit frameless on the curves, beside structure thumbnails and cross-panel linked views.</p>

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/campaign-data">campaign-data</a> + <a href="https://github.com/Patr1ck2005/eigenmode-analysis">eigenmode-analysis</a></h3>
<a href="https://github.com/Patr1ck2005/eigenmode-analysis"><img src="https://raw.githubusercontent.com/Patr1ck2005/eigenmode-analysis/public-release/docs/assets/showcase/hero.png" width="100%" alt="Synthetic eigenmode candidates before and after tracking, with missing samples left missing"></a>
<p><strong>Built for irregular exploratory scans.</strong> <code>campaign-data</code> audits sweep coverage and mesh conflicts, read-only and with zero dependencies. <code>eigenmode-analysis</code> offers schema-neutral eigenmode tracking along paths and graphs, and explicitly preserves missing observations.</p>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/MyOptics">MyOptics</a></h3>
<a href="https://github.com/Patr1ck2005/MyOptics"><img src="https://raw.githubusercontent.com/Patr1ck2005/MyOptics/main/docs/showcase/gaussian-propagation.png" width="100%" alt="Synthetic Gaussian beam propagation computed with MyOptics"></a>
<p><strong>GPU Fourier optics on CUDA/CuPy.</strong> Scalar Fresnel and exact angular-spectrum propagation, vector Richards–Wolf focusing, and multilayer TMM.</p>

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/Patr1ck2005/gds-layout-kit">gds-layout-kit</a></h3>
<a href="https://github.com/Patr1ck2005/gds-layout-kit"><img src="https://raw.githubusercontent.com/Patr1ck2005/gds-layout-kit/main/docs/showcase/layout-overview.png" width="100%" alt="Parametric rings, pads and alignment marks rendered from an exported GDS file"></a>
<p><strong>Parametric GDSII with read-back checks.</strong> Exports are read back to compare bounds, area and polygon counts, with matching previews. This is distinct from foundry DRC.</p>

</td>
</tr>
</table>

## How the stack fits together

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/architecture-dark.svg">
  <img src="docs/assets/architecture-light.svg" width="100%" alt="Four layers. Panorama: research-state. Compute: rcn. Physics: MyOptics, gds-layout-kit, campaign-data and eigenmode-analysis. Figures: plot-foundation and plot-workflows.">
</picture>

<sub>Arrows show conceptual handoffs. Each public repository independently documents its own scope, license and verified examples.</sub>

[How the tools fit together](docs/tools-overview.md) · [Three-minute captioned tour](docs/demo/research-tools-tour.mp4) · [Verified package downloads](docs/downloads.md)

## The plotting principles, applied

![Three linked synthetic panels showing a vortex interference pattern, eigenvalue branches at an exceptional point and a scan coverage matrix](docs/assets/portfolio-overview.png)

**a**, Two opposite optical vortices interfere with a tilted wave. The cut below passes through both cores, where fringe contrast vanishes. **b**, Eigenvalue branches of a 2×2 non-Hermitian model meet at an exceptional point. The unsampled interval stays open. **c**, The scan behind **b**, one flat cell per grid point, with missing samples and conflicting duplicates in plain sight.

<sub>Synthetic numerical illustrations generated from the <a href="scripts/render_overview.py">included source</a>. These are mathematical examples, not unpublished research results or benchmarks.</sub>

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
