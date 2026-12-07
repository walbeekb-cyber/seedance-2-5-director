"""Create deterministic, allowlisted runtime ZIPs."""
from pathlib import Path
import hashlib
import zipfile
import re
from validate_structure import ROOT, NAME, REQUIRED, MODULES, validate

def build(root=ROOT, out=None):
    errors = validate(root)
    if errors:
        raise ValueError("; ".join(errors))
    out = Path(out or root / "dist")
    out.mkdir(parents=True, exist_ok=True)
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', skill, re.M).group(1)
    paths = sorted(REQUIRED | {"references/" + n + ".md" for n in MODULES})
    results = []
    for label, prefix in (("agensi", ""), ("portable", NAME + "/")):
        dest = out / (NAME + "-" + version + "-" + label + ".zip")
        with zipfile.ZipFile(dest, "w", compression=zipfile.ZIP_DEFLATED) as z:
            for path in paths:
                info = zipfile.ZipInfo(prefix + path, date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(info, (root / path).read_bytes())
        with zipfile.ZipFile(dest) as z:
            assert z.testzip() is None
            assert z.namelist() == [prefix + path for path in paths]
        results.append(dest)
    (out / "SHA256SUMS.txt").write_text("".join(hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.name + "\n" for p in results), encoding="utf-8")
    return results

if __name__ == "__main__":
    for p in build():
        print(p)
