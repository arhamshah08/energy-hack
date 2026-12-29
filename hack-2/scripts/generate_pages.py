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

[Hack 2 home](../README.md) · [Catalog](../catalog.json) · [Credits](../CREDITS.md)

This track is about AI and LLM agents that write or improve grid solvers: power flow, AC-OPF, unit commitment, state estimation, and hosting capacity. It also covers learned or accelerated solvers and the public benchmarks used to score them.

Credit: every tool, dataset, and paper below belongs to the named authors and organizations. This repo only catalogs them.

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
""",
    "track-2": """# Track 2: Intelligence per Joule

[Hack 2 home](../README.md) · [Catalog](../catalog.json) · [Credits](../CREDITS.md)

This track is about the energy efficiency of AI: measuring and minimizing energy per inference or training step, efficient open models, quantization, energy benchmarks, and data-center power and carbon tooling.

Credit: every tool, model, and paper below belongs to the named authors and organizations. This repo only catalogs them.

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
""",
    "track-3": """# Track 3: The Self-Driving Grid

[Hack 2 home](../README.md) · [Catalog](../catalog.json) · [Credits](../CREDITS.md)

This track is about autonomous grid operations: RL and agents for dispatch, DER and VPP control, demand flexibility, grid simulators and gym environments, forecasting foundation models, digital twins, and protocols such as OpenADR, IEEE 2030.5, and OCPP.

Credit: every tool, dataset, and paper below belongs to the named authors and organizations. This repo only catalogs them.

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
""",
    "open-models": """# Open energy foundation models and open time-series models

[Hack 2 home](../README.md) · [Catalog](../catalog.json) · [Credits](../CREDITS.md)

This cross-cutting section collects open grid foundation models, open time-series models, the datasets used to train them, and the communities around them. Examples include OpenGridFM, DeepMind OPFData, Microsoft GridSFM, Chronos, TimesFM, and Moirai.

Credit: every model, dataset, and paper below belongs to the named authors and organizations. This repo only catalogs them.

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
