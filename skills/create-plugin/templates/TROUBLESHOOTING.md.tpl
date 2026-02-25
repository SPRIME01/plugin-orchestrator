# Troubleshooting

## Plugin not loading
**Symptom:** skills/commands don’t show up.
**Checks:**
- `.claude-plugin/plugin.json` exists and has name/description/version
- expected folders exist (`skills/`, `agents/`)
- restart Claude Code / reload plugins

## Skill not found
**Symptom:** `/{{PLUGIN_NAME}}:skill` is unknown.
**Cause:** wrong namespace or missing SKILL.md.
**Fix:** verify `skills/<skill>/SKILL.md` exists.

## MCP issues
**Symptom:** MCP tool calls fail.
**Checks:**
- config/env vars set
- binary exists for your platform
- run healthcheck if provided
