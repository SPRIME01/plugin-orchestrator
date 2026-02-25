# plugin-orchestrator

A Claude Code plugin that **creates other Claude Code plugins** with a gated, reuse-first workflow.

## What it does
- Helps you design a plugin (v1 minimal + v2 upgrades)
- Produces an approveable SPEC and build plan
- Generates skills/agents/MCP servers/docs
- Defaults MCP servers to **Rust** for installability
- Can generate marketplace-ready release scaffolding

## Modes
Config file: `config/plugin-orchestrator.json`

- `mode=execute`: writes files and runs shell/tests (still gated by approvals).
- `mode=safe`: copy/paste output only; no file writes, no shell.

## Entry point
- `/plugin-orchestrator:create-plugin`

## Validation
```bash
python3 scripts/validate_manifest.py
python3 scripts/validate_tree.py
python3 scripts/smoke.py
```

## Packaging
```bash
python3 scripts/package_plugin.py
```
