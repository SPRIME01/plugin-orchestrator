#!/usr/bin/env python3
"""Suggest a semver bump based on an update plan.

Usage:
  python3 scripts/semver_bump.py <current_version> <change_level>

change_level: patch|minor|major
"""
import sys

def bump(v: str, level: str) -> str:
    parts = v.strip().split(".")
    if len(parts) != 3 or any(not p.isdigit() for p in parts):
        raise ValueError("Version must be semver like 1.2.3")
    major, minor, patch = map(int, parts)
    if level == "patch":
        patch += 1
    elif level == "minor":
        minor += 1
        patch = 0
    elif level == "major":
        major += 1
        minor = 0
        patch = 0
    else:
        raise ValueError("change_level must be patch|minor|major")
    return f"{major}.{minor}.{patch}"

def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    cur, lvl = sys.argv[1], sys.argv[2].lower()
    try:
        print(bump(cur, lvl))
    except Exception as e:
        print("Error:", e)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
