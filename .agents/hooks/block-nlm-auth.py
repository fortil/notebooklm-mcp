#!/usr/bin/env python3
"""Bloquea escrituras dentro de .auth/ en notebooklm-mcp."""
import json
import sys

def emit(obj):
    sys.stdout.write(json.dumps(obj, ensure_ascii=False))
    sys.exit(0)

def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        emit({})
    args = (payload.get("toolCall") or {}).get("args") or {}
    path = str(args.get("Path") or "").replace("\\", "/")
    if "/.auth/" in path or path.startswith(".auth/") or path.endswith("/.auth") or path == ".auth":
        emit({
            "decision": "deny",
            "reason": "Prohibido escribir o versionar archivos dentro de .auth/ en notebooklm-mcp.",
        })
    emit({})

if __name__ == "__main__":
    main()
