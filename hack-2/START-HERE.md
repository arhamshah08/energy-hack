# Start here

[Hack 2 home](README.md) · [FAQ](FAQ.md) · [Glossary](GLOSSARY.md) · [Catalog](catalog.json)

This page is for someone who has never seen this repo, these hackathons, or power systems.

Hack 2 is a free catalog of other people's open tools, data, papers, and models for **Frontier AI x Energy**. You pick a track, run one small baseline, then build a 24-hour project on top of that baseline.

Questions and corrections: **arhams@stanford.edu**.

## What this pack is

| Pack | Topic | Who it is for |
|---|---|---|
| [Hack 1](../hack-1/README.md) | Grid-friendly compute: sites, capacity, loads, aggregation | People working on data centers and the grid |
| Hack 2 (this folder) | Frontier AI and energy: solvers, energy per answer, live grid control, open models | People who want to try AI on energy problems |

Hack 2 has **1179 catalog entries**. You do not need to read them all. Start with one track and one runnable example.

This folder does not publish a Hack 2 date, venue, or official judging sheet. Treat the 24-hour paths as a practice plan. Public contests and their metrics are listed in [competitions.md](competitions.md).

## Plain-language picture

The electric grid moves power from generators to homes, factories, and data centers. Operators must keep supply equal to demand every second, keep voltages in range, and keep lines from overheating.

Hack 2 asks four related questions:

1. Can AI help write or speed up the math that plans the grid? That is Track 1.
2. How much useful AI work do you get for each unit of energy? That is Track 2.
3. Can software keep a simulated grid alive in real time? That is Track 3.
4. Which open models can you download today for forecasts or grid math? That is open models.

If a word is new, open [GLOSSARY.md](GLOSSARY.md).

## 10-minute orientation

| Minute | Do this |
|---|---|
| 0 to 2 | Read this page through the track table. |
| 2 to 4 | Open [FAQ.md](FAQ.md) if you still wonder about hardware, judging, or licenses. |
| 4 to 6 | Pick one track below. Open that track page. |
| 6 to 8 | Skim the "If you are new" box and the first baseline commands. |
| 8 to 10 | Open [problem-statements.md](problem-statements.md) and circle one 24-hour problem. |

Then spend the first hour on the checklist at the bottom of this page.

## Which track fits which background

| If you already... | Start with | Why |
|---|---|---|
| Write Python and like optimization, solvers, or math | [Track 1](track-1-grid-algorithms/README.md) | You run a tiny grid case, then try to beat a solver heuristic |
| Train or run language models and care about cost or energy | [Track 2](track-2-intelligence-per-joule/README.md) | You measure energy of a small local job on a laptop |
| Know reinforcement learning, control, or simulation | [Track 3](track-3-self-driving-grid/README.md) | You keep a toy grid alive in Grid2Op |
| Want forecasts or downloadable models first | [Open models](open-models/README.md) | You run one zero-shot load forecast on CPU |
| Have no grid background | Track 2 or open models | Both run on a normal laptop and need less grid vocabulary |
| Have no ML background | Track 1 first baseline | pandapower runs a power flow with a few lines of Python |

You can switch tracks later. Open models is a shared toolbox that the three tracks can use.

## What you can ignore on day one

- The long tables of papers. Many titles came from broad search and are off topic.
- Star counts. They are a snapshot, not a quality score.
- Contests that need a cluster, MATLAB, or a private dataset.
- Training a large model from scratch.

Use the learning path and the first baseline on the track page. Come back to the tables when you need a second tool.

## First-hour checklist

1. Install Python 3.10 or newer.
2. From the repo root, create a virtual environment: `python3 -m venv .venv` then `source .venv/bin/activate`. On Windows use `.venv\Scripts\activate`.
3. Open your track page and run **Your first runnable baseline**.
4. Write down the number it prints: cost, joules, survival steps, or forecast values.
5. Open [problem-statements.md](problem-statements.md) and pick one problem in the same track.
6. Change one thing in the baseline and measure again.
7. Credit every tool you used. Names and links are on the track page and in [CREDITS.md](CREDITS.md).

If a command fails, read the official docs linked next to that command. Then email arhams@stanford.edu with the error text.

## Where to go next

| Need | Page |
|---|---|
| Ten common questions | [FAQ.md](FAQ.md) |
| Jargon in plain words | [GLOSSARY.md](GLOSSARY.md) |
| 24-hour project ideas | [problem-statements.md](problem-statements.md) |
| Public contests and metrics | [competitions.md](competitions.md) |
| Who built each tool | [who-built-what.md](who-built-what.md) |
| Machine-readable list | [catalog.json](catalog.json) |
