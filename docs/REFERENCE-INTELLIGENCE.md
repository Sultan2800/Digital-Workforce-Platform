# Architecture Intelligence Register

Patterns to study; not code to copy.

| Source / finding | Pattern adopted | Project subsystem |
|---|---|---|
| Cursor Desktop Bridge | supervisor discovers and steers existing sessions | Digital Labor Control Bus |
| xAI Computer Hub / workspace host | remote control plane + local workspace server | Workspace Host |
| Claude Code modern runtime | persistent/background workers; capability-driven catalog | Runtime / Model Gateway |
| Claude Managed Agents | credential proxy outside sandbox | Secret Boundary |
| OpenAI Codex secret transcript issue | redact before persistence; typed sensitive value path | Secret Boundary |
| OpenAI Codex event leakage | typed internal/user event separation | Event Bus |
| Google ADK agent-to-agent issue | messages do not confer privilege | Delegation Grants |
| Microsoft Copilot autorun issue | input, intent, auth, consent, execution separate | Assurance Kernel |
| Multi-agent sandbox/symlink disclosures | canonical target + truthful approval + host isolation | Execution Security |

Research rule:

```text
Research artifact -> finding -> risk analysis -> ADR -> clean-room implementation -> test
```
