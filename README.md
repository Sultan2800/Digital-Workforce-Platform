# Digital Workforce Platform

**Architecture / Execution Baseline v2.0 — 2026-08-24**

A provider-neutral enterprise runtime for **verifiable digital labor**.

The product is not an LLM wrapper and not a desktop automation bot. A digital employee is a governed runtime entity with identity, role, capabilities, memory, tools, authority, execution targets, approvals, verification, evidence, and audit/replay.

## Core thesis

```text
Digital Employee
    |
    v
Agent Runtime
    |
    v
Action Intent
    |
    v
Assurance Kernel
    |
    +--> Identity / Capability
    +--> Policy / Risk
    +--> Delegation Grant
    +--> Execution Consent
    |
    v
Tool / Connector
    |
    v
Workspace Host / Execution Plane
    |
    v
Verification
    |
    v
Evidence Chain / Audit / Replay
```

The model is an interchangeable reasoning engine. The durable assets are:

1. **Digital Employee Runtime**
2. **Assurance Kernel**
3. **Evidence Model**
4. **Digital Labor Control Bus**
5. **Secret Boundary**
6. **Capability-Bound Delegation**

## What v2.0 implements now

- Typed digital employee definitions and capabilities.
- Typed action intents and risk levels.
- Explicit execution consent.
- Capability-bounded delegation grants.
- Deterministic Assurance Kernel returning ALLOW / DENY / REQUIRE_APPROVAL.
- Digital Labor Control Bus for worker/session registry, steering, pause/resume, queued instructions.
- Provider-neutral model catalog and capability-based selector.
- Strict `SecretReference` abstraction; secret values are never represented in model-facing contracts.
- Typed agent events with visibility boundaries.
- Append-only, hash-chained evidence storage with tamper verification.
- Remote/local workspace execution contracts.
- Unit tests covering critical trust invariants.

## Not implemented yet

- Real model-provider calls.
- Desktop/browser workers.
- Remote Workspace Host transport.
- Temporal durable workflows.
- PostgreSQL persistence.
- Vault backend / credential-injection proxy.
- MCP connector execution.
- Policy DSL.
- Operator Console.
- Production sandboxing / egress control.
- Enterprise identity federation.
- Long-term memory persistence/retrieval.

## Run tests

```bash
PYTHONPATH=src pytest -q
```

See `docs/BASELINE-V2.md` for the complete current architecture and status.
