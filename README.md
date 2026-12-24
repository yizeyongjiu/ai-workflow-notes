# 我的 AI 使用指南

**当提示词越来越廉价，怎样才能用好 AI 工具？**

我习惯用语音把想法聊清楚，再打开项目动手做。聊得越久，越容易遇到两个问题：换了窗口，哪些决定值得带过去？AI 说“已经完成”，我凭什么相信它？

我从这两个问题出发，梳理了四个工具的分工，把自己的使用经历和 Matt Pocock、Lauren Tan（土豆姐）分享的方法整理成八条建议，也为三个桌面端选了 12 个 Skills。这里记录的是我目前的做法和接下来想验证的想法。

## 从哪里开始

- **[读我的心得](心得.md)**　从“只要学得慢，就可以不用学了”这句玩笑话说起，聊聊我为什么开始关心工具之外的事。
- **[查《先读我》](先读我.md)**　第一节有两版通用提示词，第二节讲工具分工，第三节讲八个用法，第四、五节讲技能安装和选择。
- **[看技能源码](skills/)**　每个文件夹里的 `SKILL.md` 都可以直接读。想试哪一项，就先看它在什么情况下会介入。

## 我怎么选工具

| 我想做的事 | 我通常打开 |
| --- | --- |
| 长期讨论、梳理大量资料，或直接交付一份文件 | Codex（GPT） |
| 问生活小事，快速弄懂一个概念 | Gemini 网页端 |
| 对着本地代码边讨论边修改，搭建个人知识库 | Antigravity 桌面端 |
| 独立复核重要判断、推敲中文或批量初筛 | DeepSeek Harness |

## 12 个 Skills，按需选用

第一次用，我建议只挑一个。**说不清想要什么**，试试 [`clarify-goal`](skills/clarify-goal/SKILL.md)。**不知道怎么验收**，试试 [`verify-result`](skills/verify-result/SKILL.md)。这两个基础技能由我和 AI 共同编写。

其余十个来自两个开源项目。我在 Codex 里这样配置：

| 什么时候用 | 技能 | 调用方式 |
| --- | --- | --- |
| 行为明确时先写测试，故障难复现时先诊断 | [`tdd`](skills/tdd/SKILL.md)、[`diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) | 允许自动匹配 |
| 拿不准方案时试做原型，决定开工后整理规格 | [`prototype`](skills/prototype/SKILL.md)、[`to-spec`](skills/to-spec/SKILL.md) | 手动 |
| 建立项目验证流程，或复核性能测试是否公平 | [`create-verification-skill`](skills/create-verification-skill/SKILL.md)、[`benchmark-checklist`](skills/benchmark-checklist/SKILL.md) | 手动 |
| 需要一手资料，或想连续几周学习一个主题 | [`research`](skills/research/SKILL.md)、[`teach`](skills/teach/SKILL.md) | 手动 |
| 换窗口前交接进度，任务结束后复盘 | [`handoff`](skills/handoff/SKILL.md)、[`retro`](skills/retro/SKILL.md) | 手动 |

### 试用一个技能

1. 从 [skills](skills/) 里选一个完整的子文件夹，复制到项目根目录的 `.agents/skills/`。已有同名文件时，先比较内容。
2. 以 `verify-result` 为例，确认文件路径是 `.agents/skills/verify-result/SKILL.md`。
3. 在该项目中新开会话，从技能列表选中它，再说：“请检查刚才的交付，告诉我有哪些证据，哪些还没验证。”

想跨项目使用，可以放到用户主目录的 `~/.agents/skills/`，两处选一处即可。

## 我验证到了哪一步

本机 Codex 已识别并启用全部 12 个技能。Antigravity 和 DeepSeek Harness 的实际加载及触发方式仍待验证。我还没有用完整工程跑过这套流程，目前由我选择工具、决定何时交接。多 Agent 自动协作是下一步想做的实验。

## 来源与改动

- [Matt Pocock 的 skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills) 提供了八项技能的原版。[MIT 许可](licenses/Matt-Pocock.txt)
- [Lauren Tan 的 pstack](https://github.com/cursor/plugins/tree/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack) 提供了 `create-verification-skill` 和 `benchmark-checklist` 的原版。[MIT 许可](licenses/Lauren-Tan.txt)

本地版让规格和交接文档留在项目中，调研默认在当前会话完成。具体改动和各项技能的原始链接见[《先读我》第五节](先读我.md)。以上许可证分别适用于对应的上游作品。
