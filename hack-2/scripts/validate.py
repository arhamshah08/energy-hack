#!/usr/bin/env python3
"""Validate hack-2/catalog.json. No dependencies."""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
entries = json.loads((ROOT / "catalog.json").read_text())
errors = []
TRACKS = {"track-1", "track-2", "track-3", "open-models"}
CATS = {"repo", "model", "dataset", "paper", "people", "community", "competition", "talk"}
REQUIRED = ("track", "category", "name", "url", "author", "description")

for i, e in enumerate(entries):
    for f in REQUIRED:
        if not e.get(f):
            errors.append(f"{i}: missing {f}")
    if e.get("track") not in TRACKS:
        errors.append(f"{i}: bad track {e.get('track')}")
    if e.get("category") not in CATS:
        errors.append(f"{i}: bad category {e.get('category')}")
    if e.get("url") and not str(e["url"]).startswith(("http://", "https://")):
        errors.append(f"{i}: bad url")
    if "\u2014" in json.dumps(e, ensure_ascii=False):
        errors.append(f"{i}: em dash in entry")

# repo URLs unique
repo_urls = [e["url"] for e in entries if e["category"] == "repo"]
for u, n in Counter(repo_urls).items():
    if n > 1:
        errors.append(f"duplicate repo url: {u}")

if len(entries) < 1000:
    errors.append(f"expected 1000+ entries, found {len(entries)}")

for line in errors:
    print(line)
print(f"{len(entries)} entries, {len(errors)} problem(s)", file=sys.stderr)
sys.exit(1 if errors else 0)
