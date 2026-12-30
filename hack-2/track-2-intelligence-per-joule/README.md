# Track 2: Intelligence per joule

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

On Windows, activate with `.venv\Scripts\activate`.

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
