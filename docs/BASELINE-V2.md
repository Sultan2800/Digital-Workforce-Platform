# Digital Workforce Platform — Baseline v2.0

**Frozen:** 24 August 2026

## Product definition

An **Enterprise Digital Labor Runtime with verifiable execution**.

A digital employee is:

```text
Identity + Role + Goals + Skills + Capabilities + Memory + Runtime + Models
+ Tools + Execution Targets + Policy + Authority + Delegation + Consent
+ Verification + Evidence + Evaluation
```

## Architecture v2

```text
ENTERPRISE CONTROL PLANE
        |
        v
DIGITAL LABOR CONTROL BUS
(discovery / steering / pause / resume / handoff)
        |
        v
DIGITAL EMPLOYEES
        |
        v
AGENT RUNTIME
  |       |        |
Context Memory Model Catalog
        |
        v
ACTION INTENT
        |
        v
ASSURANCE KERNEL
Policy / Risk / Delegation / Consent
        |
        v
TOOL / CONNECTOR
        |
        v
WORKSPACE HOST
(local / VM / container / DC / cloud)
        |
        v
EXECUTION PLANE
        |
        v
SECRET BOUNDARY
        |
        v
VERIFICATION
        |
        v
EVIDENCE HASH CHAIN
        |
        v
AUDIT / REPLAY
```

## Intelligence adopted

| Finding | Pattern adopted | Subsystem |
|---|---|---|
| Cursor Desktop Bridge | supervisor discovers/steers existing sessions | Control Bus |
| xAI Computer Hub | remote control plane + local workspace server | Workspace Host |
| Claude Code modern runtime | persistent workers + declarative model capabilities | Runtime / Model Gateway |
| Claude Managed Agents | credential proxy outside sandbox | Secret Boundary |
| OpenAI Codex secret-transcript issue | redact before persistence | Secret Boundary |
| OpenAI Codex event leakage | typed internal/user event separation | Event Bus |
| Google ADK agent-to-agent issue | messages do not confer authority | Delegation Grants |
| Microsoft Copilot autorun issue | Input != Intent != Authorization != Consent != Execution | Assurance Kernel |
| Cross-agent symlink/sandbox disclosures | canonical target + truthful approval + host isolation | Execution Security |

## Non-negotiable invariants

1. Model != Agent != Runtime != Tool != Execution Host.
2. No external side effect bypasses the Assurance Kernel.
3. Agent-to-agent text is data, not authorization.
4. Secret material never enters model/transcript/evidence/telemetry contracts.
5. Internal diagnostic/reasoning events cannot silently become user messages.
6. Approval operates on canonical resolved targets.
7. Evidence is append-only and tamper-evident.
8. Execution targets are replaceable and may remain completely inside the customer environment.
9. Model selection is capability/policy based, not provider-hardcoded.
10. LLMs handle ambiguity; deterministic software handles enforceable logic.

## Current implementation state

### Implemented now

- Digital employee/capability contracts
- Action Intent
- Execution Consent
- Assurance Kernel reference implementation
- Delegation Grant + non-escalation rule
- Control Bus registry + steer/pause/resume/terminate
- Typed Agent Events + visibility guard
- SecretReference + recursive logging redaction
- Declarative Model Catalog + selector
- WorkspaceTarget contracts
- Append-only hash-chained Evidence + integrity verification
- 9 core invariant tests

### Designed, not yet implemented

- PostgreSQL durable stores
- Temporal workflows
- real model adapters
- tool registry/MCP
- connector SDK
- browser/desktop/API/shell workers
- customer Workspace Host daemon
- authenticated remote control protocol
- vault/credential injection proxy
- policy DSL
- canonical-path security gate
- network egress policy
- memory engine
- operator console
- full replay UI
- eval benchmarks

## Engineering waves

### Wave 0 — DONE
Freeze the core contracts/trust boundaries implemented in this baseline.

### Wave 1 — Durable Core
FastAPI + PostgreSQL + Temporal + OpenTelemetry. Persist employees, sessions, tasks, action intents, decisions, delegations, approvals, evidence metadata.

Acceptance: crash-safe task state; replayable timeline; every side effect has a policy decision.

### Wave 2 — Model + Tool Runtime
Provider adapters, tool registry, MCP, retry/recovery, artifact separation, typed streaming events.

Acceptance: same task on two providers; model switch does not change tool contracts; internal channels cannot leak into user events.

### Wave 3 — Secure Workspace Host
Authenticated host, remote control channel, browser/API/shell workers, canonical target resolution, network egress policy, credential proxy.

Acceptance: control plane steers worker without receiving customer secrets; no secret in transcript/evidence/log; canonical side effect before approval; customer-hosted mode works.

### Wave 4 — First Digital Employee
**TechOps / IT Service Desk** vertical slice:

```text
Email/Ticket -> classify -> knowledge -> diagnose -> action proposal
-> assurance -> approval if needed -> execute -> verify -> evidence -> close/escalate
```

### Wave 5 — Productization
Operator Console, SSO/RBAC, policies, connector catalog, deployment profiles, cost/latency dashboards, eval regression suite, Saudi enterprise controls.

## Definition of Done

A task is complete only when:

```text
Task accepted
AND identity resolved
AND capability authorized
AND policy snapshot recorded
AND delegation valid (if applicable)
AND consent satisfied
AND execution completed
AND result verified
AND evidence committed
AND replay timeline valid
```

## Clean-room rule

```text
Observed Pattern -> Architecture Finding -> ADR -> Independent Contract -> Clean Implementation -> Test
```

No proprietary leaked source, private credentials, hidden unauthorized access endpoints, or vendor-specific bypass code enters production.

## Current truth

The linked `Digital-Workforce-Platform` GitHub repository was empty before this baseline. Therefore:

- Architecture: **v2.0 defined**.
- Core trust contracts: **implemented now**.
- Production durable runtime: **not built yet**.
- Remote Workspace Host: **not built yet**.
- Real digital employee vertical slice: **not built yet**.
- Next target: **Wave 1 Durable Core**, then **Wave 2 Model/Tool Runtime**.
