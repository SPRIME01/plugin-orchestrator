#!/usr/bin/env python3
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def fail(msg):
    print("[smoke] FAIL:", msg)
    sys.exit(1)

def ok(msg):
    print("[smoke] OK:", msg)

def main():
    pj = ROOT / ".claude-plugin" / "plugin.json"
    if not pj.exists():
        fail("Missing .claude-plugin/plugin.json")
    try:
        data = json.loads(pj.read_text(encoding="utf-8"))
    except Exception as e:
        fail(f"plugin.json parse error: {e}")
    for k in ("name","description","version"):
        if not data.get(k):
            fail(f"plugin.json missing {k}")
    ok("manifest")

    skills = ROOT / "skills"
    if skills.exists():
        for d in skills.iterdir():
            if d.is_dir() and not (d/"SKILL.md").exists():
                fail(f"Missing SKILL.md in {d.name}")
        ok("skills")
    agents = ROOT / "agents"
    if agents.exists():
        for f in agents.glob("*.md"):
            t = f.read_text(encoding="utf-8").lstrip()
            if not t.startswith("---"):
                fail(f"Agent missing YAML frontmatter: {f.name}")
        ok("agents")
    ok("done")

if __name__ == "__main__":
    main()
