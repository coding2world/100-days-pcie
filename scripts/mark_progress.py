#!/usr/bin/env python3
import re
import sys
from datetime import date
from pathlib import Path

if len(sys.argv) < 2:
    print("Usage: python3 scripts/mark_progress.py <day>")
    sys.exit(1)

day = int(sys.argv[1])
root = Path(__file__).resolve().parent.parent
progress = root / "PROGRESS.md"
note = root / "notes" / f"day-{day:03d}.md"

text = progress.read_text(encoding="utf-8")
pattern = re.compile(rf"^(\s*- \[)( |x|X)(\] \[Day {day:03d}\b)", re.M)
new_text = pattern.sub(lambda m: f"{m.group(1)}x{m.group(3)}", text, count=1)
if new_text == text:
    print(f"PROGRESS.md: Day {day:03d} not found or already checked.")
else:
    progress.write_text(new_text, encoding="utf-8")
    print(f"PROGRESS.md: Day {day:03d} checked.")

if note.exists():
    n = note.read_text(encoding="utf-8")
    n = re.sub(r"^status: todo$", "status: done", n, count=1, flags=re.M)
    n = re.sub(r"^date:\s*$", f"date: {date.today().isoformat()}", n, count=1, flags=re.M)
    note.write_text(n, encoding="utf-8")
    print(f"notes/{note.name}: status done.")
