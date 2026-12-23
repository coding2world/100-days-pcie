#!/usr/bin/env python3
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
text = (root / "PROGRESS.md").read_text(encoding="utf-8")
days = re.findall(r"^\s*- \[([ xX])\] \[Day (\d{3})\b", text, re.M)
done = sum(1 for s, _ in days if s.lower() == "x")
print(f"{done}/{len(days)} days done")
