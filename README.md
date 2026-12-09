![Yi Xiao (Owen), Sun Yat-sen University and arcSYSu Lab. A pixel-art MicroDuck walks between a terminal and a tiled kernel.](./assets/owen-lab.gif)

<p align="center">
  <a href="#selected-projects"><img src="./assets/projects.png" width="104" alt="Projects"></a>
  <a href="#paper"><img src="./assets/paper.png" width="104" alt="Paper"></a>
  <a href="#honors"><img src="./assets/honors.png" width="104" alt="Honors"></a>
  <a href="mailto:xiaoy398@mail2.sysu.edu.cn"><img src="./assets/email.png" width="104" alt="Email"></a>
</p>

I'm Owen, a computer science undergraduate at Sun Yat-sen University and a member of arcSYSu Lab. **I study how agents write and improve machine learning kernels.** The part I find most interesting comes after the first working version. If a change makes a kernel slower, what can the agent learn from that run before it edits the code again?

I started out working on agent skills. That got me interested in recursive self-improvement and in three places where I'd like to see better agents at work. **For people**, an agent can reuse a procedure someone took the trouble to write down. **In robotics**, watching a robot stumble on a turn gives the agent something concrete to investigate. **In computer systems**, we can run the generated program and measure exactly what changed. That's where I spend most of my time today.

## Selected projects

| Area | Project | My work |
| :--- | :--- | :--- |
| 🟢 Systems | **Kernel generation and optimization** | I study how an agent chooses its next edit. I first check numerical correctness against a reference, then time the kernel against a baseline on the same hardware and inputs. |
| 🟠 Robotics | [YatCC-MicroDuck](https://github.com/arcsysu/YatCC-AI/tree/main/public/cases/embodied) | I helped design and build YatCC-OL and YatCC-Embodied. The MicroDuck simulation lets us watch the robot walk and turn, then compare motion policies under the same conditions. |
| 🟣 People | [SkCC](https://github.com/Nexa-Language/Skill-Compiler) | We built a way to write a skill once and use it across agent tools, including Claude Code and Codex. I contributed to the implementation, experiments, and paper. |
| 🟣 People | [Graph-Skill](https://github.com/ouyangyipeng/Graph-Skill) | Some skills work together and others conflict. We use a graph of those relationships to select skills for a task. I contributed code and ran experiments. |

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

I'm happy to hear from people working on AI agents, code generation, or embodied AI, especially about research collaborations and internships. [Email me](mailto:xiaoy398@mail2.sysu.edu.cn).
