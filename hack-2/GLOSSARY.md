# Glossary

[Start here](START-HERE.md) · [FAQ](FAQ.md) · [Hack 2 home](README.md)

Plain definitions for jargon used in Hack 2. Each term has one beginner link. Credit for tools and papers stays with the named authors. Links go to public docs, papers, or project pages already used in this catalog.

## Grid basics

| Term | Plain meaning | Beginner link |
|---|---|---|
| Grid | The network that moves electricity from generators to users. | [EIA electricity explained](https://www.eia.gov/energyexplained/electricity/delivery-to-consumers.php) |
| AC | Alternating current. The usual form of power on the public grid. Voltage and current reverse direction many times a second. | [EIA science of electricity](https://www.eia.gov/energyexplained/electricity/the-science-of-electricity.php) |
| DC | Direct current. Current flows one way. Some models use a DC shortcut that ignores voltage size. | [EIA electricity explained](https://www.eia.gov/energyexplained/electricity/) |
| Bus | A node in a grid model, such as a substation busbar. | [pandapower getting started](https://www.pandapower.org/start/) |
| Line | A cable or overhead wire that connects two buses. | [pandapower getting started](https://www.pandapower.org/start/) |
| Substation | A site that switches and transforms power. Grid2Op counts grid size in substations. | [Grid2Op environments](https://grid2op.readthedocs.io/en/latest/available_envs.html) |
| Topology | Which lines and busbars are connected. Changing topology can unload a stressed line. | [Grid2Op README](https://github.com/Grid2Op/grid2op) |
| Load | Power used by customers or devices. | [EIA electricity explained](https://www.eia.gov/energyexplained/electricity/use-of-electricity.php) |
| Generator / dispatch | A power plant, and the decision of how much power it should produce. | [Power Systems Optimization Course](https://github.com/Power-Systems-Optimization-Course/power-systems-optimization) |
| Voltage | Electric pressure. Operators keep it inside a band so equipment stays safe. | [pandapower power flow](https://www.pandapower.org/start/) |
| Line loading | How hard a line is working versus its thermal limit. Above 100 percent is overload. | [Grid2Op quickstart](https://grid2op.readthedocs.io/en/latest/quickstart.html) |
| Power flow / load flow | A calculation of voltages and line flows for a given grid state. | [Hack 1 load flow guide](../hack-1/guides/concepts/load-flow.md) |
| N-1 | A security rule: the grid should survive the loss of any one major part, such as one line. | [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf) |
| ISO / RTO | Independent System Operator or Regional Transmission Organization. A group that runs a regional wholesale grid. | [FERC electric power markets](https://www.ferc.gov/electric-power-markets) |
| Balancing authority | An operator that keeps supply and demand matched in its area. EIA-930 reports these areas. | [EIA-930 Grid Monitor](https://www.eia.gov/electricity/gridmonitor) |
| LMP | Locational marginal price. The cost of serving the next megawatt at a given grid location. | [PJM LMP explained](https://learn.pjm.com/three-priorities/buying-and-selling-energy/lmp.aspx) |

## Track 1: solvers and benchmarks

| Term | Plain meaning | Beginner link |
|---|---|---|
| OPF | Optimal power flow. Choose generator setpoints that serve load at low cost without breaking limits. | [pandapower OPF formulation](https://pandapower.readthedocs.io/en/latest/opf/formulation.html) |
| AC-OPF | OPF that uses the full AC power-flow equations. Accurate and harder to solve. | [pandapower OPF docs](https://pandapower.readthedocs.io/en/stable/opf/pypower_run.html) |
| DC-OPF | A linear OPF shortcut. Faster, less faithful to voltage physics. | [pandapower OPF docs](https://pandapower.readthedocs.io/en/stable/opf/pypower_run.html) |
| SCOPF | Security-constrained OPF. The plan must still work after credible outages. | [ARPA-E GO Competition data](https://data.openei.org/submissions/6153) |
| UC / unit commitment | Decide which generators are on or off over coming hours, then how much each one produces. | [PGLib-UC](https://github.com/power-grid-lib/pglib-uc) |
| SCUC | Security-constrained unit commitment. Unit commitment plus outage security. | [ARPA-E GO Challenge 3](https://data.openei.org/submissions/5997) |
| State estimation | Infer the current grid state from incomplete or noisy measurements. | [pandapower tutorials](https://www.pandapower.org/start/) |
| Hosting capacity | How much new load or generation a location can take before limits break. | [pandapower hosting capacity tutorial](https://www.pandapower.org/start/) |
| Feasibility | A plan is feasible if it obeys the stated limits. A cheap plan that overloads a line is not feasible. | [DC3 paper](https://arxiv.org/abs/2104.12225) |
| Optimality gap | How far a solution is from the best known cost, often as a percent. | [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf) |
| Warm start | Give a solver a good first guess so it finishes faster. | [OPFData paper](https://arxiv.org/abs/2406.07234) |
| Variable fixing | Lock some yes/no decisions, then solve the smaller remaining problem. | [EPRI unit commitment challenge paper](https://arxiv.org/abs/2609.39396) |
| Heuristic | A practical rule of thumb. It may not be optimal, but it can be fast. | [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) |
| Surrogate | A fast learned stand-in for a slow solver. You still have to check feasibility. | [DC3](https://github.com/locuslab/DC3) |
| MILP | Mixed-integer linear program. An optimization with both continuous and yes/no variables. Unit commitment is often a MILP. | [HiGHS](https://github.com/ERGO-Code/HiGHS) |
| HiGHS | An open solver for linear and mixed-integer problems. | [HiGHS GitHub](https://github.com/ERGO-Code/HiGHS) |
| Ipopt | An open solver for nonlinear problems, used for many AC-OPF models. | [Ipopt](https://github.com/coin-or/Ipopt) |
| PGLib | Power Grid Library. Public OPF and unit-commitment benchmark cases. | [PGLib home](https://power-grid-lib.github.io) |
| PGLib-OPF | The OPF benchmark set inside PGLib. | [pglib-opf](https://github.com/power-grid-lib/pglib-opf) |
| PGLib-UC | The unit-commitment benchmark set inside PGLib. | [pglib-uc](https://github.com/power-grid-lib/pglib-uc) |
| pandapower | An open Python library for power flow, OPF, and related grid studies. | [pandapower start](https://www.pandapower.org/start/) |
| PowerModels.jl | An open Julia library for power-system optimization, including OPF. | [PowerModels.jl](https://github.com/lanl-ansi/PowerModels.jl) |
| FunSearch | A DeepMind method that uses a language model to search for better program pieces. | [FunSearch](https://github.com/google-deepmind/funsearch) |
| OpenEvolve | An open evolutionary coding agent. An LLM edits code and a checker scores it. | [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) |
| ShinkaEvolve | Another open evolutionary coding system listed in this catalog. | [ShinkaEvolve](https://github.com/SakanaAI/ShinkaEvolve) |
| DC3 | Deep Constraint Completion and Correction. A learned OPF method that repairs constraint violations. | [DC3 paper](https://arxiv.org/abs/2104.12225) |
| GNN | Graph neural network. A model that reads a grid as nodes and edges. | [OPFData paper](https://arxiv.org/abs/2406.07234) |
| ARPA-E GO | A public grid-optimization contest series with SCOPF and market problems. | [GO Challenge 1 data](https://data.openei.org/submissions/6153) |

## Track 2: intelligence per joule

| Term | Plain meaning | Beginner link |
|---|---|---|
| Joule | A unit of energy. One joule is one watt used for one second. | [NIST SI units](https://www.nist.gov/pml/owm/metric-si/si-units) |
| Watt | A unit of power. Power is how fast energy is used. | [NIST SI units](https://www.nist.gov/pml/owm/metric-si/si-units) |
| Watt-hour | Energy equal to one watt for one hour. 1 Wh = 3600 J. | [EIA energy units](https://www.eia.gov/energyexplained/units-and-calculators/) |
| Intelligence per joule (IPJ) | Useful model quality divided by energy per query. Higher means more useful work per joule. | [Intelligence per Watt site](https://hazyresearch.stanford.edu/intelligence-per-watt/) |
| Intelligence per watt (IPW) | Useful model quality divided by average power per query. | [Intelligence per Watt site](https://hazyresearch.stanford.edu/intelligence-per-watt/) |
| Inference | Running a trained model to get an answer. | [ML.ENERGY](https://ml.energy) |
| Quantization | Store model numbers with fewer bits, such as 8-bit or 4-bit, to cut memory and often energy. | [MIT 6.5940](https://hanlab.mit.edu/courses/2026-fall-65940) |
| AWQ | Activation-aware Weight Quantization. A 4-bit method that protects important weight channels. | [AWQ paper](https://arxiv.org/abs/2306.00978) |
| GPTQ | A one-shot weight quantization method for large language models. | [GPTQ paper](https://arxiv.org/abs/2210.17323) |
| SmoothQuant | An 8-bit method that moves quantization difficulty from activations onto weights. | [SmoothQuant paper](https://arxiv.org/abs/2211.10438) |
| KV cache | Stored attention keys and values so a model does not recompute the whole prompt at every new token. | [vLLM PagedAttention paper](https://arxiv.org/abs/2309.06180) |
| Speculative decoding | A small draft model proposes tokens and a larger model checks them, which can cut latency. | [ML.ENERGY leaderboard](https://ml.energy/leaderboard/) |
| RAPL | Intel Running Average Power Limit. Hardware counters used to read CPU energy on many Linux machines. | [CodeCarbon RAPL notes](https://docs.codecarbon.io/latest/how-to/enable-rapl/) |
| CodeCarbon | A Python library that tracks energy and estimated CO2 of local code. | [CodeCarbon quickstart](https://docs.codecarbon.io/latest/tutorials/first-tracking/) |
| Zeus | An ML.ENERGY library for measuring and optimizing deep-learning energy. | [Zeus getting started](https://ml.energy/zeus/getting_started/) |
| Carbon intensity | How much CO2 is emitted per unit of electricity on the local grid. | [Electricity Maps](https://www.electricitymaps.com/) |
| llama.cpp | A local runtime for running quantized language models on CPU or GPU. | [llama.cpp](https://github.com/ggml-org/llama.cpp) |

## Track 3: live grid control

| Term | Plain meaning | Beginner link |
|---|---|---|
| Self-driving grid | Software that watches the grid and takes control actions with little or no human click-through. | [L2RPN](https://l2rpn.chalearn.org) |
| L2RPN | Learning to Run a Power Network. A contest series on operating a simulated grid. | [L2RPN](https://l2rpn.chalearn.org) |
| Grid2Op | An open simulator used by L2RPN. An agent sees the grid and sends actions. | [Grid2Op quickstart](https://grid2op.readthedocs.io/en/latest/quickstart.html) |
| LightSim2Grid | A fast power-flow backend that Grid2Op can use. | [LightSim2Grid](https://github.com/Grid2op/lightsim2grid) |
| Chronic | One time series of loads and generation that Grid2Op plays through, step by step. | [Grid2Op environments](https://grid2op.readthedocs.io/en/latest/available_envs.html) |
| DoNothing | A Grid2Op baseline agent that never changes the grid. Survival of this agent is the first score to beat. | [Grid2Op quickstart](https://grid2op.readthedocs.io/en/latest/quickstart.html) |
| Redispatch | Change generator output away from the original plan to unload a stressed line. | [Grid2Op README](https://github.com/Grid2Op/grid2op) |
| Curtailment | Intentionally reduce renewable output or load. | [Grid2Op README](https://github.com/Grid2Op/grid2op) |
| Agent | Software that reads an observation and returns an action. | [Grid2Op quickstart](https://grid2op.readthedocs.io/en/latest/quickstart.html) |
| RL | Reinforcement learning. Train an agent by trial and score. | [Gymnasium](https://github.com/Farama-Foundation/Gymnasium) |
| Gymnasium | A standard Python API for RL environments. Grid2Op follows a similar loop. | [Gymnasium](https://gymnasium.farama.org/) |
| DER | Distributed energy resource. Small local assets such as rooftop solar, batteries, or flexible loads. | [DOE DER overview](https://www.energy.gov/topics/distributed-energy-resources) |
| VPP | Virtual power plant. Many small assets coordinated so they act like one larger resource. | [CityLearn](https://www.citylearn.net) |
| Demand response / flexibility | Shift or reduce load when the grid is stressed or prices are high. | [CityLearn](https://github.com/citylearn-project/CityLearn) |
| V2G | Vehicle to grid. An EV battery can charge or send power back. | [EV2Gym](https://github.com/StavrosOrf/EV2Gym) |
| CityLearn | An open gym environment for building energy coordination. | [CityLearn](https://www.citylearn.net) |
| OpenADR | Open Automated Demand Response. A protocol for sending price or event signals to loads. | [OpenLEADR](https://github.com/OpenLEADR/openleadr-python) |
| IEEE 2030.5 | A smart-energy protocol used to talk to devices such as inverters and chargers. | [IEEE 2030.5-2018 page](https://standards.ieee.org/ieee/2030.5/5897/) |
| OCPP | Open Charge Point Protocol. How chargers talk to a charging network. | [OCPP Python](https://github.com/mobilityhouse/ocpp) |
| Digital twin | A software copy of a physical system, used to test actions before using them on the real asset. | [Grid2Op](https://github.com/Grid2Op/grid2op) |
| Sim2Real | Train or test in simulation, then check whether the method still works on a more realistic or hidden case. | [L2RPN AI4REALNET 2026](https://ai4realnet.eu/ai-competitions) |
| Forecast / MAE | A forecast guesses future values. MAE is mean absolute error, the average size of the miss. | [OpenSTEF](https://github.com/OpenSTEF/openstef) |

## Open models

| Term | Plain meaning | Beginner link |
|---|---|---|
| Foundation model | A model trained on broad data that can be reused on many tasks, often with little extra training. | [Foundation Models for the Electric Power Grid](https://arxiv.org/abs/2407.09434) |
| Time-series foundation model (TSFM) | A foundation model for sequences over time, such as hourly load. | [Chronos paper](https://arxiv.org/abs/2403.07815) |
| Open weights / open model | Model files you can download and run yourself. Check the license. | [Chronos-2 model card](https://huggingface.co/amazon/chronos-2) |
| Zero-shot | Run the model on a new series without training it on that series first. | [Chronos-2 quickstart](https://amazon-science.github.io/chronos-forecasting/latest/chronos-2/quickstart/) |
| Chronos | Amazon's open time-series forecasting models. Chronos-2 is the catalog default for a first forecast. | [Chronos GitHub](https://github.com/amazon-science/chronos-forecasting) |
| TimesFM | Google's open decoder-only time-series foundation model. | [TimesFM](https://github.com/google-research/timesfm) |
| Moirai | Salesforce's open any-variate time-series model. Some weights are non-commercial. | [Uni2TS / Moirai](https://github.com/SalesforceAIResearch/uni2ts) |
| GridFM / OpenGridFM | An LF Energy effort to build open foundation models for power grids. | [GridFM](https://gridfm.org) |
| GridSFM | Microsoft Research's small foundation model for AC-OPF operating points. | [GridSFM Open](https://huggingface.co/microsoft/GridSFM_Open) |
| OPFData | DeepMind's public AC-OPF dataset, including topology changes. | [OPFData](https://huggingface.co/datasets/aigrids/OPFData) |
| PGLearn | Standardized OPF datasets for training learned surrogates. | [PGLearn on Hugging Face](https://huggingface.co/PGLearn) |
| Hugging Face | A public hub for model and dataset cards. | [Hugging Face](https://huggingface.co) |
| License | The legal terms for reuse. Non-commercial means you may not use the weights in a commercial product. | [Moirai 2.0 small card](https://huggingface.co/Salesforce/moirai-2.0-R-small) |
| ACOPF | Another spelling of AC-OPF. | [pandapower OPF docs](https://pandapower.readthedocs.io/en/stable/opf/pypower_run.html) |
| BA | Balancing authority. See the grid basics table. | [EIA-930 Grid Monitor](https://www.eia.gov/electricity/gridmonitor) |
| BESS | Battery energy storage system. A battery used on the grid or at a site. | [DOE energy storage](https://www.energy.gov/oe/energy-storage) |
| EIA-930 | The US hourly grid operations dataset published by the Energy Information Administration. | [EIA-930 Grid Monitor](https://www.eia.gov/electricity/gridmonitor) |
| EV | Electric vehicle. | [Hack 1 EV and V2G guide](../hack-1/guides/concepts/ev-smart-charging-v2g.md) |
| GENCO | A GridFM challenge and model family for generator-side grid tasks. | [GridFM GENCO Challenge](https://gridfm.org/porto/challenge/) |
| GGUF | A file format used by llama.cpp for quantized local models. | [llama.cpp](https://github.com/ggml-org/llama.cpp) |
| HVDC | High-voltage direct current. A DC link used to move large amounts of power. | [PGLib-OPF HVDC](https://github.com/power-grid-lib/pglib-opf-hvdc) |
| MAPE | Mean absolute percentage error. Average forecast miss as a percent of the true value. | [OpenSTEF](https://github.com/OpenSTEF/openstef) |
| MATLAB | A commercial numerical language. Some catalog solvers need it. Skip those on day one unless you already have MATLAB. | [pandapower start](https://www.pandapower.org/start/) |
| MIP | Mixed-integer program. Same family as MILP: continuous variables plus yes/no variables. | [HiGHS](https://github.com/ERGO-Code/HiGHS) |
| MMLU | A public multiple-choice exam set often used to score language models. | [Intelligence per Watt site](https://hazyresearch.stanford.edu/intelligence-per-watt/) |
| MPC | Model predictive control. Re-solve a short look-ahead plan at every step. | [CityLearn](https://www.citylearn.net) |
| NILM | Non-intrusive load monitoring. Estimate appliance use from one whole-building meter. | [ADRENALIN challenge](https://codalab.lisn.upsaclay.fr/) |
| NRMSE | Normalized root mean square error. A forecast error scaled so cases are comparable. | [CityLearn Challenge](https://www.aicrowd.com/challenges/neurips-2023-citylearn-challenge) |
| OpenDSS | An open distribution-system simulator used for feeder studies. | [OpenDSS documentation](https://opendss.epri.com/) |
| PMU | Phasor measurement unit. A high-speed sensor of voltage and current phase. | [DOE synchrophasor analysis](https://www.energy.gov/oe/big-data-synchrophasor-analysis) |
| PV | Photovoltaic. Solar panels that make electricity from light. | [DOE PV basics](https://www.energy.gov/cmei/systems/solar-photovoltaic-technology-basics) |
| RMSE | Root mean square error. A forecast score that penalizes large misses more than small ones. | [OpenSTEF](https://github.com/OpenSTEF/openstef) |
| RMSLE | Root mean squared logarithmic error. Used by the ASHRAE energy contest. | [ASHRAE Great Energy Predictor III](https://www.kaggle.com/c/ashrae-energy-prediction) |
| RTE | Réseau de Transport d'Électricité, the French transmission operator that runs L2RPN with partners. | [L2RPN](https://l2rpn.chalearn.org) |
| SCADA | Supervisory control and data acquisition. The operator system that watches and commands the grid. | [Grid2Op](https://github.com/Grid2Op/grid2op) |
| SCED | Security-constrained economic dispatch. Choose generator output for the current interval while respecting security limits. | [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf) |
| SimBench | A public set of German distribution and sub-transmission grids with time series. | [SimBench](https://github.com/e2nIEE/simbench) |
| vLLM | An open serving engine for large language models, often used in energy-per-token tests. | [vLLM](https://github.com/vllm-project/vllm) |
| Ollama | A local runner for open language models. | [Ollama](https://github.com/ollama/ollama) |
| UnitCommitment.jl | An open Julia package for security-constrained unit commitment. | [UnitCommitment.jl](https://github.com/ANL-CEEESA/UnitCommitment.jl) |
| OpenSTEF | An open toolkit for short-term energy forecasting. | [OpenSTEF](https://github.com/OpenSTEF/openstef) |
| EV2Gym | An open gym environment for electric-vehicle charging control. | [EV2Gym](https://github.com/StavrosOrf/EV2Gym) |
| Seasonal naive | A simple forecast that copies the value from the same hour on the previous day or week. | [OpenSTEF](https://github.com/OpenSTEF/openstef) |
| Pareto front | The set of results where you cannot improve one score without worsening another, such as accuracy versus joules. | [ML.ENERGY leaderboard](https://ml.energy/leaderboard/) |
| CAISO | California Independent System Operator. Code CISO in the Hack 1 starter CSV. | [Hack 1 starter data](../hack-1/data/grid-hourly-2025/README.md) |
| ERCOT | Electric Reliability Council of Texas. Code ERCO in the Hack 1 starter CSV. | [Hack 1 starter data](../hack-1/data/grid-hourly-2025/README.md) |
| PJM | A large US regional transmission organization. | [PJM LMP explained](https://learn.pjm.com/three-priorities/buying-and-selling-energy/lmp.aspx) |
| TSO | Transmission system operator. The group that runs the high-voltage grid. | [L2RPN](https://l2rpn.chalearn.org) |
| Quantile | A forecast band. The 0.9 quantile is a high guess; the 0.1 quantile is a low guess. | [Chronos-2 quickstart](https://amazon-science.github.io/chronos-forecasting/latest/chronos-2/quickstart/) |
| Covariate | An extra input series, such as temperature, that a forecaster can use. | [Chronos-2 quickstart](https://amazon-science.github.io/chronos-forecasting/latest/chronos-2/quickstart/) |
| Token | One chunk of text a language model reads or writes. Track 2 often reports joules per token. | [ML.ENERGY leaderboard](https://ml.energy/leaderboard/) |
| Fine-tune | Continue training a downloaded model on your own data. | [Chronos-2 quickstart](https://amazon-science.github.io/chronos-forecasting/latest/chronos-2/quickstart/) |
| NOASSERTION | A GitHub license field that means the license was not detected. Read the project page. | [catalog.json](catalog.json) |

## Words used by this repo

| Term | Plain meaning | Beginner link |
|---|---|---|
| Hack 1 | The first pack in this repo: grid-friendly compute. | [Hack 1 README](../hack-1/README.md) |
| Hack 2 | This pack: Frontier AI x Energy. | [Hack 2 README](README.md) |
| Track | One problem family with its own page and catalog slice. | [Start here](START-HERE.md) |
| Catalog | The credited list of tools, data, papers, people, and contests. | [catalog.json](catalog.json) |
| Baseline | A simple first score that later work must beat. | [problem statements](problem-statements.md) |
| Frontier AI | Current high-capability AI systems, including large models and agents. | [Hack 2 README](README.md) |
| LLM | Large language model. A model that reads and writes text, and can edit code. | [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) |
| Open models | Downloadable models listed in [open-models](open-models/README.md). | [open-models README](open-models/README.md) |
