# Contributing

No GitHub account, or just want to flag something? Use the [feedback form](https://forms.gle/k1pnQ4dtvfcGkuGK6) or email arhams@stanford.edu.

1. Pick the file: `hack-1/catalog/datasets.yaml`, `tools.yaml`, `literature.yaml` or `programs.yaml`.
2. Add one entry following [catalog/SCHEMA.md](../hack-1/catalog/SCHEMA.md). Keep `summary` factual: what it
   is and what it contains, not what to build with it.
3. Run `python3 hack-1/scripts/validate.py` (schema, duplicates) and `python3 hack-1/scripts/check_links.py`. The validator also runs on every pull request.
4. Run `python3 hack-1/scripts/build.py` to refresh the track pages, `catalog/catalog.json` and `llms-full.txt`.
5. Open a pull request.

Hack 2 entries live in `hack-2/catalog.json`. After editing that file, run `python3 hack-2/scripts/validate.py` and `python3 hack-2/scripts/generate_pages.py`. That script rewrites each track prep guide and its `references.md` catalog tables.
