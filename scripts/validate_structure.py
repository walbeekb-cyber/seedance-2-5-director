"""Validate the portable skill, without network or generation calls."""
from pathlib import Path
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
NAME = "seedance-2-5-director"
REQUIRED = {"SKILL.md", "README.md", "INSTALL.md", "LICENSE", "CHANGELOG.md", "templates/PRODUCTION_PLAN.md"}
MODULES = {"ANIME_STYLIZED", "CAPABILITY_NOTES", "COMMERCIAL", "EXAMPLES", "FASHION_BEAUTY", "MUSIC_VIDEO", "NARRATIVE", "PRODUCTION_ROUTER", "REFERENCE_ARCHITECTURE", "REPAIR", "SOCIAL_REALISM", "TECHNICAL_DEMO", "ASSET_DEVELOPMENT", "EDITING_EXTENSION", "EXECUTION", "QUALITY_ASSURANCE", "PROMPT_CRAFT", "ADVANCED_REFERENCES", "AUDIOVISUAL", "MODELARK_ADAPTER"}

def validate(root=ROOT):
    errors = []
    paths = REQUIRED | {"references/" + name + ".md" for name in MODULES}
    for path in sorted(paths):
        f = root / path
        if not f.is_file() or f.is_symlink():
            errors.append("Missing or unsafe file: " + path)
    if errors:
        return errors
    text = (root / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return ["Missing YAML frontmatter"]
    try:
        meta = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        return ["Invalid YAML: " + str(exc)]
    if not isinstance(meta, dict):
        return ["Frontmatter must be a mapping"]
    if meta.get("name") != NAME or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", str(meta.get("name", ""))):
        errors.append("Invalid skill name")
    if len(NAME) > 64:
        errors.append("Name exceeds limit")
    for key, limit in (("description", 1024), ("compatibility", 500)):
        value = meta.get(key)
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            errors.append("Invalid " + key)
    if meta.get("license") != "MIT":
        errors.append("Unexpected license")
    md = meta.get("metadata")
    if not isinstance(md, dict) or not all(isinstance(v, str) for v in md.values()):
        errors.append("Metadata must contain string values")
    elif not re.fullmatch(r"\d+\.\d+\.\d+", md.get("version", "")):
        errors.append("Invalid version")
    if set(meta) - {"name", "description", "compatibility", "license", "metadata", "allowed-tools"}:
        errors.append("Unknown frontmatter keys")
    if len(text.splitlines()) > 500:
        errors.append("SKILL.md exceeds 500 lines")
    refs = set(re.findall(r"(?:references|templates)/[A-Za-z0-9_/-]+\.md", text))
    for ref in sorted(refs):
        if not (root / ref).is_file():
            errors.append("Broken resource: " + ref)
    for path in paths:
        if path.startswith(("references/", "templates/")) and path not in refs:
            errors.append("Unreachable resource: " + path)
    return errors

if __name__ == "__main__":
    errors = validate()
    if errors:
        print("\n".join(["FAIL"] + errors))
        sys.exit(1)
    print("PASS: structure, YAML, metadata and resource links")
