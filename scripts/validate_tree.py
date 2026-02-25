#!/usr/bin/env python3
"""Validate plugin-orchestrator plugin tree for required files.

This is intentionally conservative: it's meant to catch common packaging mistakes
before you publish the plugin or rely on it to generate other plugins.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    ROOT / ".claude-plugin" / "plugin.json",
    ROOT / "config" / "plugin-orchestrator.json",
    ROOT / "skills" / "create-plugin" / "SKILL.md",
    ROOT / "agents" / "plugin-planner.md",
    ROOT / "agents" / "plugin-builder.md",
    ROOT / "agents" / "plugin-reviewer.md",
    ROOT / "scripts" / "smoke.py",
    ROOT / "README.md",
    ROOT / "TROUBLESHOOTING.md",
    ROOT / "CHANGELOG.md",
    ROOT / "release" / "RELEASING.md",
]

def main():
    missing = [p for p in REQUIRED if not p.exists()]
    if missing:
        print("[validate_tree] Missing required files:")
        for p in missing:
            print(" -", p.relative_to(ROOT))
        return 1
    print("[validate_tree] OK")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
