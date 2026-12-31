# 从提示词到个人 AI 工作系统

**如果我今天用 Codex 做了一半，明天打开 Antigravity，能直接接着干吗？**

第一版记录了我怎么选工具、写提示词和用 Skills。这次我把分散在 Codex、Antigravity 和 DeepSeek Harness（DSH）里的项目按任务重新整理。现在换一个工具，只要打开同一个项目，就有地方查进度、看证据，也能继续处理上一次没回答的确认请求。

![三个客户端共同读取项目和待确认队列](assets/workspace.svg)

**v0.2.1 · 共享工作区**　我在自己的电脑上完成了三端实际联调。现在由我选择谁接手，三个客户端通过本地文件交接。自动派单、额度统计和本地模型接入还在[计划中](ROADMAP.md)。

| 你想做什么 | 从这里开始 |
| --- | --- |
| 读两次折腾的起因 | [第一篇 · 提示词越来越廉价以后](心得.md)　[第二篇 · 换个窗口，还能接着干吗？](心得-02.md) |
| 直接找一句好用的提示词 | [先读我](先读我.md) · 两种提示词、四个工具、八个用法、十二项技能 |
| 给自己的项目做一次交接 | [看一份写好的交接示例](examples/周报交接.md) |
| 在空目录跑一遍 | [安装与回退](shared-workspace/README.md) → [三端验收](docs/三端验收.md) |
| 了解哪些信息会被记住 | [更新权限和数据边界](docs/记忆与权限.md) · [更新记录](CHANGELOG.md) |

**已在用 v0.2？** 本次修正了 Antigravity 的待确认消息格式，增加本地事件记录。已有工作区可保留目录和台账，按[升级与检查说明](CHANGELOG.md)替换一份运行脚本。

## 先试一个不需要安装的办法

在项目里放一份 `HANDOFF.md`，结束前请当前助手写下“做到了哪一步、证据在哪、还有什么没验证、下一步先做什么”。再开一个没有聊天历史的窗口，问它下面这句话。

> 读项目交接，找出最值得先验证的一件事。告诉我你依据的文件和判断，先别改文件。

如果它能指出具体文件和一个尚未解决的问题，这份交接就有用了。经常遇到跨项目提醒，再考虑加上共享队列。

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

## 验证范围

旧版的 12 个技能在我的 Codex 中已识别并启用。这次联调检查的是项目接续和待确认队列，尚未逐个验证其余客户端对全部技能的加载。公开模板另有[离线检查](shared-workspace/check.py)，不需要账号。仓库不含我的工作台账、聊天记录或个人档案数据。

## 来源与改动

- [Matt Pocock 的 skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills) 提供了八项技能的原版。[MIT 许可](licenses/Matt-Pocock.txt)
- [Lauren Tan 的 pstack](https://github.com/cursor/plugins/tree/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack) 提供了 `create-verification-skill` 和 `benchmark-checklist` 的原版。[MIT 许可](licenses/Lauren-Tan.txt)

本地版让规格和交接文档留在项目中，调研默认在当前会话完成。具体改动和各项技能的原始链接见[《先读我》第五节](先读我.md)。以上许可证分别适用于对应的上游作品。
