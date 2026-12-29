# Problem statements

[Start here](START-HERE.md) · [Hack 2 home](README.md) · [Competitions](competitions.md) · [FAQ](FAQ.md)

Concrete 24-hour problems drawn from public competitions, papers, and operator pain points. Each row names data, a baseline, a metric, and a scope that fits one day.

If you are new, run the first baseline on your track page before you pick a row. Then change one thing and measure again.

## Track 1: Grid algorithms

| Problem | Data or simulator | Baseline | Metric | 24-hour scope |
|---|---|---|---|---|
| Beat HiGHS on a PGLib-UC case without breaking feasibility | PGLib-UC via UnitCommitment.jl | UnitCommitment.jl | Optimality gap and solve time | Solve 5 cases, add one learned variable-fixing rule, report gap and violations. |
| Warm-start AC-OPF with a learned guess | PGLib-OPF or OPFData | PowerModels.jl or pandapower | Feasibility and iterations to converge | Load a cheap predictor, warm-start Ipopt, compare to cold start. |
| Evolve a unit-commitment heuristic with an LLM loop | A 10-unit UC instance plus PGLib-UC | OpenEvolve | Cost and feasibility | Wire an evaluator, run a short evolution, show the code diff. |
| Reproduce Learning to Fix on a public UC set | EPRI-style UC instances or PGLib-UC | UnitCommitment.jl | Gap and speedup versus full MILP | Predict binaries, fix a confident subset, solve the reduced MILP. |
| Score an ML OPF surrogate on topology changes | OPFData N-1 split | OPFData loaders | Cost MAPE and feasibility F1 | Train a small GNN, test on unseen outages, reject infeasible outputs. |
| Find a hosting-capacity limit on a public feeder | A SimBench or IEEE feeder | pandapower or OpenDSS | Voltage and thermal violations | Increase DER in steps and record the first violation. |

## Track 2: Intelligence per joule

| Problem | Data or simulator | Baseline | Metric | 24-hour scope |
|---|---|---|---|---|
| Raise intelligence per joule on a laptop | A 100-question MMLU or MATH slice | intelligence-per-watt or Zeus | IPJ and accuracy | Lock a baseline, apply 4-bit quantization, remeasure joules per query. |
| Cap reasoning tokens at the energy peak | A reasoning eval slice | llama.cpp or vLLM | Accuracy versus joules | Sweep max thinking tokens and plot the Pareto front. |
| Route easy queries to a 1B model | Mixed easy and hard questions | A 1B and a 7B open model | Accuracy and joules versus always-7B | Add a confidence router and measure the energy saved. |
| Measure GPU energy of two serving engines | A fixed prompt set | vLLM and llama.cpp plus Zeus | Joules per token | Serve the same model twice and compare energy and latency. |
| Estimate data-center cooling energy under a load trace | A public workload trace | SustainDC | Energy and SLA violations | Compare a default controller with a simple carbon-aware policy. |

## Track 3: Self-driving grid

| Problem | Data or simulator | Baseline | Metric | 24-hour scope |
|---|---|---|---|---|
| Keep a Grid2Op sandbox alive longer than DoNothing | l2rpn_case14_sandbox | Grid2Op and l2rpn-baselines | Survival steps | Add a reconnect heuristic and a loading threshold. |
| Reproduce a public L2RPN agent on bus118 | l2rpn_wcci_2022 | GridSentinel or RAD or La Javaness agent | Score and decision time | Run 10 chronics, log failures, add one fallback. |
| Cut CityLearn neighborhood peak and carbon | CityLearn challenge data | CityLearn | Comfort, emissions, peak | Beat a no-control baseline with a rule or RL agent. |
| Forecast day-ahead load with an open foundation model | EIA-930 or DE-LU benchmark | Chronos-2 or TimesFM | MAE versus seasonal naive | Zero-shot forecast one balancing authority for 14 days. |
| Schedule EV charging against a transformer limit | EV2Gym default scenario | EV2Gym | Unserved energy and peak | Compare uncontrolled charging with a simple valley-filling rule. |
| Dispatch a battery against public prices | A public price series | FlexMeasures or a CVXPY script | Cost and constraint violations | Optimize one week of charge and discharge. |

## Open models

| Problem | Data or simulator | Baseline | Metric | 24-hour scope |
|---|---|---|---|---|
| Compare three time-series foundation models on one ISO | EIA-930 hourly load | Chronos-2, TimesFM, Moirai | MAE and runtime | Zero-shot all three, plot errors, note licenses. |
| Evaluate a grid foundation model on one OPF case | OPFData or PGLearn | GridSFM or GENCO | Cost error and feasibility | Evaluate zero-shot, then a short fine-tune if the toolkit allows. |
| Use weather covariates with a multivariate forecaster | Load plus Open-Meteo temperatures | Moirai or OpenSTEF | MAE with and without weather | Add temperature, measure the lift, keep the simpler model if it wins. |
