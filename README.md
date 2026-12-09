![肖懿 Yi Xiao｜中山大学计算机学院 · arcSYSu Lab｜像素实验台上的 MicroDuck 与 kernel 分块](./assets/owen-lab.gif)

<p align="center">
  <a href="#代表项目"><img src="./assets/projects.png" width="104" alt="代表项目"></a>
  <a href="#研究论文"><img src="./assets/paper.png" width="104" alt="研究论文"></a>
  <a href="#竞赛荣誉"><img src="./assets/honors.png" width="104" alt="竞赛荣誉"></a>
  <a href="mailto:xiaoy398@mail2.sysu.edu.cn"><img src="./assets/email.png" width="104" alt="联系我"></a>
</p>

我是肖懿（Owen），在中山大学读计算机。**我现在做的是让 Agent 持续优化 kernel。** 第一版代码写出来以后，我更关心第二版：如果改完反而跑慢了，Agent 能从测量结果里看出什么，下一次该改哪里？

我最早做的是 Agent Skill。到现在，我依然看好递归自我改进（RSI），也一直在想，Agent 改进了自己的本领，具体能用在哪儿。**人、机器人、系统**是我最想做的三个方向。人的经验可以写成 Skill，给下一个遇到同样问题的人用；机器人迈一步、转个弯，动作本身就是反馈；到了系统里，一段代码算得对不对、跑得快不快，可以直接上机验证。

## 代表项目

| 方向 | 项目 | 我做的事 |
| :--- | :--- | :--- |
| 🟣 人 | [SkCC](https://github.com/Nexa-Language/Skill-Compiler) | 把同一份 Skill 编译到 Claude Code、Codex 等工具。我参与了编译器实现、实验和论文写作。 |
| 🟣 人 | [Graph-Skill](https://github.com/ouyangyipeng/Graph-Skill) | 有些 Skill 需要搭配使用，有些彼此冲突。我们把这些关系记在图里，再按任务挑选。我参与了实现和实验。 |
| 🟠 机器人 | [YatCC-MicroDuck](https://github.com/arcsysu/YatCC-AI/tree/main/public/cases/embodied) | 我在 arcSYSu 参与了 YatCC-OL 和 YatCC-Embodied 的设计与开发。MicroDuck 是其中的具身案例：在仿真里观察行走和转向，用同样的条件比较运动策略。 |
| 🟢 系统 | **Agent 生成与优化 kernel** | 这是我目前的研究重点。每次修改先对照参考实现检查数值，再固定硬件、输入和计时方式与 baseline 比较，用结果决定下一轮实验。 |

## 研究论文

**[SkCC: Portable and Secure Skill Compilation for Cross-Framework LLM Agents](https://arxiv.org/abs/2605.03353)**<br>
Yipeng Ouyang, **Yi Xiao**, Yuhao Gu, Xianwei Zhang<br>
ACM CAIS 2026 · AgentSkills ’26 Workshop　 /　 [项目代码 ↗](https://github.com/Nexa-Language/Skill-Compiler)

## 竞赛荣誉

| | 竞赛 | 成绩 |
| :---: | :--- | :--- |
| 🖥️ | CCEC 2026 全国计算机教学案例设计比赛 · 编译器与编程语言赛道 | 团队二等奖 · YatCC |
| 📐 | 2026 美国大学生数学建模竞赛 | Honorable Mention（H 奖） |
| 📊 | 全国大学生数学建模竞赛 | 省级三等奖 |

如果你也在做 MLSys、编译器或 Agent，欢迎写信聊实验、研究合作和实习机会。<br>
**[xiaoy398@mail2.sysu.edu.cn](mailto:xiaoy398@mail2.sysu.edu.cn)**
