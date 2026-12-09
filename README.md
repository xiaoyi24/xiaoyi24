<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/research-lab-still.png"><img src="./assets/research-lab.gif" alt="Yi Xiao, Sun Yat-sen University and arcSYSu Lab. A blue bipedal MicroDuck walks between a terminal and a tiled kernel."></picture>

<table>
<tr>
<td width="50%" valign="top"><a href="https://arxiv.org/abs/2605.03353"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/skcc-feature.png"><img src="./assets/skcc-feature.gif" alt="SkCC · Published at the AgentSkills ’26 Workshop"></picture></a><br>Write a skill once and run it across agent frameworks. I worked on the implementation, experiments, and paper.<br><a href="https://arxiv.org/abs/2605.03353">Read the paper</a> · <a href="https://github.com/Nexa-Language/Skill-Compiler">Code</a></td>
<td width="50%" valign="top"><a href="#kernel-research"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/kernel-feature.png"><img src="./assets/kernel-feature.gif" alt="Kernel generation · Current research"></picture></a><br>I study how an agent uses a timing result to decide what to change in the next version of a kernel.<br><a href="#kernel-research">Research notes ↓</a></td>
</tr>
</table>

<p align="center">
  <a href="#selected-projects"><img src="./assets/projects.png" width="104" alt="Projects"></a>
  <a href="#papers"><img src="./assets/paper.png" width="104" alt="Papers"></a>
  <a href="#honors"><img src="./assets/honors.png" width="104" alt="Honors"></a>
  <a href="mailto:xiaoy398@mail2.sysu.edu.cn"><img src="./assets/email.png" width="104" alt="Email"></a>
</p>

I'm Yi Xiao, a computer science undergraduate at Sun Yat-sen University and a member of arcSYSu Lab. I started out working on agent skills and now spend most of my time on code generation. I'm interested in recursive self-improvement and in three places an agent can learn from feedback: **people** can share a procedure that worked, **robots** can try a movement in simulation, and **systems** let us run the code and measure what changed.

## Selected projects

| Area | Project | My work |
| :--- | :--- | :--- |
| 🟢 Systems | **Kernel generation and optimization** | I study how an agent chooses its next edit. I first check numerical correctness against a reference, then time the kernel against a baseline on the same hardware and inputs. |
| 🟠 Robotics | [YatCC-MicroDuck](https://yatcc-ai.com/cases/embodied/) | I helped design and build YatCC-OL and YatCC-Embodied. The MicroDuck simulation lets us watch the robot walk and turn, then compare motion policies under the same conditions. |
| 🟣 People | [SkCC](https://github.com/Nexa-Language/Skill-Compiler) | We built a way to write a skill once and use it across agent tools, including Claude Code and Codex. I contributed to the implementation, experiments, and paper. |
| 🟣 People | [Graph-Skill](https://github.com/ouyangyipeng/Graph-Skill) | Some skills work together and others conflict. We use a graph of those relationships to select skills for a task. I contributed code and ran experiments. |

## Kernel research

What should an agent do when its latest edit makes a kernel slower? In my experiments, I first check the output against a reference implementation. Then I compare the candidate and baseline on the same hardware, with the same inputs and timing procedure. The decision I care about is which observation should guide the next edit.

## Papers

**[SkCC: Portable and Secure Skill Compilation for Cross-Framework LLM Agents](https://arxiv.org/abs/2605.03353)**<br>
Yipeng Ouyang, **Yi Xiao**, Yuhao Gu, Xianwei Zhang<br>
AgentSkills '26 Workshop at ACM CAIS 2026 · [Code](https://github.com/Nexa-Language/Skill-Compiler)

**GraphSkill: Topology-Aware Dynamic Skill Routing for LLM Agents via Graph-Enhanced Retrieval**<br>
Second author · Manuscript · [Code](https://github.com/ouyangyipeng/Graph-Skill)

**CAPER: SLO-Driven Cross-Layer GPU Resource Arbitration across Application Frameworks**<br>
Third author · Under review

## Honors

| Competition | Award |
| :--- | :--- |
| 🖥️ CCEC 2026 teaching case competition, Compilers and Programming Languages track | Second prize, YatCC team |
| 📐 2026 Mathematical Contest in Modeling / Interdisciplinary Contest in Modeling | Honorable Mention |
| 📊 China Undergraduate Mathematical Contest in Modeling | Provincial third prize |

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,rust,ts,git,github&amp;theme=dark" width="260" alt="Python, Rust, TypeScript, Git and GitHub">
</p>

## GitHub playground

<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/profile-microduck-still.svg"><img src="./assets/profile-microduck.svg" alt="MicroDuck walking across my GitHub contribution calendar. The robot pauses on each active date."></picture>

My illustrated [MicroDuck](https://pollen-robotics.com/microduck/) visits each day I contributed, from oldest to newest. The calendar and route refresh together every week.

![GitHub overview, public PRs and issues, and current and longest contribution streaks](./assets/profile-stats.svg)

![Monthly contribution totals from my public GitHub calendar](./assets/profile-year.svg)

![Languages by owned repository, languages by indexed commit, and commit times in UTC+8](./assets/profile-languages.svg)

![Daily contributions over the past 31 days](./assets/profile-month.svg)

<details>
<summary>Contribution calendar and data notes</summary>

[![Public contribution calendar for xiaoyi24](./assets/activity.svg)](https://github.com/xiaoyi24?tab=overview#js-contribution-activity)

Updated weekly. Contributions and streaks use the public profile calendar. The current streak ends on the last displayed day. Stars count across my public repositories. PRs and issues count public items I opened. Commit charts use unique SHAs from GitHub’s public commit search over the displayed 365-day period. Language is the repository’s primary language; hours use the author timestamp in UTC+8.

</details>

## MicroDuck at YatCC

<a href="https://yatcc-ai.com/cases/embodied/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/xiaoyi24/xiaoyi24/main/assets/microduck-motion.png"><img src="./assets/microduck-motion.gif" alt="An illustrated MicroDuck walks and turns. Open the YatCC embodied AI simulation."></picture></a>

Explore MicroDuck’s walking and turning policies in the browser simulation. [Open the YatCC embodied AI workspace ↗](https://yatcc-ai.com/cases/embodied/)

I'm happy to hear from people working on AI agents, code generation, or embodied AI, especially about research collaborations and internships. [Email me](mailto:xiaoy398@mail2.sysu.edu.cn).

Just for fun · [Play MicroDuck Drift](https://xiaoyi24.github.io/xiaoyi24/)
