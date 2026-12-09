<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/research-lab-still.png"><img src="./assets/research-lab.gif" alt="Yi Xiao, Sun Yat-sen University and arcSYSu Lab. A blue bipedal MicroDuck walks between a terminal and a tiled kernel."></picture>

I'm **Yi Xiao**, a computer science undergraduate at Sun Yat-sen University working with arcSYSu Lab. I study how agents improve through feedback. Three settings drew me to this question: **people** can teach an agent a skill, **robots** can try a movement in simulation, and **systems** can run the code an agent writes. My current focus is kernel generation and optimization.

<table>
<tr>
<td width="50%" valign="top"><a href="https://arxiv.org/abs/2605.03353"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/skcc-feature.png"><img src="./assets/skcc-feature.gif" alt="SkCC · Published at the AgentSkills ’26 Workshop"></picture></a><br><strong>58% relative gain in Claude Code pass@1 on SkillsBench.</strong> In our paired evaluation, Claude Code passed 21.1% of tasks with the original skills and 33.3% with SkCC-compiled skills. I contributed to the implementation and evaluation.<br><a href="https://arxiv.org/abs/2605.03353">Read the paper</a> · <a href="https://github.com/Nexa-Language/Skill-Compiler">Code</a></td>
<td width="50%" valign="top"><a name="kernel-research"></a><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/kernel-feature.png"><img src="./assets/kernel-feature.gif" alt="Kernel generation · Current research"></picture><br>I study what becomes possible when an agent can change the kernel implementation itself, including how it tiles the work and moves data through memory.<br><a href="#kernel-generation">My research question ↓</a>
</td>
</tr>
</table>

<p align="center">
  <a href="#selected-projects"><img src="./assets/projects.png" width="104" alt="Projects"></a>
  <a href="#papers"><img src="./assets/paper.png" width="104" alt="Papers"></a>
  <a href="#honors"><img src="./assets/honors.png" width="104" alt="Honors"></a>
  <a href="mailto:xiaoy398@mail2.sysu.edu.cn"><img src="./assets/email.png" width="104" alt="Email"></a>
</p>

For research collaborations and internships, [reach me at xiaoy398@mail2.sysu.edu.cn](mailto:xiaoy398@mail2.sysu.edu.cn).

## Papers

### Published

**[SkCC: Portable and Secure Skill Compilation for Cross-Framework LLM Agents](https://arxiv.org/abs/2605.03353)**<br>
Yipeng Ouyang, **Yi Xiao**, Yuhao Gu, Xianwei Zhang<br>
AgentSkills '26 Workshop at ACM CAIS 2026 · [Code](https://github.com/Nexa-Language/Skill-Compiler)

### Manuscripts

**GraphSkill: Topology-Aware Dynamic Skill Routing for LLM Agents via Graph-Enhanced Retrieval**<br>
**Second author.** I contributed to the routing implementation and experiments. The router selects skills for a task by tracing dependencies and resolving conflicts. [Code](https://github.com/ouyangyipeng/Graph-Skill) · [My architecture diagram](https://github.com/ouyangyipeng/Graph-Skill/blob/main/docs/diagrams/graphskill-2.2.drawio)

**CAPER: SLO-Driven Cross-Layer GPU Resource Arbitration across Application Frameworks**<br>
**Third author** · Under review

## Kernel generation

**What is the optimizer allowed to change?** A compiler can transform a given program. A runtime scheduler can decide when tasks run and which resources they use. My current focus is kernel rewriting: the agent can change how a kernel tiles its work or reuses data.

**Program generation (PG)** opens up a broader question. Given the same task, could an agent choose a different computation graph so that an intermediate tensor never needs to be written to memory? The relevant test at that point is end-to-end runtime. I would verify the outputs first, then compare programs on the same hardware and inputs against a defined baseline.

![Four optimization scopes. Illustrative ranges: compiler optimization 1–3%, runtime scheduling 10–30%, kernel rewriting 100–200%, and program generation (PG) 200%–∞. The open upper bound is illustrative; benchmarks are pending.](./assets/program-generation-scope.png)

*Experiment write-up to follow.*

## Selected projects

**[YatCC · Online lab and embodied AI workspace](https://yatcc-ai.com/cases/embodied/)**<br>
I helped design and build **YatCC-OL**, the online lab, and **YatCC-Embodied**, the robotics workspace. In the MicroDuck simulation you can give the robot a turn command and watch how its gait changes.

**Team award** · CCEC 2026 teaching case competition, second prize in the Compilers and Programming Languages track.

<a href="https://yatcc-ai.com/cases/embodied/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/microduck-motion.png"><img src="./assets/microduck-motion.gif" alt="An illustrated MicroDuck walks and turns. Open the YatCC embodied AI simulation."></picture></a>

## Honors

- **2026 Mathematical Contest in Modeling / Interdisciplinary Contest in Modeling** — Honorable Mention.
- **China Undergraduate Mathematical Contest in Modeling** — Provincial third prize.

## GitHub playground

<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/profile-microduck-still.svg"><img src="./assets/profile-microduck.svg" alt="MicroDuck walking across my GitHub contribution calendar. The robot pauses on each active date."></picture>

My illustrated [MicroDuck](https://pollen-robotics.com/microduck/) visits each day I contributed, from oldest to newest. The calendar and route refresh together every week.

<details>
<summary>GitHub statistics and contribution history</summary>

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,rust,ts,git,github&amp;theme=light" width="260" alt="Python, Rust, TypeScript, Git and GitHub">
</p>

![GitHub overview, public PRs and issues, and current and longest contribution streaks](./assets/profile-stats.svg)

![Monthly contribution totals from my public GitHub calendar](./assets/profile-year.svg)

![Languages by owned repository, languages by indexed commit, and commit times in UTC+8](./assets/profile-languages.svg)

![Daily contributions over the past 31 days](./assets/profile-month.svg)

[![Public contribution calendar for xiaoyi24](./assets/activity.svg)](https://github.com/xiaoyi24?tab=overview#js-contribution-activity)

Updated weekly. Contributions and streaks use the public profile calendar. The current streak ends on the last displayed day. Stars count across my public repositories. PRs and issues count public items I opened. Commit charts use unique SHAs from GitHub’s public commit search over the displayed 365-day period. Language is the repository’s primary language; hours use the author timestamp in UTC+8.

</details>

Just for fun · [Play MicroDuck Drift](https://xiaoyi24.github.io/xiaoyi24/)
