"""Exercise the released watcher against disposable Claude Code and Codex sessions."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time


def append(path, event):
    event["timestamp"] = datetime.now(timezone.utc).isoformat()
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event) + "\n")


def verify(command):
    with tempfile.TemporaryDirectory(prefix="Watcher test ") as temp:
        env = dict(os.environ, HOME=temp, USERPROFILE=temp, CLAUDE_CONFIG_DIR=temp)
        root = Path(temp)
        project = root / "projects" / "example"
        project.mkdir(parents=True)
        session = project / "activity.jsonl"
        append(session, {"type": "user", "message": {"role": "user", "content": "Read the local document."}})
        isolated = command + ["--no-agent", "--no-desktop"]

        frame = subprocess.check_output(
            isolated + ["--dump", "120", "36"], env=env, timeout=20
        ).decode("utf-8")
        assert "session activity" in frame, frame

        rollout = root / "rollout.jsonl"
        append(rollout, {"type": "session_meta", "payload": {"id": "rollout1", "cwd": temp}})
        call = {"type": "tool_use", "id": "call01", "name": "Read", "input": {"file_path": "notes.txt"}}
        claude_event = {"type": "assistant", "message": {"role": "assistant", "content": [call]}}
        shell = {"type": "function_call", "call_id": "call02", "name": "shell",
                 "arguments": json.dumps({"command": "pwd"})}
        codex_event = {"type": "response_item", "payload": shell}

        for source, args, event in [
            (session, [], claude_event),
            (rollout, ["--no-claude", "--codex", str(rollout)], codex_event),
        ]:
            with subprocess.Popen(isolated + args + ["--summary", "--wait", "3"],
                                  env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT) as watcher:
                time.sleep(1)
                assert watcher.poll() is None, watcher.stdout.read()
                append(source, event)
                try:
                    output = watcher.communicate(timeout=15)[0].decode("utf-8")
                except subprocess.TimeoutExpired:
                    watcher.kill()
                    raise
                assert watcher.returncode == 0, output
                assert re.search(r"unreadable 0 · tool calls 1 · errors 0", output), output
                print(f"{source.name}: detected one tool call written after startup")


if __name__ == "__main__":
    verify(sys.argv[1:])
