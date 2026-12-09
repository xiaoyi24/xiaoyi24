<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img src="./assets/hero-light.svg" width="100%" alt="Yi Xiao — AI Systems, Agent Compilers & GPU Kernel Generation at Sun Yat-sen University arcSYSu Lab">
  </picture>
</p>

<p align="center">
  <a href="https://personal-website-one-kappa-32.vercel.app"><img src="https://img.shields.io/badge/Website-Portal-0284c7?style=for-the-badge&logo=vercel&logoColor=white" alt="Personal Website"></a>
  <a href="https://arxiv.org/abs/2605.03353"><img src="https://img.shields.io/badge/arXiv-2605.03353-b31b1b?style=for-the-badge&logo=arxiv&logoColor=white" alt="arXiv 2605.03353"></a>
  <a href="https://openreview.net/profile?id=~Yi_Xiao20"><img src="https://img.shields.io/badge/OpenReview-Profile-4f46e5?style=for-the-badge&logo=googlescholar&logoColor=white" alt="OpenReview"></a>
  <a href="mailto:xiaoy398@mail2.sysu.edu.cn"><img src="https://img.shields.io/badge/Email-Contact-0f172a?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/impact-strip-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/impact-strip-light.svg">
    <img src="./assets/impact-strip-light.svg" width="100%" alt="Impact metrics: +58% Claude Code Pass@1, 3 Papers Published and In Review, sub-10ms Rust Compiler, Top 15% SYSU CS">
  </picture>
</p>

