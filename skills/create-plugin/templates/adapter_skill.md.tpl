---
name: {{SKILL_NAME}}
description: Adapter that wraps existing skill {{TARGET_SKILL}} to expose it under the plugin namespace.
disable-model-invocation: true
---

# Adapter: {{SKILL_NAME}}

## Purpose
Wrap {{TARGET_SKILL}}; validate inputs; provide consistent errors.

## Steps
1) Validate $ARGUMENTS (reject empty / unsafe patterns)
2) Call {{TARGET_SKILL}}
3) Normalize output
