# Config schema (plugin-orchestrator)

This plugin uses `config/plugin-orchestrator.json` to control behavior.

Key fields:
- mode: execute|safe
- writeFiles/runShell: enable write + shell in execute mode
- allowHooks: hooks are OFF by default unless explicitly enabled and approved
- allowMcp: MCP scaffolding can be enabled; MCP is still OFF until configured in target plugin
- mcpPackaging: rust-binary default
- distribution: local|github|marketplace
- docsMode: batch|interactive (interactive uses doc-coauthoring)
