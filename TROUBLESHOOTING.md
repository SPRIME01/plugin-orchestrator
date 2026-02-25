# Troubleshooting

## The plugin doesn't show up / commands missing
- Confirm `.claude-plugin/plugin.json` exists and is valid:
  - `python3 scripts/validate_manifest.py`
- Confirm required tree:
  - `python3 scripts/validate_tree.py`
- Restart/reload Claude Code plugins.

## create-plugin skill not found
- Ensure `skills/create-plugin/SKILL.md` exists.
- Ensure you invoke with namespace:
  - `/plugin-orchestrator:create-plugin`

## Execute mode doesn't write files
- Check `config/plugin-orchestrator.json`:
  - `mode` must be `execute`
  - `writeFiles` must be true
  - You must have approved SPEC + build plan

## Rust MCP build problems
- Ensure Rust toolchain is installed (`rustc`, `cargo`)
- For cross-platform release builds, use the included GitHub workflow:
  - `.github/workflows/release-mcp.yml`
