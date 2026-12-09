![肖懿 Yi Xiao · 中山大学计算机学院 · arcSYSu Lab · 机器学习系统](./assets/profile-header.png)

[代表项目](#代表项目)　 /　 [研究论文](#研究论文)　 /　 [联系我](mailto:xiaoy398@mail2.sysu.edu.cn)

我是肖懿（Owen），中山大学计算机科学与技术专业本科生。最近在做一件事：**让 Agent 写出 kernel 之后，还能根据实测结果把它改好。**

我最早做的是 Agent Skill。那段经历让我开始关心递归自我改进（RSI），也让我更想知道，Agent 学会的本领能用在哪里。我看好三个方向：**对人**，它能把一个人摸索出来的做法留给下一个人用；**对机器人**，一次转弯或摔倒就能给下一轮训练提供线索；**对系统**，写出的程序可以直接上机，算得对不对、跑得快不快，都有办法检验。

## 代表项目

| 方向 | 项目 | 我关心的问题 |
| :--- | :--- | :--- |
| 人 | [SkCC](https://github.com/Nexa-Language/Skill-Compiler) | 同一个 Skill，能不能只写一次，就在 Claude Code、Codex 等工具里使用？我参与了编译器实现、实验和论文写作。 |
| 人 | [Graph-Skill](https://github.com/ouyangyipeng/Graph-Skill) | Skill 多了以后，哪些该一起用，哪些会冲突？我们把依赖和冲突记在图里，按任务挑选。我参与了代码实现和实验。 |
| 机器人 | [YatCC-MicroDuck](https://github.com/arcsysu/YatCC-AI/tree/main/public/cases/embodied) | 在仿真里观察 MicroDuck 行走和转向。我想知道，Agent 能否从动作和训练日志中找到下一次值得尝试的策略调整。 |
| 系统 | **Kernel 生成与优化** | 我目前的研究重点。每轮先检查数值正确性，再固定硬件和输入与 baseline 比耗时，研究 Agent 如何决定下一步改哪里。 |

## 研究论文

**[SkCC: Portable and Secure Skill Compilation for Cross-Framework LLM Agents](https://arxiv.org/abs/2605.03353)**<br>
Yipeng Ouyang, **Yi Xiao**, Yuhao Gu, Xianwei Zhang<br>
ACM CAIS 2026 · AgentSkills ’26 Workshop　 /　 [代码](https://github.com/Nexa-Language/Skill-Compiler)

欢迎做 MLSys、编译器或 Agent 的朋友写信交流，也欢迎联系我聊研究合作和实习机会。<br>
[xiaoy398@mail2.sysu.edu.cn](mailto:xiaoy398@mail2.sysu.edu.cn)
