#!/usr/bin/env python3
"""Generate Hack 2 track prep guides and per-track catalog reference pages."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HACK2 = ROOT / "hack-2"
CAT = json.loads((HACK2 / "catalog.json").read_text())

TRACKS = {
    "track-1": HACK2 / "track-1-grid-algorithms" / "README.md",
    "track-2": HACK2 / "track-2-intelligence-per-joule" / "README.md",
    "track-3": HACK2 / "track-3-self-driving-grid" / "README.md",
    "open-models": HACK2 / "open-models" / "README.md",
}
REF_TITLES = {
    "track-1": "Track 1 references",
    "track-2": "Track 2 references",
    "track-3": "Track 3 references",
    "open-models": "Open models references",
}
CATS = [
    ("repo", "Repos and tools"),
    ("model", "Models (Hugging Face and open weights)"),
    ("dataset", "Datasets"),
    ("paper", "Papers"),
    ("people", "People and labs"),
    ("community", "Communities"),
    ("competition", "Competitions"),
]


def cell(s):
    return str(s if s is not None else "").replace("|", "/").replace("\n", " ")


def table(rows, category):
    if not rows:
        return "_None in this track. See other track pages and `hack-2/catalog.json`._\n"
    if category == "paper":
        head = "| Name | Authors | Year | Link | Why it is useful |\n|---|---|---|---|---|\n"
        body = ""
        for e in rows:
            year = e.get("year") or ""
            body += f"| {cell(e['name'])} | {cell(e['author'])} | {cell(year)} | [link]({e['url']}) | {cell(e['description'])} |\n"
        return head + body
    if category == "people":
        head = "| Name | Affiliation | Profile | Focus |\n|---|---|---|---|\n"
        body = ""
        for e in rows:
            body += f"| {cell(e['name'])} | {cell(e['author'])} | [profile]({e['url']}) | {cell(e['description'])} |\n"
        return head + body
    head = "| Name | Author / org | License | Stars | What it is and why it is useful |\n|---|---|---|---|---|\n"
    body = ""
    for e in rows:
        stars = "" if e.get("stars") is None else str(e["stars"])
        body += (
            f"| [{cell(e['name'])}]({e['url']}) | {cell(e['author'])} | {cell(e.get('license') or '')} | "
            f"{stars} | {cell(e['description'])} |\n"
        )
    return head + body


INTROS = {
    "track-1": """# Track 1: Grid algorithms

[Start here](../START-HERE.md) · [Hack 2 home](../README.md) · [FAQ](../FAQ.md) · [Glossary](../GLOSSARY.md) · [References](references.md) · [Credits](../CREDITS.md)

Prep guide for participants. The catalog tables live in [references.md](references.md).

## The case

A grid operator has to choose generator setpoints that serve every load at low cost, without overloading lines or pushing voltages out of range. That math is AC optimal power flow (AC-OPF). Operators and planning teams solve it many times a day, and they also solve related unit-commitment problems that decide which plants run.

Who has the problem: grid operators, and the teams that write their planning software.

Why it matters: a slow or failed solve delays a plan. A cheap answer that breaks a line or voltage limit is not usable.

