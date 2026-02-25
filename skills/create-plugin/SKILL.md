---
name: create-plugin
description: Design, generate, update, and package Claude Code plugins end-to-end (skills, agents, hooks, MCP servers) with gated approvals, reuse-first recommendations, Rust-default MCP packaging, and marketplace-ready release scaffolding. Enforces quality gates using skill-judge and doc polishing using writing-clearly-and-concisely. Use when the user asks to create or update a Claude Code plugin, scaffold a plugin, add hooks or MCP servers, or package an installable plugin.
disable-model-invocation: true
---

# create-plugin

This skill is the **orchestration entrypoint** for the `plugin-orchestrator` plugin.

## Leverages these skills (exact names)
- `skill-creator`: create new skills (SKILL.md + bundle resources) when needed.
- `skill-judge`: score every generated SKILL.md; iterate fixes until thresholds pass.
- `Agent Development`: create/update plugin agents; ensure strong description examples.
- `mcp-builder`: design MCP tool surface + schemas + evaluation set; implementation defaults to Rust.
- `doc-coauthoring`: optional interactive docs (disabled by default in config).
- `writing-clearly-and-concisely`: final pass to tighten README/troubleshooting/help/error text.

## Modes
Read plugin config at `config/plugin-orchestrator.json`.

- **execute**: writes files and runs shell/tests (still gated by approvals).
- **safe**: outputs copy/paste file blocks + checklist only; no file writes, no shell.

## Hard gates (always)
1) **SPEC approval**: architecture + risks + file-tree plan
2) **BUILD PLAN approval**: exact file list + generators to be used
3) **Destructive approval** (if applicable): hooks that run shell commands, or MCP tools marked destructive

## Quality gates (default on)
- `skill-judge` must meet:
  - total >= 100
  - D4 (description) >= 14
  - max fix loops: 3
- Docs get a `writing-clearly-and-concisely` pass (batch) unless disabled.
- Agents validated for YAML + strong triggering examples (per `Agent Development`).

## Workflow
### Phase 0 — Create vs Update
Ask: create new plugin or update existing? If update, read the existing tree and produce a diff-first plan.

### Phase 1 — Inventory existing skills for reuse
Scan `~/.claude/skills/` and `./.claude/skills/` where possible.
Output: ranked list (reuse / wrap / ignore).

### Phase 2 — Discovery
Collect: goal, users, environment constraints, distribution target (local/github/marketplace), desired surfaces (skills/agents/commands/hooks/MCP), budget for v1.

### Phase 3 — Recommendations + risks (FAP)
Provide v1 minimal + v2 expansion. For each hook/MCP: blast radius, toggles, test plan, failure symptoms.

### Phase 4 — SPEC (no files yet)
Produce a SPEC with:
- plugin identity
- compatibility contract
- distribution/release plan
- components (skills/agents/commands/hooks/MCP)
- config contract (safe/execute, toggles)
- tests (smoke + MCP healthchecks)
- risks & mitigations
Ask for approval.

### Phase 5 — BUILD PLAN approval
Show exact file tree + which skills will generate each part. Ask to proceed.

### Phase 6 — Build
- Use templates under `skills/create-plugin/templates/` for consistent scaffolding.
- Generate skills via `skill-creator`.
- Judge skills via `skill-judge` and iterate fixes until thresholds pass.
- Generate agents via `Agent Development` and validate YAML.
- Generate MCP design via `mcp-builder`; implement Rust by default; add `--healthcheck`.
- Generate docs (batch) and polish via `writing-clearly-and-concisely`.
- If distribution=marketplace: add `.github/workflows/` templates and `release/RELEASING.md`.

### Phase 7 — Test and verify
- Always add `scripts/smoke.py` to generated plugin.
- In execute mode, run smoke + any build steps (Rust build where feasible).
- Provide troubleshooting with concrete failure diagnostics.

## Safety and security
- Never embed secrets; use env var names only.
- Hooks are disabled by default; require explicit approval to enable.
- Blocklist obviously dangerous shell patterns (see config).
