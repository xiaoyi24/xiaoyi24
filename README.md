![Yi Xiao (Owen), Sun Yat-sen University and arcSYSu Lab. A pixel-art MicroDuck walks between a terminal and a tiled kernel.](./assets/owen-lab.gif)

<table>
<tr>
<td width="50%" valign="top"><a href="https://arxiv.org/abs/2605.03353"><img src="./assets/skcc-feature.png" alt="SkCC · Published at the AgentSkills ’26 Workshop"></a><br>Write a skill once and run it across agent frameworks. I worked on the implementation, experiments, and paper.<br><a href="https://arxiv.org/abs/2605.03353">Read the paper</a> · <a href="https://github.com/Nexa-Language/Skill-Compiler">Code</a></td>
<td width="50%" valign="top"><a href="#kernel-research"><img src="./assets/kernel-feature.png" alt="Kernel generation · Current research"></a><br>I study how an agent uses a timing result to decide what to change in the next version of a kernel.<br><a href="#kernel-research">Research notes ↓</a></td>
</tr>
</table>

<p align="center">
  <a href="#selected-projects"><img src="./assets/projects.png" width="104" alt="Projects"></a>
  <a href="#paper"><img src="./assets/paper.png" width="104" alt="Paper"></a>
  <a href="#honors"><img src="./assets/honors.png" width="104" alt="Honors"></a>
  <a href="mailto:xiaoy398@mail2.sysu.edu.cn"><img src="./assets/email.png" width="104" alt="Email"></a>
</p>

I'm Owen, a computer science undergraduate at Sun Yat-sen University and a member of arcSYSu Lab. I started out working on agent skills and now spend most of my time on code generation. I'm interested in recursive self-improvement and in three places an agent can learn from feedback: **people** can share a procedure that worked, **robots** can try a movement in simulation, and **systems** let us run the code and measure what changed.

## Selected projects

| Area | Project | My work |
| :--- | :--- | :--- |
| 🟢 Systems | **Kernel generation and optimization** | I study how an agent chooses its next edit. I first check numerical correctness against a reference, then time the kernel against a baseline on the same hardware and inputs. |
| 🟠 Robotics | [YatCC-MicroDuck](https://github.com/arcsysu/YatCC-AI/tree/main/public/cases/embodied) | I helped design and build YatCC-OL and YatCC-Embodied. The MicroDuck simulation lets us watch the robot walk and turn, then compare motion policies under the same conditions. |
| 🟣 People | [SkCC](https://github.com/Nexa-Language/Skill-Compiler) | We built a way to write a skill once and use it across agent tools, including Claude Code and Codex. I contributed to the implementation, experiments, and paper. |
| 🟣 People | [Graph-Skill](https://github.com/ouyangyipeng/Graph-Skill) | Some skills work together and others conflict. We use a graph of those relationships to select skills for a task. I contributed code and ran experiments. |

## Kernel research

What should an agent do when its latest edit makes a kernel slower? In my experiments, I first check the output against a reference implementation. Then I compare the candidate and baseline on the same hardware, with the same inputs and timing procedure. The decision I care about is which observation should guide the next edit.

## Paper

**[SkCC: Portable and Secure Skill Compilation for Cross-Framework LLM Agents](https://arxiv.org/abs/2605.03353)**<br>
Yipeng Ouyang, **Yi Xiao**, Yuhao Gu, Xianwei Zhang<br>
AgentSkills '26 Workshop at ACM CAIS 2026 · [Code](https://github.com/Nexa-Language/Skill-Compiler)

## Honors

| Competition | Award |
| :--- | :--- |
| 🖥️ CCEC 2026 teaching case competition, Compilers and Programming Languages track | Second prize, YatCC team |
| 📐 2026 Mathematical Contest in Modeling / Interdisciplinary Contest in Modeling | Honorable Mention |
| 📊 China Undergraduate Mathematical Contest in Modeling | Provincial third prize |

## GitHub activity

[![Public contribution calendar for xiaoyi24, with totals, active days, and peak daily contributions. Updated weekly.](./assets/activity.svg)](https://github.com/xiaoyi24?tab=overview#js-contribution-activity)

## MicroDuck arcade

[![Play MicroDuck Drift, a three-board sliding puzzle](./assets/drift-cover.png)](https://xiaoyi24.github.io/xiaoyi24/)

Slide MicroDuck from bumper to bumper, pick up both chips, and reach the dock. Use the arrow keys or tap the controls. **[Play MicroDuck Drift ↗](https://xiaoyi24.github.io/xiaoyi24/)**

I'm happy to hear from people working on AI agents, code generation, or embodied AI, especially about research collaborations and internships. [Email me](mailto:xiaoy398@mail2.sysu.edu.cn).
