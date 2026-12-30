# Track 1: Grid algorithms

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

On Windows, activate with `.venv\Scripts\activate`.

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
