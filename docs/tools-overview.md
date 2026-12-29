# From numerical observations to inspectable results

[简体中文](tools-overview.zh-CN.md) · [Project directory](../README.md)

Research software is useful when another person can understand its inputs, reproduce a small result and see where interpretation is still required. This collection focuses on that practical handoff across nanophotonics, scientific computing, visualization and AI-native research workflows.

The stack is organized into four layers with deliberately separate jobs:

- **Multi-topic overview and agent specs.** **research-state** tracks dozens of concurrent topics through a five-lens Research Atlas and tests a spec-as-software publishing model where each user's agent grows a local tool from agent-readable specifications.
- **Owner-controlled shared compute.** **rcn** (Research Compute Network) lets lab members pool idle PCs without surrendering host control, with explicit budgets, pause and drain controls, fault recovery, traceable manifests and a personal Agent CLI.
- **Decoupled physics computation.** **campaign-data** audits sweep files, coverage and mesh conflicts before analysis. **eigenmode-analysis** organizes numerical candidates along paths and parameter graphs while keeping missing observations explicit. **MyOptics** provides CUDA/CuPy GPU Fourier optics (scalar Fresnel and exact angular spectrum, vector Richards–Wolf focusing, multilayer TMM), and **gds-layout-kit** generates parametric GDSII layouts with read-back consistency checks (distinct from foundry DRC).
- **Journal-grade visualization.** **plot-foundation** renders explicit plotting specifications built around data-space and view decoupling, while **plot-workflows** connects analysis outputs to reusable publication views. The combined example generates its own mathematical data and checks the results it claims.

![A computed synthetic workflow](https://raw.githubusercontent.com/Patr1ck2005/plot-workflows/main/docs/assets/showcase/hero.png)

These curves illustrate a software workflow. They are independently defined synthetic quantities, not measured or simulated evidence for a photonic device. Tracking labels also require physical interpretation: a numerically continuous branch does not establish a unique physical identity.

Additional repositories explore interactive electromagnetic wave fields, local utility experiments and games. Their repository pages distinguish runnable software, prototypes, historical work and attributed upstream forks. The [full directory](../README.md) keeps those differences visible.

For a first try, explore the [research-state live demo](https://patr1ck2005.github.io/research-state/demo/) or run [the combined plotting example](https://github.com/Patr1ck2005/plot-workflows#run-the-end-to-end-example) in a fresh environment. Its requirements select compatible stable releases and Matplotlib 3.10.9. The independent eigenmode 0.3.1 grouping line belongs in a separate environment. Each repository documents its own licensing, source and compatibility scope.

Useful feedback starts with three questions: Could you run the example? What real task would you try next? Which missing capability prevents that task? A small shareable input and a clearly specified output are more useful than a broad platform request.

Ongoing unpublished research data, internal verification workbenches and active experiment-specific modules remain private. Public repositories demonstrate bounded capabilities without exposing unpublished results. These projects are open for concrete technical discussion about numerical optics, scientific visualization and research infrastructure, with no commercial service or production support commitment implied.