What exists today: nonlinear solvers such as Ipopt, often through [pandapower](https://github.com/e2nIEE/pandapower) or [PowerModels.jl](https://github.com/lanl-ansi/PowerModels.jl). Public test cases live in [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf) and [PGLib-UC](https://github.com/power-grid-lib/pglib-uc). Research on learned warm starts and evolved heuristics is listed in the references.

New words: OPF, AC-OPF, unit commitment, PGLib. Plain definitions are in [GLOSSARY.md](../GLOSSARY.md).

## Your goal

Beat the locked baseline on PGLib-OPF cases: keep every case feasible, then lower cost or solve time.

| Item | Value |
|---|---|
| Deliverable | A Devpost entry that links the GitHub repo, `results.json` from the benchmark harness, a demo video, and slides. The repo holds the solver script and the case scores |
| Metric | Feasibility first, then optimality gap and solve time versus the locked baseline |
| First locked number | pandapower AC-OPF cost near `8081.53` on the built-in IEEE 14-bus case (pandapower 3.5) |
| Later locked baseline | The same public PGLib-OPF cases solved with a classical solver such as HiGHS or Ipopt |

This repo does not publish an official Hack 2 judging sheet. The deliverable and metric above come from [problem-statements.md](../problem-statements.md) (warm-start AC-OPF; PGLib cases) and the Track 1 build path. The exact held-out case list for a final score is **proposed**.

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

## Given to you

| What | Where |
|---|---|
| Starter simulator | Built-in IEEE 14-bus case in pandapower |
| Public benchmark | [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf) and [PGLib-UC](https://github.com/power-grid-lib/pglib-uc) |
| Public contest data | [ARPA-E GO Competition](https://data.openei.org/submissions/5997) cases |
| Learned-solver data | [OPFData](https://huggingface.co/datasets/aigrids/OPFData) |
| Shared models | [open models toolbox](../open-models/README.md) |
| Public practice cases | IEEE 14-bus, then any public PGLib-OPF case you download |
| Hidden final tests | **Proposed.** This repo does not publish a hidden Hack 2 test set |

### Your first runnable baseline

Use [pandapower](https://github.com/e2nIEE/pandapower), credited to Fraunhofer IEE and the University of Kassel. Install from the official [getting started](https://www.pandapower.org/start/) page: `pip install pandapower[all]`. Power flow uses `pp.runpp`. AC optimal power flow uses `pp.runopp`, documented in [Optimization with PYPOWER](https://pandapower.readthedocs.io/en/stable/opf/pypower_run.html).

You need Python 3.10 or newer and a laptop CPU. Run these commands from a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandapower[all]
python3 - <<'PY'
import pandapower as pp
import pandapower.networks as pn

net = pn.case14()
pp.runpp(net)
print("power flow converged:", bool(net.converged))
print("max line loading %:", round(float(net.res_line.loading_percent.max()), 2))

pp.runopp(net)
print("AC-OPF cost:", round(float(net.res_cost), 2))
print("OPF max line loading %:", round(float(net.res_line.loading_percent.max()), 2))
PY
```

On Windows, activate with `.venv\\Scripts\\activate`.

You should see `power flow converged: True` and an AC-OPF cost near `8081.53` on pandapower 3.5. The built-in IEEE 14-bus case is lightly loaded, so max line loading can be only a few percent. Write those numbers down. That is your first baseline.

A later step is to solve a public [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf) case and log cost and runtime.

## How to prepare before the event

1. Install Python 3.10 or newer and run the baseline above.
2. Solve one public [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf) case and write down cost, runtime, and feasibility.
3. Read the must-read list below.
4. Pick one approach: warm start, learned variable fixing, or an evolved heuristic.
5. Skim [problem-statements.md](../problem-statements.md) Track 1 and keep one row.

Must-read (5):

1. [pandapower](https://github.com/e2nIEE/pandapower): run power flow and AC-OPF.
2. [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf): public OPF cases.
3. [DC3](https://arxiv.org/abs/2104.12225): learned optimization with hard constraints.
4. [OPFData](https://arxiv.org/abs/2406.07234): public AC-OPF training sets.
5. [Learning to Fix](https://arxiv.org/abs/2609.39396): ML that speeds up unit commitment.

## Approaches that have worked

- Classical OPF on public cases: [PowerModels.jl](https://github.com/lanl-ansi/PowerModels.jl) with [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf).
- GO Competition solvers: Challenge 1 winners included gollnlp (LLNL). Data: [Challenge 1](https://data.openei.org/submissions/6153). Later rounds: [Challenge 3 notes](https://arxiv.org/abs/2411.12033).
- Learned feasible setpoints: [DC3](https://github.com/locuslab/DC3) and the [DC3 paper](https://arxiv.org/abs/2104.12225).
- Predict and fix unit-commitment binaries: [Learning to Fix](https://arxiv.org/abs/2609.39396), winner of the [EPRI AI-ccelerating Unit Commitment](https://arxiv.org/abs/2609.39396) challenge.
- Evolve a scored heuristic: [FunSearch for unit commitment](https://arxiv.org/abs/2506.12495) and [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve).

## References

Full catalog tables for this track: [references.md](references.md). Shared downloadable models: [open models](../open-models/README.md). Credits: [CREDITS.md](../CREDITS.md).
""",
    "track-2": """# Track 2: Intelligence per joule

[Start here](../START-HERE.md) · [Hack 2 home](../README.md) · [FAQ](../FAQ.md) · [Glossary](../GLOSSARY.md) · [References](references.md) · [Credits](../CREDITS.md)

Prep guide for participants. The catalog tables live in [references.md](references.md).

## The case

Teams that run language models pay for energy on every query. A larger model, a longer reasoning trace, or a wasteful serving stack can raise joules without raising useful answers. Laptop and data-center operators need a way to measure that cost and then get more correct answers per joule.

Who has the problem: people who train or serve models, and operators who pay the power bill.

Why it matters: energy per query sets cost, heat, and how many users a machine can serve.

What exists today: local energy trackers such as [CodeCarbon](https://github.com/mlco2/codecarbon) and [Zeus](https://github.com/ml-energy/zeus), public leaderboards such as [ML.ENERGY](https://ml.energy/leaderboard/) and [AI Energy Score](https://huggingface.co/spaces/AIEnergyScore/Leaderboard), and compression tools such as [AWQ](https://github.com/mit-han-lab/llm-awq).

New words: joule, watt, inference, quantization, RAPL. Plain definitions are in [GLOSSARY.md](../GLOSSARY.md).

## Your goal

Maximize accuracy per joule on a fixed task set.

| Item | Value |
|---|---|
| Deliverable | A Devpost entry that links the GitHub repo, `results.json` from the benchmark harness, a demo video, and slides. The repo holds the measurement script and the accuracy and joule numbers |
| Metric | Accuracy per joule (intelligence per joule). Also report raw accuracy so a cheap wrong system cannot win |
| First locked number | Joules printed by the CodeCarbon baseline below |
| Later locked baseline | The same task set on one stock open model, measured with Zeus or intelligence-per-watt |

This repo does not publish an official Hack 2 judging sheet. The metric comes from [problem-statements.md](../problem-statements.md) (raise intelligence per joule; IPJ and accuracy). A 100-question MMLU or MATH slice is named there as a practice set. The official fixed task set is **proposed**.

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

## Given to you

| What | Where |
|---|---|
| First measurement tool | [CodeCarbon](https://github.com/mlco2/codecarbon) on a laptop CPU |
| Later measurement | [Zeus](https://ml.energy/zeus/getting_started/) or [intelligence-per-watt](https://github.com/HazyResearch/intelligence-per-watt) |
| Public scoreboards | [ML.ENERGY Leaderboard](https://ml.energy/leaderboard/), [AI Energy Score](https://huggingface.co/spaces/AIEnergyScore/Leaderboard) |
| Practice task set | A 100-question MMLU or MATH slice, as named in [problem-statements.md](../problem-statements.md) |
| Shared models | Small open LLMs on this track; time-series models in the [open models toolbox](../open-models/README.md) |
| Public practice cases | The CodeCarbon loop, then one local model on the practice task set |
| Hidden final tests | **Proposed.** This repo does not publish a hidden Hack 2 test set |

### Your first runnable baseline

Use [CodeCarbon](https://github.com/mlco2/codecarbon), credited to the CodeCarbon / ML CO2 Initiative authors. Install and the context-manager example follow the official [quickstart](https://docs.codecarbon.io/latest/tutorials/first-tracking/): `pip install codecarbon`, then `EmissionsTracker` as a `with` block.

You need Python 3.10 or newer and a laptop. A GPU is optional. CodeCarbon measures or estimates CPU, GPU, and RAM energy on the machine that runs the script.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install codecarbon
python3 - <<'PY'
from codecarbon import EmissionsTracker

with EmissionsTracker(project_name="my-first-tracking") as tracker:
    total = 0
    for i in range(10_000_000):
        total += i

print(f"Computation result: {total}")
print(f"Duration: {tracker.final_emissions_data.duration:.2f} seconds")
print(f"Energy consumed: {tracker.final_emissions_data.energy_consumed:.6f} kWh")
print(f"Energy consumed: {tracker.final_emissions_data.energy_consumed * 3.6e6:.1f} J")
print(f"Total emissions: {tracker.final_emissions * 1000:.4f} g CO2eq")
PY
```

On Windows, activate with `.venv\\Scripts\\activate`.

You should see a duration, kilowatt-hours, joules, and grams of CO2. The joule number is your first energy baseline. CodeCarbon also writes `emissions.csv` in the working folder.

After this, measure a small local model with [Zeus](https://ml.energy/zeus/getting_started/) (`pip install zeus`, then `python -m zeus.show_env`) or the [intelligence-per-watt](https://github.com/HazyResearch/intelligence-per-watt) harness. Those tools can need a GPU, RAPL permission, Python 3.13, or a Rust compiler. Read their docs before you install them.

## How to prepare before the event

1. Install Python 3.10 or newer and run the CodeCarbon baseline above.
2. If you can, measure one small local model with Zeus or intelligence-per-watt.
3. Read the must-read list below.
4. Pick one approach: quantization, a reasoning-token cap, or a small-to-large router.
5. Skim [problem-statements.md](../problem-statements.md) Track 2 and keep one row.

Must-read (5):

1. [CodeCarbon](https://github.com/mlco2/codecarbon): first energy measurement.
2. [Intelligence per Watt](https://hazyresearch.stanford.edu/intelligence-per-watt/): IPJ and IPW definitions.
3. [Zeus](https://github.com/ml-energy/zeus): measure model energy.
4. [ML.ENERGY Leaderboard](https://ml.energy/leaderboard/): public joules-per-token scores.
5. [AWQ](https://arxiv.org/abs/2306.00978): 4-bit weight quantization that keeps accuracy.

## Approaches that have worked

- Measure first, then change one thing: [CodeCarbon](https://github.com/mlco2/codecarbon), then [Zeus](https://github.com/ml-energy/zeus).
- Compare public serving energy: [ML.ENERGY Leaderboard](https://ml.energy/leaderboard/) and [AI Energy Score](https://huggingface.co/spaces/AIEnergyScore/Leaderboard).
- 4-bit quantization: [AWQ](https://github.com/mit-han-lab/llm-awq) and [AutoAWQ](https://github.com/casper-hansen/AutoAWQ).
- Cap reasoning tokens and plot accuracy versus joules, as in the Track 2 rows of [problem-statements.md](../problem-statements.md).
- Route easy queries to a smaller model, also listed in [problem-statements.md](../problem-statements.md).

## References

Full catalog tables for this track: [references.md](references.md). Shared downloadable models: [open models](../open-models/README.md). Credits: [CREDITS.md](../CREDITS.md).
""",
    "track-3": """# Track 3: Self-driving grid

[Start here](../START-HERE.md) · [Hack 2 home](../README.md) · [FAQ](../FAQ.md) · [Glossary](../GLOSSARY.md) · [References](references.md) · [Credits](../CREDITS.md)

Prep guide for participants. The catalog tables live in [references.md](references.md).

## The case

A grid operator has to keep supply equal to demand every few minutes, and keep every line inside its thermal limit. When a line overloads, the operator can switch topology, redispatch plants, or curtail load. Software that does this in a simulator is scored on whether the grid stays alive.

Who has the problem: transmission operators, and teams that build assistants for those operators.

Why it matters: a late or unsafe action can cascade into a blackout. A useful agent has to survive scenarios it has not seen.

What exists today: [Grid2Op](https://github.com/Grid2op/grid2op) simulators, public L2RPN contests, and open agents such as [l2rpn-baselines](https://github.com/Grid2op/l2rpn-baselines). Flexibility tools such as [CityLearn](https://github.com/citylearn-project/CityLearn) sit next to this track.

New words: Grid2Op, L2RPN, topology, chronic, DER, VPP. Plain definitions are in [GLOSSARY.md](../GLOSSARY.md).

## Your goal

Survive the most Grid2Op scenarios.

| Item | Value |
|---|---|
| Deliverable | A Devpost entry that links the GitHub repo, `results.json` from the benchmark harness, a demo video, and slides. The repo holds the agent, the survival table, and one replay |
| Metric | Number of scenarios survived. Also report steps survived and decision time |
| First locked number | 50 steps survived on `l2rpn_case14_sandbox` with `DoNothingAgent` and a quiet start |
| Later locked baseline | DoNothing, then a public agent from l2rpn-baselines, on the same public scenarios |

This repo does not publish an official Hack 2 judging sheet. The metric comes from [problem-statements.md](../problem-statements.md) (keep a Grid2Op sandbox alive longer than DoNothing; survival steps) and from public L2RPN contests, which score survival on hidden scenarios. The official Hack 2 scenario list is **proposed**.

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

## Given to you

| What | Where |
|---|---|
| Simulator | [Grid2Op](https://github.com/Grid2op/grid2op), environment `l2rpn_case14_sandbox` |
| Public practice scenarios | The sandbox chronics that download on first run (about 294 MB) |
| Public agents | [l2rpn-baselines](https://github.com/Grid2op/l2rpn-baselines), [GridSentinel](https://github.com/kaust-merge/GridSentinel) |
| Larger public case | `l2rpn_wcci_2022` (118-bus), named in [problem-statements.md](../problem-statements.md) |
| Shared models | Load forecasts from the [open models toolbox](../open-models/README.md) |
| Hidden final tests | **Proposed** for Hack 2. Public L2RPN contests already use hidden scenarios; see [competitions.md](../competitions.md) |

### Your first runnable baseline

Use [Grid2Op](https://github.com/Grid2op/grid2op), credited to RTE France and the Grid2Op contributors. Install from the official docs and README: `pip install grid2op` ([quickstart](https://grid2op.readthedocs.io/en/latest/quickstart.html)) or `pip3 install grid2op` ([GitHub README](https://github.com/Grid2op/grid2op)). The environment loop follows that quickstart. The first agent is `DoNothingAgent`, the do-nothing baseline named on this track's 24-hour path.

You need Python 3.10 or newer, a laptop CPU, and internet for the first environment download. The sandbox data is about 294 MB and lands in `~/data_grid2op`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install grid2op
python3 - <<'PY'
import grid2op
from grid2op.Agent import DoNothingAgent

env = grid2op.make("l2rpn_case14_sandbox")
agent = DoNothingAgent(env.action_space)

obs = env.reset()
reward = env.reward_range[0]
done = False
steps = 0
max_rho = 0.0
while not done and steps < 50:
    act = agent.act(obs, reward, done)
    obs, reward, done, info = env.step(act)
    steps += 1
    max_rho = max(max_rho, float(obs.rho.max()))

print("steps survived:", steps)
print("episode finished:", bool(done))
print("max line loading ratio:", round(max_rho, 3))
env.close()
PY
```

On Windows, activate with `.venv\\Scripts\\activate`.

You should see 50 steps survived, `episode finished: False`, and a max line loading ratio below 1.0 on a quiet sandbox start. That survival count is the number a later agent must beat. `rho` is line loading as a fraction of the thermal limit. `1.0` means 100 percent.

A later step is LightSim2Grid for speed, then a public agent from [l2rpn-baselines](https://github.com/Grid2op/l2rpn-baselines).

## How to prepare before the event

1. Install Python 3.10 or newer and run the DoNothing baseline above.
2. Run the same loop on more sandbox chronics and write down survival.
3. Read the must-read list below.
4. Pick one approach: a reconnect rule, a public L2RPN agent, or a small RL agent.
5. Skim [problem-statements.md](../problem-statements.md) Track 3 and keep one row.

Must-read (5):

1. [Grid2Op quickstart](https://grid2op.readthedocs.io/en/latest/quickstart.html): install and run one episode.
2. [l2rpn-baselines](https://github.com/Grid2op/l2rpn-baselines): public heuristic and RL agents.
3. [GridSentinel](https://github.com/kaust-merge/GridSentinel): L2RPN AI4REALNET 2026 winner.
4. [Maze L2RPN 2022 submission](https://github.com/enlite-ai/maze-l2rpn-2022-submission): public winning agent.
5. [Managing power grids through topology actions](https://arxiv.org/abs/2304.00765): what topology control can and cannot do.

## Approaches that have worked

- Start from DoNothing, then reconnect a line or shed load only when `rho` is high. That is the first Track 3 row in [problem-statements.md](../problem-statements.md).
- Clone a public baseline: [l2rpn-baselines](https://github.com/Grid2op/l2rpn-baselines) or [RL2Grid](https://github.com/emarche/RL2Grid).
- L2RPN WCCI 2022 winner: [enliteAI Maze](https://github.com/enlite-ai/maze-l2rpn-2022-submission).
- L2RPN Paris Region 2023 winner: [La Javaness agent](https://github.com/lajavaness/l2rpn-2023-ljn-agent).
- L2RPN AI4REALNET 2026 winner: [KAUST GridSentinel](https://github.com/kaust-merge/GridSentinel). Contest page: [AI4REALNET](https://ai4realnet.eu/ai-competitions/).

## References

Full catalog tables for this track: [references.md](references.md). Shared downloadable models: [open models](../open-models/README.md). Credits: [CREDITS.md](../CREDITS.md).
""",
    "open-models": """# Open models toolbox

[Start here](../START-HERE.md) · [Hack 2 home](../README.md) · [FAQ](../FAQ.md) · [Glossary](../GLOSSARY.md) · [References](references.md) · [Credits](../CREDITS.md)

Shared toolbox for the three Hack 2 tracks. Downloadable grid and time-series models live here. Tracks 1, 2, and 3 link to this page when a forecast or a grid foundation model helps. The catalog tables are in [references.md](references.md).

This is a toolbox. Pick a Hack 2 track first: [Track 1](../track-1-grid-algorithms/README.md), [Track 2](../track-2-intelligence-per-joule/README.md), or [Track 3](../track-3-self-driving-grid/README.md).

## What you can take from here

| Need | Start with |
|---|---|
| Day-ahead or hourly load forecast | [Chronos-2](https://huggingface.co/amazon/chronos-2) or [TimesFM](https://huggingface.co/google/timesfm-2.5-200m-pytorch) |
| AC-OPF training data | [OPFData](https://huggingface.co/datasets/aigrids/OPFData) |
| Grid foundation model pointers | Entries in [references.md](references.md) |

Read the license on every model card. Some Moirai weights are non-commercial.

## Your first runnable baseline

Use [Chronos](https://github.com/amazon-science/chronos-forecasting), credited to Amazon Science. The current package install is `pip install "chronos-forecasting>=3.0"` from the [Chronos README](https://github.com/amazon-science/chronos-forecasting). Pandas is required for `predict_df` (`pip install 'pandas[pyarrow]'` on the package page). Load Chronos-2 with `BaseChronosPipeline.from_pretrained("amazon/chronos-2")`. The [Chronos-2 quickstart](https://amazon-science.github.io/chronos-forecasting/latest/chronos-2/quickstart/) says CPU works with `device_map="cpu"`. The catalog model card is [amazon/chronos-2](https://huggingface.co/amazon/chronos-2).

You need Python 3.10 or newer, a laptop CPU, and internet for the first weight download. A GPU is faster and optional. Run from the **repo root** so the Hack 1 starter CSV path works. That file is public-domain EIA-930 data cleaned in [hack-1/data/grid-hourly-2025](../../hack-1/data/grid-hourly-2025/README.md).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "chronos-forecasting>=3.0"
pip install "pandas[pyarrow]"
python3 - <<'PY'
import pandas as pd
from chronos import BaseChronosPipeline

pipeline = BaseChronosPipeline.from_pretrained("amazon/chronos-2", device_map="cpu")

df = pd.read_csv(
    "hack-1/data/grid-hourly-2025/us_grid_hourly_2025.csv",
    parse_dates=["utc_time_end"],
)
ciso = df[df.ba == "CISO"].sort_values("utc_time_end").tail(24 * 14)
context_df = pd.DataFrame({
    "item_id": "CISO",
    "timestamp": ciso["utc_time_end"].dt.tz_localize(None),
    "target": ciso["demand_mw"].astype(float),
})
pred_df = pipeline.predict_df(
    context_df,
    prediction_length=24,
    quantile_levels=[0.1, 0.5, 0.9],
)
print("forecast rows:", len(pred_df))
print(pred_df[["timestamp", "0.1", "0.5", "0.9"]].head())
print("median forecast mean MW:", round(float(pred_df["0.5"].mean()), 1))
PY
```

On Windows, activate with `.venv\\Scripts\\activate`.

You should see 24 forecast rows for California ISO (CISO) demand, with 0.1, 0.5, and 0.9 quantiles. The first download of Chronos-2 is about 120 million parameters. Write down the median forecast. A later baseline is a seasonal naive guess: the demand from the same hour one day earlier.

The Chronos README now also documents Chronos-3. This first baseline stays on Chronos-2 because that model card is already in this catalog and runs on CPU.

## How to prepare

1. Run the Chronos-2 baseline from the repo root.
2. Compare it with a seasonal naive guess on the same CISO series.
3. Read [Foundation Models for the Electric Power Grid](https://arxiv.org/abs/2407.09434) if your track needs a grid model, or the [Chronos paper](https://arxiv.org/abs/2403.07815) if you need a forecast.

## References

Full catalog tables for this toolbox: [references.md](references.md). Credits: [CREDITS.md](../CREDITS.md).
""",
}


def render_references(track):
    mine = [e for e in CAT if e["track"] == track]
    counts = Counter(e["category"] for e in mine)
    title = REF_TITLES[track]
    parts = [
        f"# {title}\n\n",
        "[Prep guide](README.md) · [Hack 2 home](../README.md) · [Catalog](../catalog.json) · [Credits](../CREDITS.md)\n\n",
        "Catalog tables for this section. Every entry credits the named authors and organizations. This repo only catalogs them.\n\n",
        f"_{len(mine)} catalog entries in this section._\n",
    ]
    for key, heading in CATS:
        rows = [e for e in mine if e["category"] == key]
        parts.append(f"\n## {heading} ({len(rows)})\n\n")
        parts.append(table(rows, key))
    parts.append(
        "\nSome paper titles came from broad search and sit outside the track question. Skip a row if the title does not match.\n"
    )
    # counts is unused except as a sanity check for empty categories already handled
    _ = counts
    return "".join(parts)


def main():
    for track, path in TRACKS.items():
        path.write_text(INTROS[track])
        ref_path = path.parent / "references.md"
        ref_path.write_text(render_references(track))
        n = sum(1 for e in CAT if e["track"] == track)
        print("wrote", path, "and", ref_path, "entries", n)
    print("total", len(CAT), dict(Counter(e["track"] for e in CAT)), dict(Counter(e["category"] for e in CAT)))


if __name__ == "__main__":
    main()
