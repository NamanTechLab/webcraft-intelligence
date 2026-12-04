#!/usr/bin/env python3
"""Lightweight structural validator for the WebCraft Intelligence skill."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
skill = ROOT / "SKILL.md"
errors = []

if not skill.exists():
    errors.append("SKILL.md is missing.")
else:
    content = skill.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        errors.append("YAML frontmatter must start on the first line.")
    else:
        parts = content.split("---", 2)
        if len(parts) < 3:
            errors.append("YAML frontmatter closing delimiter is missing.")
        else:
            frontmatter = parts[1]
            if not re.search(r"(?m)^name:\s*webcraft-intelligence\s*$", frontmatter):
                errors.append("Expected name: webcraft-intelligence in frontmatter.")
            if not re.search(r"(?m)^description:\s*\S", frontmatter):
                errors.append("A non-empty description is required.")
    if len(content.splitlines()) > 500:
        errors.append("SKILL.md exceeds the recommended 500-line limit.")

    # Check relative Markdown links to local files.
    for target in re.findall(r"\]\(([^)]+)\)", content):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        path = (ROOT / target.split("#", 1)[0]).resolve()
        if not path.exists():
            errors.append(f"Broken local reference: {target}")

for required in ["README.md", "LICENSE", "references", "examples"]:
    if not (ROOT / required).exists():
        errors.append(f"Required repository item is missing: {required}")

if errors:
    print("Validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("Basic structure validation passed.")
print("Note: this script does not validate Claude Code runtime behavior or YAML with a full YAML parser.")
