#!/usr/bin/env python3
import json
import sys
from pathlib import Path
from typing import Any, cast

ROOT = Path(__file__).resolve().parents[1]


def fail(msg: str, code: int = 1):
    print(f"[smoke] FAIL: {msg}")
    sys.exit(code)


def ok(msg: str):
    print(f"[smoke] OK: {msg}")


def has_valid_frontmatter(text: str) -> bool:
    lines = text.splitlines()
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i >= len(lines) or lines[i].strip() != "---":
        return False

    j = i + 1
    while j < len(lines):
        if lines[j].strip() == "---":
            return True
        j += 1
    return False


def main():
    pj = ROOT / ".claude-plugin" / "plugin.json"
    if not pj.exists():
        fail(f"Missing {pj}")
    data: dict[str, Any] = {}
    try:
        parsed = json.loads(pj.read_text(encoding="utf-8"))
        if not isinstance(parsed, dict):
            fail("plugin.json top-level must be an object")
        data = cast(dict[str, Any], parsed)
    except Exception as e:
        fail(f"plugin.json not parseable: {e}")
    for k in ("name", "description", "version"):
        if not str(data.get(k, "")).strip():
            fail(f"plugin.json missing required field: {k}")
    ok("plugin.json valid")

    cfg = ROOT / "config" / "plugin-orchestrator.json"
    if not cfg.exists():
        fail(f"Missing config file: {cfg}")
    ok("config present")

    # validate skills
    skills = ROOT / "skills"
    if skills.exists():
        for d in skills.iterdir():
            if d.is_dir():
                md = d / "SKILL.md"
                if not md.exists():
                    fail(f"Skill folder missing SKILL.md: {d}")
        ok("skills look valid")
    else:
        fail("Missing skills/ directory")

    # validate agents
    agents = ROOT / "agents"
    if agents.exists():
        for md in agents.glob("*.md"):
            txt = md.read_text(encoding="utf-8")
            if not has_valid_frontmatter(txt):
                fail(f"Agent missing YAML frontmatter: {md}")
        ok("agents look valid")
    else:
        ok("no agents directory (allowed)")

    ok("Smoke checks completed")


if __name__ == "__main__":
    main()
