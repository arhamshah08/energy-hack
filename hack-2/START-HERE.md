# Start here

[Hack 2 home](README.md) · [FAQ](FAQ.md) · [Glossary](GLOSSARY.md) · [Catalog](catalog.json)

This page is for a Hack 2 participant who has not seen this repo or power systems.

Hack 2 is a prep guide for Frontier AI x Energy. You pick one track, read the case and the goal, run the starter baseline, then prepare one approach. The catalog is a reference.

Questions and corrections: **arhams@stanford.edu**.

## Pick a track

| Track | The case | Your goal | Open |
|---|---|---|---|
| 1. Grid algorithms | Operators need AC-OPF solves that stay feasible and finish on time. | Beat the locked baseline on PGLib-OPF cases. | [Track 1](track-1-grid-algorithms/README.md) |
| 2. Intelligence per joule | Model serving costs energy; useful answers per joule matter. | Maximize accuracy per joule on a fixed task set. | [Track 2](track-2-intelligence-per-joule/README.md) |
| 3. Self-driving grid | A simulated grid fails if lines stay overloaded. | Survive the most Grid2Op scenarios. | [Track 3](track-3-self-driving-grid/README.md) |

Open models is a shared toolbox, not a fourth track: [open-models](open-models/README.md).

This folder does not publish a Hack 2 date, venue, Devpost URL, or official judging sheet. Each track page states a practice goal. Hidden final tests are marked **proposed**.

## Which track fits which background

| If you already... | Start with |
|---|---|
| Write Python and like solvers or math | [Track 1](track-1-grid-algorithms/README.md) |
| Train or run language models and care about energy | [Track 2](track-2-intelligence-per-joule/README.md) |
| Know control, simulation, or reinforcement learning | [Track 3](track-3-self-driving-grid/README.md) |
| Have no grid background | Track 2 |
| Have no ML background | Track 1 first baseline |

## How to prepare

1. Install Python 3.10 or newer.
2. From the repo root: `python3 -m venv .venv` then `source .venv/bin/activate`. On Windows use `.venv\Scripts\activate`.
3. Open your track page. Read **The case** and **Your goal**.
4. Run **Your first runnable baseline**. Write down the number it prints.
5. Read the must-read list on that track page (3 to 5 links).
6. Pick one approach from **Approaches that have worked**.
7. Pick one row from [problem-statements.md](problem-statements.md) in the same track.
8. Credit every tool you used. Names and links are on your track `references.md` page and in [CREDITS.md](CREDITS.md).

If a command fails, read the official docs linked next to that command. Then email arhams@stanford.edu with the error text.

## How to submit

Submit on Devpost. Link: **TBD**. Put everything else on that Devpost entry: GitHub repo, `results.json` from the benchmark harness, demo video, and slides. The benchmark harness and the `results.json` fields are **TBD**.

1. Open the Devpost page (link **TBD**) and start a draft entry.
2. Link the GitHub repo.
3. Add `results.json` from the benchmark harness.
4. Add a demo video and slides.
5. Submit the draft by the checkpoint (time **TBD**).
6. Submit the final Devpost entry at code freeze (time **TBD**).

Event sequence, with no dates in this repo yet:

1. Draft submission by the checkpoint.
2. Final Devpost deadline at code freeze.
3. Benchmark runs on the linked repos.
4. Expo judging.
5. Finalists.
6. Awards.

## What you can ignore on day one

- The long catalog tables. Open your track `references.md` only when you need a second tool.
- Star counts. They are a snapshot, not a quality score.
- Contests that need a cluster, MATLAB, or a private dataset.
- Training a large model from scratch.

## Where to go next

| Need | Page |
|---|---|
| Track chooser | [README.md](README.md) |
| How to submit | Devpost link **TBD**. See **How to submit** above |
| Ten common questions | [FAQ.md](FAQ.md) |
| Jargon in plain words | [GLOSSARY.md](GLOSSARY.md) |
| Practice problems | [problem-statements.md](problem-statements.md) |
| Public contests | [competitions.md](competitions.md) |
| Who built each tool | [who-built-what.md](who-built-what.md) |
| Machine-readable list | [catalog.json](catalog.json) |
