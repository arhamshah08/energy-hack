# Track 3: Self-driving grid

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

On Windows, activate with `.venv\Scripts\activate`.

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
