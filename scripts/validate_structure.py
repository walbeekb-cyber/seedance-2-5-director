#!/usr/bin/env python3
from pathlib import Path
import re, sys

root = Path(__file__).resolve().parents[1]
skill = root / "SKILL.md"
errors = []
if not skill.exists(): errors.append("SKILL.md missing")
else:
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---\n"): errors.append("missing YAML frontmatter")
    m = re.search(r"^name:\s*([^\n]+)", text, re.M)
    name = m.group(1).strip() if m else ""
    if name != root.name: errors.append(f"name '{name}' must match folder '{root.name}'")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name): errors.append("invalid skill name")
    lines = text.count("\n") + 1
    if lines > 500: errors.append(f"SKILL.md has {lines} lines; keep under 500")
for rel in ["README.md","INSTALL.md","LICENSE","references/PRODUCTION_ROUTER.md","references/REPAIR.md"]:
    if not (root/rel).exists(): errors.append(f"missing {rel}")
if errors:
    print("FAIL")
    for e in errors: print("-", e)
    sys.exit(1)
print("PASS")
print(f"Validated {root}")
