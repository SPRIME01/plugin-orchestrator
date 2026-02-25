#!/usr/bin/env python3
"""Validate .claude-plugin/plugin.json for required fields."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / ".claude-plugin" / "plugin.json"

REQUIRED = ["name", "description", "version"]

def main():
    if not P.exists():
        print("[validate_manifest] Missing .claude-plugin/plugin.json")
        return 1
    try:
        data = json.loads(P.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[validate_manifest] JSON parse error: {e}")
        return 1
    missing = [k for k in REQUIRED if k not in data or not str(data[k]).strip()]
    if missing:
        print("[validate_manifest] Missing/empty fields:", ", ".join(missing))
        return 1
    print("[validate_manifest] OK")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
