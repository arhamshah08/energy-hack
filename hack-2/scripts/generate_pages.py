#!/usr/bin/env python3
"""Generate Hack 2 track README tables from catalog.json."""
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
    "track-1": """# Track 1: Algorithms That Write Better Grid Algorithms

[Start here](../START-HERE.md) · [Hack 2 home](../README.md) · [FAQ](../FAQ.md) · [Glossary](../GLOSSARY.md) · [Catalog](../catalog.json) · [Credits](../CREDITS.md)

> **If you are new**
>
> This track asks whether AI can write or speed up the math that plans the grid. You do not need a power-systems job. You do need Python.
>
> Start with the baseline below. Then read [AC-OPF in the FAQ](../FAQ.md) and the [glossary](../GLOSSARY.md). Skip the long paper tables until you have a number to beat.
>
> New words: OPF, AC-OPF, unit commitment, PGLib. Plain definitions are in [GLOSSARY.md](../GLOSSARY.md).

This track is about AI and LLM agents that write or improve grid solvers: power flow, AC-OPF, unit commitment, state estimation, and hosting capacity. It also covers learned or accelerated solvers and the public benchmarks used to score them.

Credit: every tool, dataset, and paper below belongs to the named authors and organizations. This repo only catalogs them.

## Your first runnable baseline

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

You should see `power flow converged: True` and an AC-OPF cost near `8081.53` on pandapower 3.5. The built-in IEEE 14-bus case is lightly loaded, so max line loading can be only a few percent. Write those numbers down. That is your baseline.

A later step is to solve a public [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf) case and log cost and runtime.

## How to learn it

1. Read a short OPF primer, then run a tiny case in [pandapower](https://github.com/e2nIEE/pandapower) or [PowerModels.jl](https://github.com/lanl-ansi/PowerModels.jl).
2. Work the [Power Systems Optimization Course](https://github.com/Power-Systems-Optimization-Course/power-systems-optimization) notebooks on OPF and unit commitment.
3. Reproduce a PGLib case from [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf) with HiGHS or Ipopt and log objective and runtime.
4. Read [DC3](https://arxiv.org/abs/2104.12225) and [OPFData](https://arxiv.org/abs/2406.07234) to see learned solvers and public training sets.
5. Read [FunSearch for unit commitment](https://arxiv.org/abs/2506.12495) and try [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) on a scored heuristic.

## 24-hour build path

| Hours | Step |
|---|---|
| 0 to 2 | Pick PGLib-UC or PGLib-OPF. Solve 5 small cases. Lock a feasibility checker. |
| 2 to 6 | Wrap OpenEvolve or ShinkaEvolve around one mutable heuristic: variable fixing, warm start, or cut selection. |
| 6 to 14 | Run 50 to 150 evolution steps. Feed solver logs back into the mutation prompt. |
| 14 to 20 | Test the top heuristics on held-out PGLib or ARPA-E GO Challenge 3 cases. |
| 20 to 24 | Ship a script, a gap-versus-runtime chart, and the evolved code diff. |

## Cross-references

Grid simulators used as verifiers also appear in Track 3, including Grid2Op and LightSim2Grid. Open grid foundation models and OPF datasets are listed once under [open models](../open-models/README.md).

The tables below list every catalog row for this track. Some paper titles came from broad search and sit outside this question. Skip a row if the title does not match.
""",
    "track-2": """# Track 2: Intelligence per Joule

[Start here](../START-HERE.md) · [Hack 2 home](../README.md) · [FAQ](../FAQ.md) · [Glossary](../GLOSSARY.md) · [Catalog](../catalog.json) · [Credits](../CREDITS.md)

> **If you are new**
>
> This track asks how much useful AI work you get for each unit of energy. A laptop is enough for the first baseline.
>
> Start by measuring one small Python job. Then read IPJ and IPW in the [glossary](../GLOSSARY.md). Zeus and the Intelligence per Watt harness come after that first measurement.
>
> New words: joule, watt, inference, quantization, RAPL. Plain definitions are in [GLOSSARY.md](../GLOSSARY.md).

This track is about the energy efficiency of AI: measuring and minimizing energy per inference or training step, efficient open models, quantization, energy benchmarks, and data-center power and carbon tooling.

Credit: every tool, model, and paper below belongs to the named authors and organizations. This repo only catalogs them.

## Your first runnable baseline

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

## How to learn it

1. Read the [Intelligence per Watt](https://hazyresearch.stanford.edu/intelligence-per-watt/) definitions of IPJ and IPW.
2. Install [Zeus](https://ml.energy/zeus/getting_started/) or the IPW harness and measure one local model.
3. Take the quantization path in [MIT 6.5940](https://hanlab.mit.edu/courses/2026-fall-65940): AWQ, SmoothQuant, KV cache.
4. Compare joules per token on the [ML.ENERGY Leaderboard](https://ml.energy/leaderboard/).
5. Read [AI Energy Score v2](https://huggingface.co/blog/sasha/ai-energy-score-v2) for reasoning versus non-reasoning energy.

## 24-hour build path

| Hours | Step |
|---|---|
| 0 to 2 | Install the IPW or Zeus harness. Confirm power telemetry on the laptop or GPU. |
| 2 to 6 | Lock a 100 to 300 question eval slice. Record accuracy, J/query, watts, IPJ, and IPW for two stock models. |
| 6 to 14 | Stack quantization, a reasoning-budget cap, and a small-to-large router. |
| 14 to 20 | Add speculative decoding or a power cap sweep. Plot accuracy versus joules per query. |
| 20 to 24 | Demo live watts and cumulative joules against the locked baseline. |

## Cross-references

Open small LLMs are listed here as models. Time-series foundation models used for load forecasting are listed once under [open models](../open-models/README.md). Grid-side flexibility tools are in Track 3.

The tables below list every catalog row for this track. Some paper titles came from broad search and sit outside this question. Skip a row if the title does not match.
""",
    "track-3": """# Track 3: The Self-Driving Grid

[Start here](../START-HERE.md) · [Hack 2 home](../README.md) · [FAQ](../FAQ.md) · [Glossary](../GLOSSARY.md) · [Catalog](../catalog.json) · [Credits](../CREDITS.md)

> **If you are new**
>
> This track asks whether software can keep a simulated grid alive, step by step. You watch line loading. If a line stays overloaded, the episode ends.
>
> Start with the do-nothing baseline below. Then try one reconnect or topology rule. Reinforcement learning can wait until you have that survival number.
>
> New words: Grid2Op, L2RPN, topology, chronic, DER, VPP. Plain definitions are in [GLOSSARY.md](../GLOSSARY.md).

This track is about autonomous grid operations: RL and agents for dispatch, DER and VPP control, demand flexibility, grid simulators and gym environments, forecasting foundation models, digital twins, and protocols such as OpenADR, IEEE 2030.5, and OCPP.

Credit: every tool, dataset, and paper below belongs to the named authors and organizations. This repo only catalogs them.

## Your first runnable baseline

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

## How to learn it

1. Install Grid2Op and run the [quickstart](https://grid2op.readthedocs.io/en/latest/quickstart.html).
2. Walk the Grid2Op notebooks: introduction, framework, train an agent, multi-env, Gymnasium integration.
3. Clone a public baseline: [l2rpn-baselines](https://github.com/Grid2op/l2rpn-baselines), [RL2Grid](https://github.com/emarche/RL2Grid), or the [RAD agent](https://github.com/DavidKrame/RAD_agent__AI4RealNet_competition).
4. For flexibility, run [CityLearn](https://github.com/citylearn-project/CityLearn) or [EV2Gym](https://github.com/StavrosOrf/EV2Gym).
5. For forecasting, try [OpenSTEF](https://github.com/OpenSTEF/openstef) and one open time-series model from the open-models page.

## 24-hour build path

| Hours | Step |
|---|---|
| 0 to 2 | Install Grid2Op and LightSim2Grid. Score DoNothing and a reconnect baseline on sandbox chronics. |
| 2 to 6 | Clone a public agent. Act only when max line loading is high. |
| 6 to 14 | Prune topology actions, score candidates with `obs.simulate`, add redispatch fallback. |
| 14 to 20 | Stress-test unseen chronics, line attacks, and noisy forecasts. |
| 20 to 24 | Report survival, steps survived, and ms per decision. Replay one avoided blackout. |

## Cross-references

OPF and unit-commitment solvers used inside agents are listed in Track 1. Chronos, TimesFM, Moirai, and grid foundation models are listed once under [open models](../open-models/README.md).

The tables below list every catalog row for this track. Some paper titles came from broad search and sit outside this question. Skip a row if the title does not match.
""",
    "open-models": """# Open energy foundation models and open time-series models

[Start here](../START-HERE.md) · [Hack 2 home](../README.md) · [FAQ](../FAQ.md) · [Glossary](../GLOSSARY.md) · [Catalog](../catalog.json) · [Credits](../CREDITS.md)

> **If you are new**
>
> This section lists models you can download and run. A first useful task is a load forecast: given recent hourly demand, guess the next 24 hours.
>
> Start with Chronos-2 on CPU. Then compare that forecast with a simple "same hour yesterday" guess. Read the license on every model card before you reuse weights.
>
> New words: foundation model, zero-shot, Chronos, TimesFM, Moirai, OPFData. Plain definitions are in [GLOSSARY.md](../GLOSSARY.md).

This cross-cutting section collects open grid foundation models, open time-series models, the datasets used to train them, and the communities around them. Examples include OpenGridFM, DeepMind OPFData, Microsoft GridSFM, Chronos, TimesFM, and Moirai.

Credit: every model, dataset, and paper below belongs to the named authors and organizations. This repo only catalogs them.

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

## How to learn it

1. Read [Foundation Models for the Electric Power Grid](https://arxiv.org/abs/2407.09434).
2. Load one OPF dataset: [OPFData](https://huggingface.co/datasets/aigrids/OPFData) or [PGLearn](https://huggingface.co/PGLearn).
3. Run a zero-shot load forecast with [Chronos-2](https://huggingface.co/amazon/chronos-2) or [TimesFM](https://huggingface.co/google/timesfm-2.5-200m-pytorch).
4. Compare against a statistical baseline on EIA-930 or a single ISO series.
5. Read the 2026 power-system TSFM benchmarks in the papers table.

## 24-hour build path

| Hours | Step |
|---|---|
| 0 to 2 | Pick one public series: EIA-930 BA load, or one OPFData case. |
| 2 to 6 | Run Chronos-2, TimesFM, and a seasonal naive baseline. Log MAE and runtime. |
| 6 to 14 | Add weather or calendar covariates if the model supports them. Fine-tune or prompt as needed. |
| 14 to 20 | For OPF, train or evaluate a small surrogate on OPFData or PGLearn and check feasibility. |
| 20 to 24 | Ship a notebook, a score table, and a note on license limits (some Moirai weights are non-commercial). |

## Cross-references

Solver and RL tooling that consumes these models lives in Tracks 1 and 3. Efficient local LLM weights for Track 2 are listed on the Track 2 page.

The tables below list every catalog row for this section. Some paper titles came from broad search and sit outside this question. Skip a row if the title does not match.
""",
}


def render(track):
    mine = [e for e in CAT if e["track"] == track]
    counts = Counter(e["category"] for e in mine)
    parts = [INTROS[track], f"\n_{len(mine)} catalog entries in this section._\n"]
    for key, title in CATS:
        rows = [e for e in mine if e["category"] == key]
        parts.append(f"\n## {title} ({len(rows)})\n\n")
        parts.append(table(rows, key))
    return "".join(parts)


def main():
    for track, path in TRACKS.items():
        path.write_text(render(track))
        print("wrote", path, "entries", sum(1 for e in CAT if e["track"] == track))
    print("total", len(CAT), dict(Counter(e["track"] for e in CAT)), dict(Counter(e["category"] for e in CAT)))


if __name__ == "__main__":
    main()
