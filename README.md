# AI x energy hackathon resource packs

An open, agent-ready resource pack for AI x energy hackathons: tools, open models, datasets, papers, competitions, and starter baselines.

| Who | What you can do here |
|---|---|
| Hackers | Pick a track, run a starter baseline, then build a 24-hour project |
| Organizers | Reuse tracks, problem statements, starter data, and credited catalogs |
| Researchers | Browse papers, datasets, models, and contests with author credit |
| AI agents | Read `AGENTS.md`, `llms.txt`, and the catalog JSON files |

## Hack 2 tracks as cases

Hack 2 is a prep guide for Frontier AI x Energy. Pick one case.

| Track | The case | Your goal | Open |
|---|---|---|---|
| 1. Grid algorithms | Operators need AC-OPF solves that stay feasible and finish on time. | Beat the locked baseline on PGLib-OPF cases. | [hack-2/track-1-grid-algorithms](hack-2/track-1-grid-algorithms/README.md) |
| 2. Intelligence per joule | Model serving costs energy; useful answers per joule matter. | Maximize accuracy per joule on a fixed task set. | [hack-2/track-2-intelligence-per-joule](hack-2/track-2-intelligence-per-joule/README.md) |
| 3. Self-driving grid | A simulated grid fails if lines stay overloaded. | Survive the most Grid2Op scenarios. | [hack-2/track-3-self-driving-grid](hack-2/track-3-self-driving-grid/README.md) |

Shared toolbox: [hack-2/open-models](hack-2/open-models/README.md). Full Hack 2 chooser: [hack-2/README.md](hack-2/README.md).

## Two hackathons

| Pack | Event | What it covers | Counts | Open |
|---|---|---|---|---|
| **Hack 1** | [SF x MIT Hack Day: Energy](hack-1/guides/event/README.md) (8 Nov 2026, AGI House SF) | Grid-friendly compute: power data centers and distributed compute without straining the grid | 374 catalog resources, 4 tracks, 22 RFQs | [hack-1/README.md](hack-1/README.md) |
| **Hack 2** | Frontier AI x Energy | Prep guide for three tracks, plus a shared open-models toolbox | 1,179 entries, 32 competitions, 20 problem statements | [hack-2/README.md](hack-2/README.md) |

Hack 1 tracks: [sites](hack-1/tracks/1-sites/README.md), [grid capacity](hack-1/tracks/2-grid-capacity/README.md), [load management](hack-1/tracks/3-load-management/README.md), [aggregation](hack-1/tracks/4-aggregation/README.md).

## Start in 5 minutes

1. Read [hack-2/START-HERE.md](hack-2/START-HERE.md) and pick one Hack 2 track.
2. Run one track baseline, for example [Track 2: measure joules on a laptop](hack-2/track-2-intelligence-per-joule/README.md#your-first-runnable-baseline).
3. Pick one practice problem from [hack-2/problem-statements.md](hack-2/problem-statements.md).

Hack 1 path: open [hack-1/README.md](hack-1/README.md) and pick one of the four tracks.

## What's inside

| Folder | What it holds | Count |
|---|---|---|
| [`hack-1/`](hack-1/README.md) | Grid-friendly compute catalog, tracks, tools, starter data, guides | 374 resources |
| [`hack-1/catalog/catalog.json`](hack-1/catalog/catalog.json) | Hack 1 machine-readable catalog | 86 datasets, 91 tools, 39 papers |
| [`hack-1/tools/`](hack-1/tools/README.md) | Free open-source tools grouped by use | 140 tools |
| [`hack-1/data/`](hack-1/data/README.md) | Hourly 2025 US grid demand and generation | 12 operators |
| [`hack-1/guides/rfq/`](hack-1/guides/rfq/README.md) | Ready-made Hack 1 problems | 22 RFQs |
| [`hack-2/`](hack-2/README.md) | Hack 2 prep guide and track cases | 3 tracks |
| [`hack-2/catalog.json`](hack-2/catalog.json) | Hack 2 machine-readable catalog | 1,179 entries |
| [`hack-2/competitions.md`](hack-2/competitions.md) | Contests, prizes, and hackathons | 32 competitions |
| [`hack-2/problem-statements.md`](hack-2/problem-statements.md) | Practice problem library | 20 problems |
| [`hack-2/talks-and-posts.md`](hack-2/talks-and-posts.md) | Public talks and posts | 144 posts |
| [`hack-2/who-built-what.md`](hack-2/who-built-what.md) | Builders grouped by lab, company, and university | 52 builders |
| [`AGENTS.md`](AGENTS.md) | Agent routing for both packs | 2 packs |

## For AI agents

Read [`AGENTS.md`](AGENTS.md) and [`llms.txt`](llms.txt). Hack 1 catalog: [`hack-1/catalog/catalog.json`](hack-1/catalog/catalog.json). Hack 2 catalog: [`hack-2/catalog.json`](hack-2/catalog.json). Pack notes: [`hack-1/AGENTS.md`](hack-1/AGENTS.md), [`hack-1/llms.txt`](hack-1/llms.txt), [`hack-2/AGENTS.md`](hack-2/AGENTS.md), [`hack-2/llms.txt`](hack-2/llms.txt).

## Credits, license, feedback

All entries credit the original authors. See [`hack-2/CREDITS.md`](hack-2/CREDITS.md). Catalog text is CC BY 4.0. Scripts are MIT. See [`LICENSE`](LICENSE).

Questions and corrections: **arhams@stanford.edu**, or the [feedback form](https://forms.gle/k1pnQ4dtvfcGkuGK6). Creators of listed tools: tell us if a credit, license, or link is wrong.

To add a resource, see [`.github/CONTRIBUTING.md`](.github/CONTRIBUTING.md).
