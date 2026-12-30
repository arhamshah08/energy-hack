# FAQ

[Start here](START-HERE.md) · [Glossary](GLOSSARY.md) · [Hack 2 home](README.md) · [Catalog](catalog.json)

Ten questions a newcomer is likely to ask, ranked by how much they block a first hour. Answers point into this repo. Catalog names belong to the cited authors.

## 1. What is this repo, and where do I start?

This repo holds two packs. Hack 1 is grid-friendly compute. Hack 2 is a prep guide for Frontier AI x Energy.

If you are new to Hack 2, start at [START-HERE.md](START-HERE.md). Then open one track page, read the case and the goal, and run its first baseline. [catalog.json](catalog.json) is a long machine-readable list for search and agents.

## 2. Which track should I pick?

Pick by the work you already know how to do.

| Track | Question | Good first tool in the catalog |
|---|---|---|
| [Track 1](track-1-grid-algorithms/README.md) | Can an agent write a better grid solver? | [pandapower](https://github.com/e2nIEE/pandapower) |
| [Track 2](track-2-intelligence-per-joule/README.md) | How much intelligence do you get per joule? | [CodeCarbon](https://github.com/mlco2/codecarbon) |
| [Track 3](track-3-self-driving-grid/README.md) | Can software operate the grid safely in real time? | [Grid2Op](https://github.com/Grid2op/grid2op) |
| [Open models](open-models/README.md) | Shared toolbox: which open grid and time-series models can you download today? | [Chronos](https://github.com/amazon-science/chronos-forecasting) |

A fuller match by background is on [START-HERE.md](START-HERE.md).

## 3. What hardware and software do I need?

For the first baselines you need a laptop, Python 3.10 or newer, and internet for the first install.

| Baseline | Extra hardware | Notes |
|---|---|---|
| Track 1 pandapower | None | CPU is enough |
| Track 2 CodeCarbon | None | Measures or estimates local CPU, GPU, and RAM energy |
| Track 3 Grid2Op | None | First run downloads the sandbox data, about 294 MB |
| Open models Chronos-2 | None | CPU works. A GPU is faster, not required |

Later work can need more:

- [Zeus](https://github.com/ml-energy/zeus) GPU energy reads need an NVIDIA, AMD, or Apple Silicon setup that Zeus can see. CPU energy on Linux often needs permission to read RAPL counters.
- [intelligence-per-watt](https://github.com/HazyResearch/intelligence-per-watt) asks for Python 3.13, a Rust compiler, and a local runtime such as Ollama.
- Some Track 1 solvers are Julia, MATLAB, or commercial. Prefer open Python tools unless you already have that stack.
- [PGLib-UC](https://github.com/power-grid-lib/pglib-uc) unit commitment often wants a MIP solver such as [HiGHS](https://github.com/ERGO-Code/HiGHS).

## 4. How do I run my first baseline?

Open the track page and copy the commands under **Your first runnable baseline**.

| Track | Page |
|---|---|
| Track 1 | [track-1-grid-algorithms/README.md](track-1-grid-algorithms/README.md) |
| Track 2 | [track-2-intelligence-per-joule/README.md](track-2-intelligence-per-joule/README.md) |
| Track 3 | [track-3-self-driving-grid/README.md](track-3-self-driving-grid/README.md) |
| Open models | [open-models/README.md](open-models/README.md) |

Each baseline uses a catalog tool and follows that tool's public install docs. After it prints a number, change one thing and run it again.

## 5. What is AC-OPF, and why does it matter?

Power flow asks: given loads and generator setpoints, what are the voltages and line flows?

**OPF** means optimal power flow. It asks a harder question: which generator setpoints serve the loads at lowest cost while staying inside voltage and line limits?

**AC-OPF** uses the full alternating-current equations. Those equations are nonlinear. They are closer to real grid physics, and they are slower to solve.

**DC-OPF** uses a linear shortcut. It is faster and less accurate.

This matters because grid operators solve OPF many times a day. A faster or more reliable solver, or a learned helper that still respects the limits, can save time and money. Track 1 is built around that problem. A public benchmark family is [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf). A short definition list is in [GLOSSARY.md](GLOSSARY.md).

## 6. What can I build in 24 hours?

Build one small loop: baseline, one change, a score, a plot.

Use [problem-statements.md](problem-statements.md). Each row already names data, a baseline, a metric, and a one-day scope. Examples:

- Track 1: solve a few PGLib cases, then add one warm start or variable-fixing rule.
- Track 2: lock an energy baseline, apply 4-bit quantization, remeasure joules per query.
- Track 3: beat a Grid2Op do-nothing agent on the sandbox grid.
- Open models: forecast one load series with Chronos-2 and compare with a seasonal naive guess.

Each track page also has a prepare checklist and a short list of approaches that have worked.

## 7. How is a project judged?

This repo does not publish an official Hack 2 judging sheet, prize list, event date, or Devpost URL.

Submit on Devpost (link **TBD**). The Devpost entry should link the GitHub repo, `results.json` from the benchmark harness, a demo video, and slides. See **How to submit** on [START-HERE.md](START-HERE.md).

Each track page states a practice goal and metric. Values that are not already in this repo are marked **proposed**. You can also use the metric on the problem row you chose. Public contests keep their own metrics in [competitions.md](competitions.md). For example, L2RPN scores survival and operation on hidden Grid2Op scenarios. ML.ENERGY reports joules per token. AI Energy Score reports watt-hours per 1,000 queries.

A clear demo shows:

1. The baseline number.
2. Your number on the same data.
3. Whether the answer is still feasible or accurate.
4. The tools and authors you used.

## 8. How do I use 1179 catalog entries without getting lost?

Use this order:

1. [START-HERE.md](START-HERE.md)
2. One track page: the case, the goal, the first baseline, the must-read list
3. [problem-statements.md](problem-statements.md)
4. Only then that track's `references.md` tables, filtered by the tool you already ran

Counts in this pack:

| Slice | Entries |
|---|---|
| Track 1 | 443 |
| Track 2 | 314 |
| Track 3 | 303 |
| Open models | 119 |
| Total | 1179 |
| Competition rows in catalog.json | 33 |
| Unique contests on competitions.md | 32 |

The extra catalog row is a second CityLearn Challenge entry with the same AIcrowd URL. Both rows stay. [competitions.md](competitions.md) lists that contest once.

[catalog.json](catalog.json) is for search and agents. [who-built-what.md](who-built-what.md) groups builders. [talks-and-posts.md](talks-and-posts.md) is optional background.

Some paper titles sit outside energy. They came from broad mining. Skip a row if the title does not match your track question. Use the track case, the goal, and the first baseline as the recommended starting point.

## 9. What needs a GPU, API key, paid solver, or special license?

The first baselines run on a laptop CPU with public packages.

Watch for these flags in the catalog tables:

| Flag | What to do |
|---|---|
| Empty license or `NOASSERTION` | Open the project page and read the license before you reuse code |
| `CC-BY-NC-4.0` or other non-commercial terms | Fine for a hack demo only if the license allows your use. Some Moirai weights are non-commercial |
| Registration required | Example: Pecan Street Dataport. Prefer open data first |
| MATLAB, Julia, or a commercial solver | Skip on day one unless you already have it |
| Hugging Face download | Chronos-2 can download without a token. A token only raises rate limits |
| GPU | Needed for large local LLMs and for some Zeus GPU measurements. Not needed for the first baselines |

Prefer open licenses and public datasets. If a row is unclear, ask the author page, not this catalog.

## 10. How is Hack 2 different from Hack 1, and who do I ask?

| | Hack 1 | Hack 2 |
|---|---|---|
| Theme | Grid-friendly compute | Frontier AI x Energy |
| Tracks | Sites, capacity, loads, aggregation | Solvers, intelligence per joule, self-driving grid, open models |
| Starter data in the repo | Hourly 2025 US grid CSV files | No bundled CSV. Baselines download public cases or model weights |
| Event notes | [Hack 1 event page](../hack-1/guides/event/README.md) | No Hack 2 event page in this repo |

Use Hack 1 when the question is where compute can connect and how it can flex. Use Hack 2 when the question is solvers, model energy, live grid control, or open models.

Questions and corrections: **arhams@stanford.edu**. Feedback form: [forms.gle/k1pnQ4dtvfcGkuGK6](https://forms.gle/k1pnQ4dtvfcGkuGK6).
