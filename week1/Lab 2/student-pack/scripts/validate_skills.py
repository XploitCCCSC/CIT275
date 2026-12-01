from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".opencode" / "skills"
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def validate_skill(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or text.count("---") < 2:
        errors.append(f"{path}: missing YAML frontmatter")
    name_match = re.search(r"^name:\s*(\S+)\s*$", text, re.MULTILINE)
    description_match = re.search(r"^description:\s*(.+)\s*$", text, re.MULTILINE)
    if not name_match or not NAME_PATTERN.fullmatch(name_match.group(1)):
        errors.append(f"{path}: invalid or missing name")
    elif name_match.group(1) != path.parent.name:
        errors.append(f"{path}: name must match directory")
    if not description_match:
        errors.append(f"{path}: missing description")
    return errors


def main() -> int:
    files = sorted(SKILLS.glob("*/SKILL.md"))
    errors = [error for file in files for error in validate_skill(file)]
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Validated {len(files)} project-local skills")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
