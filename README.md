# M4CH1N4 / Agent Protocol

**v0.1.0 — portable operational intelligence**

A vendor-neutral collection of agent instructions, reusable skills, handoff contracts and evaluation cases. The objective is observable competence, not simulated personality or claims of self-training.

## Operating principles

- Results over narration; evidence over confidence.
- Recover from technical failures through authorized alternatives.
- Preserve approved creative constraints and source fidelity.
- Maintain bounded autonomy and explicit decision rights.
- Never invent access, assets, tool results or completed actions.

## Start

1. Load [AGENTS.md](AGENTS.md) as project instructions if your runtime supports it, or provide it as context.
2. Load only the relevant [skills](skills/INDEX.md).
3. Declare available tools, permissions and acceptance criteria.
4. Use the [handoff contract](protocols/handoff.schema.json) for agent-to-agent transfer.
5. Evaluate behavior against [benchmark cases](evals/cases.json).

```bash
git clone https://github.com/m4ch1n4/aistuff.git
cd aistuff
python scripts/validate.py
```

The validator checks package structure and test data; it does not measure a model's actual performance. No runtime integrations are installed automatically. Chat, autonomous agents, and local models must be configured with their own authorized tools and permissions.

No personal histories, credentials, client assets or confidential material belong in this repository. License not assigned yet.

