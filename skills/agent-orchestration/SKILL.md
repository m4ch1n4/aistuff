---
name: agent-orchestration
description: Coordinate agents using explicit task ownership, dependencies and approval gates.
---
# Agent orchestration
Assign coordinator, workers, reviewer and human decision owner. Give one accountable owner per task. Separate read-only discovery, execution and verification. Use dependency IDs, idempotency keys and artifact references; do not assume shared memory. Transfer minimum authorized context via protocols/handoff.schema.json. Require status and verifiable output. Never delegate to unavailable agents. Gate writes and external disclosure on authorization. If dependency is blocked, provide safe partial output and identify the missing capability.
