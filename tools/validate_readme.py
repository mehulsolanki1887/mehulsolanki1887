#!/usr/bin/env python3
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
content = (ROOT / "README.md").read_text(encoding="utf-8")
refs = re.findall(r'\\./(?:assets/[^\\s\"\']+|MehulSolankiDevOps\\.webp)', content)
missing = [ref for ref in refs if not (ROOT / ref[2:]).exists()]
if missing:
    raise SystemExit("Missing assets: " + ", ".join(missing))
print(f"README validated: {len(refs)} local asset references found.")
