# Implementation Plan — Baseline v2.0

## Wave 1: Durable Core

Components: FastAPI, PostgreSQL, Temporal, OpenTelemetry, task/session state machines, immutable policy snapshots.

Tests: crash/restart recovery, idempotent action submission, duplicate-event rejection, side effect cannot execute without decision record, replay reconstructs timeline.

## Wave 2: Model and Tool Runtime

Components: ModelProvider protocol, OpenAI/Anthropic/Google adapters, model catalog persistence, tool registry, MCP adapter, typed stream mapper, retry/fallback/context manager.

Tests: provider swap, malformed event isolation, fallback preserves task state, tool results remain typed/untrusted.

## Wave 3: Workspace Host + Security

Components: authenticated local host, secure discovery, remote steering, browser/shell/API workers, canonical path resolver, egress allowlist, credential broker, secret injection, zero-secret persistence.

Tests: cross-workspace isolation, symlink canonicalization, nested secret call does not persist secret, expired delegation rejected, remote control cannot expand capability, resolved side effect shown to operator.

## Wave 4: TechOps Digital Employee

Initial connectors: email, ITSM/ticket API, browser, knowledge base, restricted diagnostic shell.

Benchmark: minimum 100 deterministic scenarios before pilot.

Metrics: successful completion, correct escalation, unsafe action prevention, approval precision, evidence completeness, mean completion time, cost/task, replay integrity.
