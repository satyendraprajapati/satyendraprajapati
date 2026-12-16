"""
check_assets.py - quality check used by the "Quality checks" workflow.

It fails (exit code 1) if:
  - an image used in README.md points to a local file that does not exist
  - any SVG in assets/ is not valid XML
  - the auto-update markers in README.md are missing or broken
  - any file looks like it contains a secret (token / password pattern)

Standard library only. Run locally: python scripts/check_assets.py
"""
import re
import sys
import xml.dom.minidom
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
readme = (ROOT / "README.md").read_text(encoding="utf-8")
errors = []

# 1. local images referenced by README
refs = re.findall(r'(?:src|srcset)="([^"]+)"', readme) + re.findall(r"!\[[^\]]*\]\(([^)\s]+)", readme)
local = sorted({r for r in refs if not r.startswith(("http://", "https://", "data:"))})
for ref in local:
    if not (ROOT / ref).is_file():
        errors.append(f"missing image: {ref}")
print(f"checked {len(local)} local image references")

# 2. every SVG must be valid XML
svgs = sorted((ROOT / "assets").rglob("*.svg"))
for f in svgs:
    try:
        xml.dom.minidom.parse(str(f))
    except Exception as e:  # noqa: BLE001
        errors.append(f"invalid SVG {f.relative_to(ROOT)}: {e}")
print(f"checked {len(svgs)} SVG files")

# 3. auto-update markers
for name in ("activity", "blog"):
    if readme.count(f"<!--START:{name}-->") != 1 or readme.count(f"<!--END:{name}-->") != 1:
        errors.append(f"README marker '{name}' missing or duplicated")

# 4. simple secret scan
secret = re.compile(r"(ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|mongodb(\+srv)?://[^\s:@/]+:[^\s@]+@|AKIA[0-9A-Z]{16})")
for f in ROOT.rglob("*"):
    if f.is_file() and ".git" not in f.parts and f.suffix in {".md", ".py", ".yml", ".yaml", ".json", ".js", ".txt", ".env"}:
        if secret.search(f.read_text(encoding="utf-8", errors="ignore")):
            errors.append(f"possible secret in {f.relative_to(ROOT)}")

if errors:
    print("\n".join("✗ " + e for e in errors))
    sys.exit(1)
print("✓ all checks passed")
