# AGENTS.md

Instructions for coding or chat agents using Hack 2 of this repo.

Hack 2 is a credited catalog of open-source tools and open models for Frontier AI x Energy. Three tracks: grid algorithms, intelligence per joule, and the self-driving grid. Open energy and time-series models live in `open-models/`.

## Start

1. If the user is new, send them to `START-HERE.md`, then `FAQ.md` and `GLOSSARY.md`.
2. Ask which track the user wants. If unsure, show the three tracks plus open models.
3. Read the matching `README.md` and, if needed, filter `catalog.json`.
4. Reply with 3 to 5 credited resources, links, and what is missing.

## Rules

1. Cite the author or org on every resource. Never present catalogued work as ours.
2. Prefer open licenses and public datasets. Flag non-commercial weights (for example some Moirai checkpoints) and registration-only data.
3. Do not invent papers, scores, or star counts. If a number is not in `catalog.json`, say it is unverified.
4. Deduplicate: if a tool is listed on another track, point there instead of repeating it as new.
5. Questions: arhams@stanford.edu.

## Files

| Path | Contents |
|---|---|
| `START-HERE.md` | Newcomer intro, track picker, first-hour checklist |
| `FAQ.md` | Ten newcomer questions and answers |
| `GLOSSARY.md` | Jargon in plain words |
| `catalog.json` | All entries: track, category, name, url, author, license, stars, description |
| `track-1-grid-algorithms/README.md` | Solvers, LLM algorithm design, OPF/UC benchmarks |
| `track-2-intelligence-per-joule/README.md` | Energy measurement, quantization, efficient inference |
| `track-3-self-driving-grid/README.md` | Grid2Op, RL, flexibility, protocols, forecasting |
| `open-models/README.md` | Grid foundation models and time-series foundation models |
| `CREDITS.md` | Sources mined for this catalog |
| `competitions.md` | Contests, prizes, and hackathons |
| `problem-statements.md` | 24-hour problem library |
| `talks-and-posts.md` | Public posts and talks |
| `who-built-what.md` | Builder index |
