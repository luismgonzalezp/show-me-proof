"""Checks the SKILL.md header: name, description and the length limits agents enforce."""
import pathlib
import sys

path = pathlib.Path(__file__).resolve().parents[1] / "skills" / "show-me-proof" / "SKILL.md"
text = path.read_text(encoding="utf-8")
if not text.startswith("---\n"):
    sys.exit("SKILL.md must start with a --- header")
header = text.split("---\n", 2)[1]
fields = dict(line.split(": ", 1) for line in header.strip().splitlines())
errors = []
if fields.get("name") != "show-me-proof":
    errors.append("name must be show-me-proof")
if not 0 < len(fields.get("description", "")) <= 1024:
    errors.append("description must be 1-1024 characters")
if errors:
    sys.exit("\n".join(errors))
print(f"SKILL.md ok ({len(fields['description'])}-character description)")
