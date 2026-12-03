"""Structural smoke test; not a model performance benchmark."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skills = sorted((root / "skills").glob("*/SKILL.md"))
assert len(skills) == 7, f"Expected seven skills, found {len(skills)}"
for skill in skills:
    body = skill.read_text(encoding="utf-8")
    assert body.startswith("---\n")
    assert f"name: {skill.parent.name}\n" in body
    assert "\ndescription: " in body
    assert "\n---\n" in body
cases = json.loads((root / "evals/cases.json").read_text(encoding="utf-8"))
assert len({c["id"] for c in cases}) == len(cases)
assert all(c["scenario"] and c["expected"] for c in cases)
schema = json.loads((root / "protocols/handoff.schema.json").read_text(encoding="utf-8"))
assert set(schema["required"]) <= set(schema["properties"])
assert (root / "AGENTS.md").is_file()
print(f"OK: {len(skills)} skills, {len(cases)} evaluation cases, handoff schema.")
