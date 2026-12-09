# 肖懿 · Owen

我在中山大学读计算机，本科阶段从 Agent 的 Skill 做起，现在主要研究机器学习系统（MLSys），具体在做 Agent 生成和优化 kernel。

我看好 Agent 的递归自我改进（RSI）。不过，真要动手做，我更想知道一件事：Agent 凭什么判断自己这一次做得更好？我沿着这个问题试了三个方向。面向人，可以看它有没有省下重复劳动；放到机器人上，可以观察动作；用在计算机系统里，一次修改值不值得留下，可以直接上机测。

### 人 · [SkCC](https://github.com/Nexa-Language/Skill-Compiler) 和 [Graph-Skill](https://github.com/ouyangyipeng/Graph-Skill)

我参与的这两个项目，起点都是人写给 Agent 的 Skill。在 SkCC 里，我们想让人把一套做事方法写一次，换到 Claude Code 或 Codex 也能接着用。[SkCC 论文 ↗](https://arxiv.org/abs/2605.03353)

Graph-Skill 关心的是另一个问题：手头已经有几十个 Skill，这次该用哪几个？有的 Skill 要搭配使用，有的做法互相冲突。我们把这些关系记在图里，让 Agent 按眼前的任务挑出合适的一组。

### 机器人 · [YatCC-MicroDuck](https://github.com/arcsysu/YatCC-AI/tree/main/public/cases/embodied)

到了机器人这里，反馈直观得多。给 MicroDuck 同一条转弯指令，换一套运动策略，它还能不能站稳？在 YatCC 的仿真案例里，可以观察它行走、转向，也可以准备下一次训练的配置。我感兴趣的是，Agent 能不能根据摔倒前的动作和训练日志，提出一个值得实际去试的改动。

### 系统 · Agent 生成与优化 kernel

这是我现在花时间最多的方向。我想让 Agent 写出第一版 kernel 之后，还能自己把它改好。每次改完，先对照参考实现检查数值，再固定硬件、输入和测量条件，与 baseline 比耗时。我最想弄清楚的是：如果这次修改反而变慢了，Agent 能从测量结果里读出什么，下一版又会改哪里？

如果你也在做 MLSys、编译器或 kernel 优化，欢迎[给我写信](mailto:xiaoy398@mail2.sysu.edu.cn)，聊具体问题、研究合作或实习机会。
