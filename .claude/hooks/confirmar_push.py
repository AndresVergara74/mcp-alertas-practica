import json
import re
import sys

datos = json.load(sys.stdin.buffer)
comando = datos.get("tool_input", {}).get("command", "")

if re.search(r"\bgit\b[^;&|\n]*\bpush\b", comando):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": "Hook del proyecto: confirma antes de hacer push.",
        }
    }))
