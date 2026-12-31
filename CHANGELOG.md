# 更新记录

## v0.2.1 · 2026-12-31 · 提醒与运行记录

- 按 Antigravity 的 PreInvocation 协议嵌套 systemMessage。首次调用且队列非空时返回提醒，后续调用跳过。Stop 只同步进度，不强制模型续答。
- 在本地 ledger.sqlite 的独立表 hook_events 记录最近 2,000 个事件。字段只有时间、项目目录名、来源、事件、结果。项目名可能涉及隐私，分享截图前请检查。业务台账的保留方式不变。
- 离线测试核对两种消息结构、空队列、重复调用、项目隔离和连续进度记录。离线测试使用合成输入，不能代替客户端联调。

### 从 v0.2 升级

1. 在仓库根目录执行 `python -X utf8 shared-workspace/check.py`，确认离线测试通过。
2. 暂停工作区写入，备份原脚本和 00-Global 目录，将仓库的 [memory.py](shared-workspace/memory.py) 复制到运行工作区的 `04-Infrastructure/memory.py`。如有自定义改动，请先比对。无需重新初始化，原有 Hook 命令和队列可保留。
3. 在已启用 Hook 的项目里打开新对话，只让助手回复“收到”，不手动运行脚本。等回答结束后，在项目目录的终端执行下方命令。尚未启用 Hook 时先看[安装说明](shared-workspace/README.md)。

```powershell
python -X utf8 ../../04-Infrastructure/memory.py events
```

按时间从新到旧显示本项目最近 30 条事件。无输出表示没有可用记录。对照发消息的时间和客户端检查下表。

| 来源 | 事件 | 结果 |
| --- | --- | --- |
| Antigravity | PreInvocation | empty 表示队列为空，inject 表示已生成提醒，skip 表示跳过后续调用 |
| Codex | UserPromptSubmit | empty 或 inject |
| 两端各自的 Hook | Stop | sync 表示完成同步，Codex 在漏掉编号时可能返回 block |
| CLI | begin / end | sync 表示用户或助手调用了脚本，单凭它无法确认 Hook 已触发 |

来源根据请求格式区分，模拟请求也能生成记录。请结合实际会话时间判断。inject 只说明脚本生成了响应，模型是否收到、是否在答复中提醒，还需用演示项目的[待确认测试](docs/三端验收.md)核对。DSH 继续使用项目指令。

## v0.2 · 2026-12-30 · 共享工作区

- 补充项目目录、交接、资料确认和任务分工方法。新增第二篇心得、演示案例与三端验收步骤。
- 从个人配置提取独立的 Windows 演示模板，加上空目录初始化、可选 Hook、SQLite 台账和离线检查。
- 修正公开版中多次进度变更因记录文字相同而合并的问题。保留原有技能、许可和第一篇心得。

## v0.1 · 首版回顾

整理四个工具的分工、两版通用提示词和八种用法，收录两项自编与十项适配技能。这里的版本号用于标记内容阶段。
