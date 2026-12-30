# 在空目录试跑共享工作区

面向 Windows PowerShell，使用 Python 3.10 或更高版本的标准库。先下载整个仓库并解压，在仓库根目录打开终端。以下路径都相对当前目录。先阅读 [初始化程序](init.py)、[记忆程序](memory.py) 和[项目规则](templates/entry.md)。

## 1　先验证，再创建

```powershell
python --version
python -X utf8 ./shared-workspace/check.py
python -X utf8 ./shared-workspace/init.py "../AI-Demo"
Set-Location "../AI-Demo/01-Projects/Demo"
python -X utf8 ../../04-Infrastructure/memory.py begin
```

检查程序只在临时目录运行，结束后清理。最后一条应显示“无待确认项”。若目标目录存在，初始化会停止，请另选新名字。不要把自己的正式项目目录作为目标。

**想试自动提醒**，在首次创建时把第三条替换为 `python -X utf8 ./shared-workspace/init.py "../AI-Demo" --hooks`。已建好默认版的读者可以另建 AI-Hook-Demo，后续路径相应修改。生成的命令含本机解释器和脚本路径。路径里有特殊符号时可换用简单路径或跳过 Hook。移动目录或更换 Python 后应重新核对路径。

## 2　打开同一个项目

三个客户端都选择刚才的 `AI-Demo/01-Projects/Demo`，各开新会话。只给可信目录所需的访问权限。遇到不能读取父目录的情况，先确认是否可单独允许读取共享文件和运行脚本。若不允许，先用终端手动检查。

| 客户端 | 接入点 | 如何判断生效 |
| --- | --- | --- |
| Codex | AGENTS.md，可选 .codex/hooks.json | 在 Hook 设置或支持 `/hooks` 的 CLI 中审阅路径与命令。提交时注入提醒，符合条件的主会话结束时检查遗漏编号一次 |
| Antigravity | AGENTS.md，可选 .agents/hooks.json | 审阅后在可信项目测试。首次调用可注入提示，结束时同步进度 |
| DeepSeek Harness | AGENTS.md | 新会话检查是否执行 begin 和 end。模板未安装专用 Hook |

没有自动加载规则时，直接告诉助手“请先读当前项目 AGENTS.md 并按约定开始和结束本轮”。能手动读文件和能自动提醒应分开记录。继续做[三轮联调](../docs/三端验收.md)。

## 3　换成自己的项目

从 Demo 复制到同级**新名字**的项目，保留入口和可选 Hook。重写 PROJECT、STATUS、HANDOFF、TASKS，清空复制来的 RECENT，再更新 00-Global/PROJECTS.md。建议在演示开始前复制，确保没有遗留信息。台账按项目目录名区分，不要复用旧名字或随意改名。按需填写全局模板，编辑时只改 managed-history 标记之前的正文。

## 4　停用和备份

先关闭客户端中的相关会话，停用本项目 Hook，改回原先的工作目录。演示目录独立存在，没有注册后台服务或全局配置。留存数据时关闭写入后整份备份，包括 00-Global/ledger.sqlite。只删除 Markdown 无法清除台账。目录中若已有个人成果，先单独保留。不要上传运行目录。

[返回首页](../README.md) · [数据与权限](../docs/记忆与权限.md)
