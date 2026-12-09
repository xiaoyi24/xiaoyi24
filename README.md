<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/research-lab-still.png"><img src="./assets/research-lab.gif" alt="Yi Xiao, Sun Yat-sen University and arcSYSu Lab. A blue bipedal MicroDuck walks between a terminal and a tiled kernel."></picture>

I'm **Yi Xiao**, a computer science undergraduate at Sun Yat-sen University and a member of arcSYSu Lab. I work on **AI agents, code generation, and embodied AI**. My current research asks how an agent can use feedback from real hardware to improve the kernels it writes.

<table>
<tr>
<td width="50%" valign="top"><a href="https://arxiv.org/abs/2605.03353"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/skcc-feature.png"><img src="./assets/skcc-feature.gif" alt="SkCC · Published at the AgentSkills ’26 Workshop"></picture></a><br>I co-authored SkCC and worked on its implementation and evaluation. In our paired SkillsBench evaluation on Claude Code, pass@1 rose from <strong>21.1% with the original skills to 33.3% with SkCC</strong>.<br><a href="https://arxiv.org/abs/2605.03353">Read the paper</a> · <a href="https://github.com/Nexa-Language/Skill-Compiler">Code</a></td>
<td width="50%" valign="top"><a href="#kernel-research"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/kernel-feature.png"><img src="./assets/kernel-feature.gif" alt="Kernel generation · Current research"></picture></a><br>I study the step after code generation: how an agent uses a correctness check and a hardware timing result to choose its next kernel edit.<br><a href="#kernel-research">My experimental approach ↓</a></td>
</tr>
</table>

<p align="center">
  <a href="#selected-projects"><img src="./assets/projects.png" width="104" alt="Projects"></a>
  <a href="#papers"><img src="./assets/paper.png" width="104" alt="Papers"></a>
  <a href="#honors"><img src="./assets/honors.png" width="104" alt="Honors"></a>
  <a href="mailto:xiaoy398@mail2.sysu.edu.cn"><img src="./assets/email.png" width="104" alt="Email"></a>
</p>

## Papers

**[SkCC: Portable and Secure Skill Compilation for Cross-Framework LLM Agents](https://arxiv.org/abs/2605.03353)**<br>
Yipeng Ouyang, **Yi Xiao**, Yuhao Gu, Xianwei Zhang<br>
AgentSkills '26 Workshop at ACM CAIS 2026 · [Code](https://github.com/Nexa-Language/Skill-Compiler)

**GraphSkill: Topology-Aware Dynamic Skill Routing for LLM Agents via Graph-Enhanced Retrieval**<br>
Second author · Manuscript · I worked on the implementation and experiments for routing skills using their dependencies and conflicts. [Code](https://github.com/ouyangyipeng/Graph-Skill)

**CAPER: SLO-Driven Cross-Layer GPU Resource Arbitration across Application Frameworks**<br>
Third author · Under review

## Kernel research

In each round I check the candidate kernel against a reference implementation, then time it against the baseline on the same hardware, inputs, and timing setup. A failed correctness check rules out an edit. A correct but slower kernel is more interesting: it gives the agent evidence to reconsider *why* it expected that edit to help.

## Selected projects

**[YatCC · Online lab and embodied AI workspace](https://yatcc-ai.com/cases/embodied/)**<br>
I helped design and build **YatCC-OL** and **YatCC-Embodied**. In the MicroDuck workspace, a visitor can test walking and turning policies in simulation and prepare a training configuration. Our YatCC team earned **second prize** in the Compilers and Programming Languages track of the CCEC 2026 teaching case competition.

<a href="https://yatcc-ai.com/cases/embodied/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/microduck-motion.png"><img src="./assets/microduck-motion.gif" alt="An illustrated MicroDuck walks and turns. Open the YatCC embodied AI simulation."></picture></a>

My interest in agent self-improvement spans **people, robots, and systems**. SkCC and GraphSkill grew out of a question about sharing human know-how across tools. With MicroDuck I can observe a policy through the robot's movements. With kernels I can test an agent's decisions directly against correctness checks and timing measurements.

## Honors

- **2026 Mathematical Contest in Modeling / Interdisciplinary Contest in Modeling** — Honorable Mention.
- **China Undergraduate Mathematical Contest in Modeling** — Provincial third prize.

I welcome research collaborations and internship inquiries in agent systems, kernel generation, and embodied AI. [Email me](mailto:xiaoy398@mail2.sysu.edu.cn).

## GitHub playground

<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/profile-microduck-still.svg"><img src="./assets/profile-microduck.svg" alt="MicroDuck walking across my GitHub contribution calendar. The robot pauses on each active date."></picture>

My illustrated [MicroDuck](https://pollen-robotics.com/microduck/) visits each day I contributed, from oldest to newest. The calendar and route refresh together every week.

<details>
<summary>GitHub statistics and contribution history</summary>

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,rust,ts,git,github&amp;theme=dark" width="260" alt="Python, Rust, TypeScript, Git and GitHub">
</p>

![GitHub overview, public PRs and issues, and current and longest contribution streaks](./assets/profile-stats.svg)

![Monthly contribution totals from my public GitHub calendar](./assets/profile-year.svg)

![Languages by owned repository, languages by indexed commit, and commit times in UTC+8](./assets/profile-languages.svg)

![Daily contributions over the past 31 days](./assets/profile-month.svg)

[![Public contribution calendar for xiaoyi24](./assets/activity.svg)](https://github.com/xiaoyi24?tab=overview#js-contribution-activity)

Updated weekly. Contributions and streaks use the public profile calendar. The current streak ends on the last displayed day. Stars count across my public repositories. PRs and issues count public items I opened. Commit charts use unique SHAs from GitHub’s public commit search over the displayed 365-day period. Language is the repository’s primary language; hours use the author timestamp in UTC+8.

</details>

Just for fun · [Play MicroDuck Drift](https://xiaoyi24.github.io/xiaoyi24/)
