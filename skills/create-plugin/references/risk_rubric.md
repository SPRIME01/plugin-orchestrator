# Risk Rubric (FAP / Foot-guns)

Use this rubric in every SPEC and every update plan.

For each component (skill/agent/command/hook/MCP):
- Security: secrets, injection, shell safety, least privilege
- Reliability: timeouts, retries, rate limits, caching, offline mode
- UX: discoverability, naming, examples, clear errors
- Maintainability: single responsibility, reuse/wrap, minimal file sprawl
- Privacy/Compliance: PII, logging, retention

For each risk you identify, include:
- Symptom
- Likely cause
- Mitigation
- How we test it
