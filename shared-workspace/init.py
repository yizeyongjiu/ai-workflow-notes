"""Create an independent demonstration workspace. Never merge into an existing tree."""

import argparse
import json
from pathlib import Path
import re
import shutil
import sys

HERE = Path(__file__).resolve().parent


def install(root, hooks):
    root = root.expanduser().resolve()
    if sys.version_info < (3, 10):
        raise SystemExit("需要 Python 3.10 或更高版本")
    if root.exists() or root.is_relative_to(HERE.parent):
        raise SystemExit("请指定仓库以外尚不存在的新目录")
    exe = Path(sys.executable).as_posix()
    script = root / "04-Infrastructure" / "memory.py"
    if hooks and not re.fullmatch(r"[\w ./:-]+", exe + script.as_posix()):
        raise SystemExit(
            "启用 Hook 时，请使用仅含字母、数字、中文、空格、下划线或短横线的路径名"
        )
    root.mkdir(parents=True, exist_ok=False)
    for folder in (
        "02-Knowledge",
        "03-Shared-Skills",
        "04-Infrastructure",
        "05-Private",
        "06-Archive",
    ):
        (root / folder).mkdir()
    shutil.copyfile(HERE / "memory.py", script)
    shutil.copytree(HERE / "templates/global", root / "00-Global")
    command = f'"{exe}" -X utf8 "{script.as_posix()}"'
    entry = (
        (HERE / "templates/entry.md")
        .read_text("utf-8")
        .replace("{{ROOT}}", root.as_posix())
    )
    for name in ("Demo", "Review"):
        project = root / "01-Projects" / name
        shutil.copytree(HERE / "templates/project", project)
        (project / "PROJECT.md").write_text(
            f"# {name}\n\n验证跨端接力与项目隔离。\n", encoding="utf-8"
        )
        (project / "AGENTS.md").write_text(entry, encoding="utf-8")
        if hooks:
            hook = dict(type="command", command=command + " hook", timeout=15)
            for folder, config in [
                (
                    ".codex",
                    {
                        "hooks": {
                            e: [{"hooks": [hook]}] for e in ("UserPromptSubmit", "Stop")
                        }
                    },
                ),
                (
                    ".agents",
                    {
                        "workspace-memory": {
                            e: [hook] for e in ("PreInvocation", "Stop")
                        }
                    },
                ),
            ]:
                (project / folder).mkdir()
                (project / folder / "hooks.json").write_text(
                    json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8"
                )
    print(root / "01-Projects" / "Demo")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument(
        "--hooks", action="store_true", help="生成可供审阅的两个客户端的项目级 Hook"
    )
    args = parser.parse_args()
    install(args.target, args.hooks)
