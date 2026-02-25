# Releasing plugin-orchestrator

## Preflight
- `python3 scripts/validate_manifest.py`
- `python3 scripts/validate_tree.py`
- `python3 scripts/smoke.py`

## Version bump
- Update `.claude-plugin/plugin.json`
- Update `CHANGELOG.md`

## MCP binaries (optional)
If you ship the MCP server with this plugin:
- Use `.github/workflows/release-mcp.yml` to build target binaries
- Attach artifacts to a GitHub Release

## Package
- `python3 scripts/package_plugin.py`