I am **Yi Xiao (肖懿)**, a Computer Science undergraduate (**AI & Big Data Track**, Top 15% comprehensive ranking, 88+ average) at **Sun Yat-sen University** and core researcher at **[arcSYSu Lab](https://yatcc-ai.com/zh/)**. My work builds **compilers, graph routers, and closed-loop optimization systems** that turn LLM agents from brittle prompt wrappers into **portable, verified, hardware-grounded software engineers**—spanning cross-framework agent skill compilation (**ACM CAIS '26**), topology-aware skill routing, cross-layer GPU arbitration, and autonomous GPU kernel & program generation.

---

## Flagship Research Highlights

<table>
<tr>
<td width="50%" valign="top">
  <a href="https://arxiv.org/abs/2605.03353">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-skcc-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="./assets/card-skcc-light.svg">
      <img src="./assets/card-skcc-light.svg" width="100%" alt="SkCC — Portable and Secure Skill Compilation">
    </picture>
  </a>
  <br><br>
  <strong>+58% relative gain in Claude Code pass@1 (21.1% → 33.3%)</strong> and <strong>+39% on Kimi CLI (35.1% → 48.7%)</strong> on SkillsBench. Built a 4-stage Rust compiler (<a href="https://github.com/Nexa-Language/Skill-Compiler"><code>nexa-skill-compiler</code></a>) with sub-10ms latency, <strong>94.8%</strong> security trigger rate, and <strong>10–46%</strong> token reduction.<br>
  <a href="https://arxiv.org/abs/2605.03353"><strong>Paper (arXiv)</strong></a> · <a href="https://github.com/Nexa-Language/Skill-Compiler"><strong>GitHub (25+ ★)</strong></a> · <a href="https://skcc.nexa-lang.com"><strong>Project Site</strong></a>
</td>
<td width="50%" valign="top">
  <a href="#research-frontier--from-kernel-rewriting-to-program-generation">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-kernel-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="./assets/card-kernel-light.svg">
      <img src="./assets/card-kernel-light.svg" width="100%" alt="Agentic Kernel Rewriting and Program Generation">
    </picture>
  </a>
  <br><br>
  Investigating closed-loop <strong>hardware-verified kernel rewriting</strong> and <strong>end-to-end program generation</strong>—where autonomous agents restructure memory tiling, shared-memory reuse, and computation graphs directly against real GPU execution feedback.<br>
  <a href="#research-frontier--from-kernel-rewriting-to-program-generation"><strong>Research Thesis ↓</strong></a> · <a href="mailto:xiaoy398@mail2.sysu.edu.cn"><strong>Collaborate</strong></a>
</td>
</tr>
</table>

---

## Publications & Manuscripts

### Published

- **[SkCC: Portable and Secure Skill Compilation for Cross-Framework LLM Agents](https://arxiv.org/abs/2605.03353)**<br>
  Yipeng Ouyang, **Yi Xiao**, Yuhao Gu, Xianwei Zhang · *AgentSkills '26 Workshop @ ACM CAIS 2026*<br>
  Introduced classical compiler architecture (**SkIR** strongly-typed IR + Static Security Optimizer + Multi-Target Emitter) into agent skill engineering, collapsing cross-framework adaptation complexity from `O(m × n)` to `O(m + n)` across **Claude Code, OpenAI Codex, Gemini CLI, and Kimi CLI**, while delivering **sub-10ms compilation**, **94.8% proactive security enforcement**, and **10–46% runtime token savings**.<br>
  [arXiv:2605.03353](https://arxiv.org/abs/2605.03353) · [Code (`Nexa-Language/Skill-Compiler`)](https://github.com/Nexa-Language/Skill-Compiler) · [Platform (`skcc.nexa-lang.com`)](https://skcc.nexa-lang.com)

### Manuscripts & Under Review

- **GraphSkill: Topology-Aware Dynamic Skill Routing for LLM Agents via Graph-Enhanced Retrieval**<br>
  **Second Author** · *Manuscript*<br>
  Built a zero-conflict, self-evolving procedural knowledge routing middleware: fuses semantic vector seeds with 1-hop graph expansion, resolves mutually exclusive skill deadlocks via `O(n log n)` **MWIS conflict pruning**, and updates graph reliability dynamically from runtime telemetry.<br>
  [Code (`ouyangyipeng/Graph-Skill`)](https://github.com/ouyangyipeng/Graph-Skill) · [Architecture Diagram](https://github.com/ouyangyipeng/Graph-Skill/blob/main/docs/diagrams/graphskill-2.2.drawio)

- **CAPER: SLO-Driven Cross-Layer GPU Resource Arbitration across Application Frameworks**<br>
  **Third Author** · *Under Review*<br>
  Cross-layer GPU resource arbitration and SLO-aware scheduling across heterogeneous AI application frameworks.

---

## Research Frontier · From Kernel Rewriting to Program Generation

**What is the optimizer allowed to change?** Traditional compilers transform a fixed AST/IR (`1–3%` typical regime), and runtime schedulers govern task placement and GPU resource arbitration (`10–30%`). My current systems research targets the two high-leverage frontiers above them:

1. **Kernel Rewriting (`100–200%` illustrative envelope):** Empowering LLM agents to rewrite the kernel implementation itself—re-tiling thread blocks, fusing epilogues, and orchestrating shared-memory & register reuse under real profiling feedback.
2. **Program Generation (`200%–∞` illustrative envelope):** Allowing agents to synthesize an alternate computation graph for the same mathematical specification so intermediate tensors never touch global memory—validated strictly by output-equivalence checks first, followed by end-to-end hardware benchmarking against strong baselines.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pg-ladder-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/pg-ladder-light.svg">
    <img src="./assets/pg-ladder-light.svg" width="100%" alt="Optimization scope ladder comparing Compiler Optimization, Runtime Scheduling, Kernel Rewriting, and Program Generation">
  </picture>
</p>

---

## Featured Systems & Open Source

| System | Role & Impact | Tech Stack | Links |
| :--- | :--- | :--- | :--- |
| **SkCC (`nexa-skill-compiler`)** | Core implementer & evaluator · Published on **npm & Cargo** (`25+ ★`) · +58% Claude Code pass@1 | `Rust 1.85+` · `Compiler IR` | [Repo](https://github.com/Nexa-Language/Skill-Compiler) · [Site](https://skcc.nexa-lang.com) |
| **YatCC-OL & YatCC-Embodied** | Core designer & builder @ **arcSYSu Lab** · **CCEC 2026 National Second Prize** | `Compilers` · `Embodied Sim` | [Embodied Demo](https://yatcc-ai.com/cases/embodied/) · [YatCC](https://yatcc-ai.com/zh/) |
| **GraphSkill** | **Second author** · Topology-aware agent skill routing + `O(n log n)` MWIS pruning | `Python` · `Milvus` · `Graph RAG` | [Repo](https://github.com/ouyangyipeng/Graph-Skill) |
| **AUI** | Author · Next-generation Agent UI built for low-friction human-agent interaction | `TypeScript` · `React` | [Repo](https://github.com/xiaoyi24/AUI) |
| **Research Portal** | Author · Academic portfolio & live publication tracker | `Next.js` · `TypeScript` | [Live Site](https://personal-website-one-kappa-32.vercel.app) · [Repo](https://github.com/xiaoyi24/personal-website) |

<details>
<summary>Spotlight: YatCC-Embodied MicroDuck Simulation Preview (CCEC 2026 Award-Winning Case)</summary>

<br>

In **YatCC-Embodied**, users issue high-level navigation and turn commands to a bipedal **MicroDuck** in an interactive browser simulation and observe live gait and compiler-driven control transitions.

<p align="center">
  <a href="https://yatcc-ai.com/cases/embodied/">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/microduck-motion.png">
      <img src="./assets/microduck-motion.gif" alt="Illustrated MicroDuck walking and turning in the YatCC Embodied AI simulation">
    </picture>
  </a>
</p>

</details>

---

## Honors & Competitive Awards

- **CCEC 2026 Teaching Case Competition** — **Second Prize**, Compilers & Programming Languages Track (*YatCC Team*)
- **2026 Mathematical Contest in Modeling (MCM/ICM)** — **Honorable Mention** (*International Second Prize*)
- **2026 SYSUCPCC** — **Silver Medal**, Sun Yat-sen University Collegiate Programming Contest
- **CUMCM** — **Provincial Third Prize**, China Undergraduate Mathematical Contest in Modeling
- **Academic & Leadership Distinctions (Sun Yat-sen University)** — **Top 15%** Comprehensive Ranking (`88+` Average) · **University Third-Class Scholarship** (2025) · **2× Outstanding May Fourth Youth** (2025 & 2026)

---

## Core Stack

<p align="center">
  <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" alt="Rust">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/C%2FC%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C/C++">
  <img src="https://img.shields.io/badge/CUDA_%2F_GPU-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="CUDA">
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js">
  <img src="https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux">
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git">
</p>

---

## GitHub Activity & Playground

<p align="center">
  <a href="https://github.com/xiaoyi24?tab=overview#js-contribution-activity">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="./assets/activity-light.svg">
      <img src="./assets/activity-light.svg" width="100%" alt="Public GitHub contribution telemetry for xiaoyi24">
    </picture>
  </a>
</p>

<details>
<summary>MicroDuck Contribution Walk & Extended GitHub Telemetry</summary>

<br>

My illustrated [MicroDuck](https://pollen-robotics.com/microduck/) visits each active day on my public contribution calendar, updated weekly via GitHub Actions.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/profile-microduck-still.svg">
  <img src="./assets/profile-microduck.svg" width="100%" alt="MicroDuck walking across GitHub contribution calendar">
</picture>

<br><br>

![GitHub overview, public PRs and issues, and current and longest contribution streaks](./assets/profile-stats.svg)

![Monthly contribution totals from my public GitHub calendar](./assets/profile-year.svg)

![Languages by owned repository, languages by indexed commit, and commit times in UTC+8](./assets/profile-languages.svg)

![Daily contributions over the past 31 days](./assets/profile-month.svg)

</details>

<p align="center">
  <sub>Open to MLSys, AI Agent Infrastructure &amp; GPU Kernel Research Collaborations · <a href="mailto:xiaoy398@mail2.sysu.edu.cn">xiaoy398@mail2.sysu.edu.cn</a> · <a href="https://xiaoyi24.github.io/xiaoyi24/">Play MicroDuck Drift →</a></sub>
</p>
