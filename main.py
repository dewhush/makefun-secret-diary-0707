#!/usr/bin/env python3
"""Write this bounty entry's single diary line to /output/entry.txt."""
from pathlib import Path

ENTRY = "Dear diary: across 1,412 messages, 'we' has only ever meant my work and 'you' has only ever meant the missed deadline."

if __name__ == "__main__":
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
