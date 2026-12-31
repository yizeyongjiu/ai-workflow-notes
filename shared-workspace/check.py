"""Offline regression checks. Only write to a temporary workspace."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

here = Path(__file__).resolve().parent


def call(cwd, program, *args, data=None, fail=False):
    proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(program), *args],
        cwd=cwd,
        input=json.dumps(data),
        capture_output=True,
        encoding="utf-8",
        timeout=30,
    )
    if (proc.returncode != 0) != fail:
        raise RuntimeError((args, proc.stderr))
    return proc.stdout.strip()


def require(condition, label):
    if not condition:
        raise RuntimeError(label)
    print("PASS", label)


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp) / "共享 Demo"
    init = here / "init.py"
    call(tmp, init, str(root))
    a = root / "01-Projects/Demo"
    require(not (a / ".codex").exists(), "default without hooks")
    call(tmp, init, str(root), fail=True)
    root = Path(tmp) / "联调 Demo"
    call(tmp, init, str(root), "--hooks")
    a = root / "01-Projects/Demo"
    b = a.parent / "Review"
    mem = root / "04-Infrastructure/memory.py"
    for f in (".codex", ".agents"):
        config = json.loads((a / f / "hooks.json").read_text("utf-8"))
        require(mem.resolve().as_posix() in str(config), f)
    call(a, mem, "begin")
    call(a, mem, "note", "PROFILE", "bad", "test", fail=True)
    call(a, mem, "note", "DECISIONS", "bad", "", fail=True)
    k = call(a, mem, "ask", "PROFILE", "演示甲", "test").splitlines()[0]
    require(k in call(b, mem, "end"), "pending across projects")

    def ag(**fields):
        data = {
            "hookEventName": "PreInvocation",
            "invocationNum": 0,
            "cwd": str(a),
            **fields,
        }
        return json.loads(call(a, mem, "hook", data=data))

    first = ag()
    reminder = call(a, mem, "pending")
    require(
        first == {"injectSteps": [{"systemMessage": {"systemMessage": reminder}}]},
        "Antigravity nested message",
    )
    require(ag(invocationNum=1) == {}, "no repeated injection")
    require(
        ag(hookEventName="Stop", terminationReason="NO_TOOL_CALL") == {},
        "Antigravity stop sync only",
    )
    require(ag(cwd=str(tmp)) == {}, "ignore outside workspace")
    codex = json.loads(
        call(a, mem, "hook", data={"hook_event_name": "UserPromptSubmit"})
    )
    require(
        codex
        == {
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": reminder,
            }
        },
        "Codex envelope",
    )
    records = [json.loads(line) for line in call(a, mem, "events").splitlines()]
    require(
        {(row["source"], row["event"], row["result"]) for row in records}
        >= {
            ("Antigravity", "PreInvocation", "inject"),
            ("Antigravity", "PreInvocation", "skip"),
            ("Codex", "UserPromptSubmit", "inject"),
            ("Antigravity", "Stop", "sync"),
            ("CLI", "begin", "sync"),
        }
        and "演示甲" not in str(records),
        "event provenance and redaction",
    )
    require("PreInvocation" not in call(b, mem, "events"), "event isolation")
    stop = {"hook_event_name": "Stop"}
    require(
        json.loads(call(a, mem, "hook", data=stop))["decision"] == "block",
        "missing reminder",
    )
    require(
        call(a, mem, "hook", data=dict(stop, stop_hook_active=True)) == "{}",
        "stop loop guard",
    )
    call(b, mem, "yes", k, "好的", fail=True)
    call(b, mem, "no", k, "否决 " + k)
    profile = root / "00-Global/PROFILE.md"
    require(
        k not in call(a, mem, "pending") and "演示甲" not in profile.read_text("utf-8"),
        "reject",
    )
    k = call(a, mem, "ask", "PROFILE", "演示乙", "test").splitlines()[0]
    call(b, mem, "yes", k, "确认 " + k)
    require("演示乙" in profile.read_text("utf-8"), "accept")
    require(ag() == {}, "empty queue")
    (a / "STATUS.md").write_text("phase 2", encoding="utf-8")
    call(a, mem, "end")
    require(call(a, mem, "history").count("交接或进度文件已更新") == 2, "progress sync")
    call(a, mem, "end")
    require(
        call(a, mem, "history").count("交接或进度文件已更新") == 2,
        "unchanged progress is skipped",
    )
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda n: call(a, mem, "log", f"sample-{n}", "test"), range(6)))
    require(
        call(a, mem, "history").count("sample-") == 6
        and "sample-" not in call(b, mem, "history"),
        "isolation and concurrent logs",
    )
