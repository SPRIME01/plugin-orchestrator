#!/usr/bin/env python3
"""Create a zip of this plugin directory.

Usage:
  python3 scripts/package_plugin.py [output.zip]

The output zip contains the top-level plugin folder (plugin-orchestrator/).
"""

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT.parent / "plugin-orchestrator.zip"

EXCLUDE_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "__pycache__",
    ".mypy_cache",
    ".pytest_cache",
    "dist",
    "build",
    "target",
    "logs",
}
EXCLUDE_FILE_NAMES = {
    ".DS_Store",
    ".env",
}
EXCLUDE_FILE_PREFIXES = {
    ".env.",
}
EXCLUDE_SUFFIXES = {
    ".pyc",
    ".pyo",
    ".pem",
    ".key",
}


def should_exclude(path: Path) -> bool:
    rel = path.relative_to(ROOT)
    if any(part in EXCLUDE_DIRS for part in rel.parts):
        return True
    if path.name in EXCLUDE_FILE_NAMES:
        return True
    if any(path.name.startswith(prefix) for prefix in EXCLUDE_FILE_PREFIXES):
        return True
    if path.suffix in EXCLUDE_SUFFIXES:
        return True
    return False


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT
    out.parent.mkdir(parents=True, exist_ok=True)
    out_abs = out.resolve()

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in ROOT.rglob("*"):
            if not p.is_file():
                continue
            if p.resolve() == out_abs:
                continue
            if should_exclude(p):
                continue
            z.write(p, p.relative_to(ROOT.parent))
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
