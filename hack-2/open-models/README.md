# Open energy foundation models and open time-series models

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

On Windows, activate with `.venv\Scripts\activate`.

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

_119 catalog entries in this section._

## Repos and tools (35)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [Aurora](https://github.com/microsoft/aurora) | Microsoft Research | NOASSERTION | 1060 | Foundation model of the Earth system for weather and air quality. |
| [Autoformer](https://github.com/thuml/Autoformer) | THUML | MIT | 2497 | Decomposition transformer for long-term series forecasting. |
| [BuildingsBench](https://github.com/NatLabRockies/BuildingsBench) | NREL / National Laboratory of the Rockies | BSD-3-Clause | 123 | Benchmark and pretraining corpus for building load forecasting. |
| [Chronos](https://github.com/amazon-science/chronos-forecasting) | Amazon Science | Apache-2.0 | 6649 | Pretrained probabilistic time-series foundation models. |
| [Chronos-3](https://www.marktechpost.com/2026/12/05/amazon-chronos-3-time-series-foundation-model) | Amazon |  |  | Report describing an Amazon time-series model that accepts natural-language descriptions to steer forecasts. |
| [Context is Key](https://github.com/ServiceNow/context-is-key-forecasting) | ServiceNow Research | Apache-2.0 | 104 | Benchmark for context-aware time-series forecasting with textual side information. |
| [Earth2Studio](https://github.com/NVIDIA/earth2studio) | NVIDIA | Apache-2.0 | 1302 | Inference toolkit for open weather AI models. |
| [fev](https://github.com/autogluon/fev) | AutoGluon | Apache-2.0 | 203 | Forecasting evaluation library used with Chronos. |
| [GENCO meets the neutral wire](https://github.com/ujohn33/genco-dynamic-envelopes) | Ander Martinez Alonso and team | Apache-2.0 | 3 | Winning GridFM Challenge entry extending GENCO to three-phase low-voltage distribution grids with a neutral wire. |
| [GIFT-Eval](https://github.com/SalesforceAIResearch/gift-eval) | Salesforce AI Research | Apache-2.0 | 296 | General time-series forecasting model evaluation benchmark. |
| [Granite TSFM](https://github.com/ibm-granite/granite-tsfm) | IBM Research | Apache-2.0 | 929 | TinyTimeMixer and related IBM time-series foundation models. |
| [GraphCast](https://github.com/google-deepmind/weathernext) | Google DeepMind | Apache-2.0 | 7796 | Open weather foundation model useful as a covariate source for renewable forecasts. |
| [GridFM (physics-informed forecasting model)](https://github.com/asayghe1/GridFM) | Ali Sayghe et al. | MIT | 2 | Separate GridFM model for forecasting load, prices, emissions, and renewable generation using NYISO data. |
| [GridFM DOE project](https://bit.ly/4r0HloT) | U.S. Department of Energy; University of Illinois and partners |  |  | Reports University of Illinois participation in a $14.2M DOE project developing a grid foundation model for expansion planning. |
| [gridfm-datakit](https://github.com/gridfm/gridfm-datakit) | LF Energy OpenGridFM | Apache-2.0 | 176 | Multi-grid AC-OPF dataset generator for GridFM training. |
| [gridfm-graphkit](https://github.com/gridfm/gridfm-graphkit) | LF Energy OpenGridFM (IBM, Hydro-Quebec and collaborators) | Apache-2.0 | 115 | Graph neural foundation-model training kit for power grids. |
| [GridMind (weather-driven risk assessment)](https://argonne-gridfm.github.io) | Argonne National Laboratory; Adrian Maldonado et al. |  |  | Agentic workflow for weather-driven power grid risk assessment. |
| [GridSFM (Microsoft Research blog)](https://www.microsoft.com/en-us/research/blog/gridsfm-a-new-small-foundation-model-for-the-electric-grid) | Microsoft Research |  |  | Introduces GridSFM, a small foundation model predicting AC optimal power flow in milliseconds. |
| [iTransformer](https://github.com/thuml/iTransformer) | THUML | MIT | 2263 | Inverted transformer for multivariate time series. |
| [Lag-Llama](https://github.com/time-series-foundation-models/lag-llama) | Arjun Ashok, Andrew Robert Williams et al. | Apache-2.0 | 1611 | Open probabilistic foundation model for univariate time series. |
| [LTSF-Linear](https://github.com/cure-lab/LTSF-Linear) | Ailing Zeng et al. | Apache-2.0 | 2545 | Simple linear baselines that remain strong on long-term forecasting. |
| [Microsoft open U.S. transmission grid dataset](https://www.microsoft.com/en-us/research/blog/building-realistic-electric-transmission-grid-dataset-at-scale-a-pipeline-from-open-dataset) | Microsoft Research |  |  | Open dataset of geographically grounded U.S. transmission grid models built from public data. |
| [Moirai / Uni2TS](https://github.com/SalesforceAIResearch/uni2ts) | Salesforce AI Research | Apache-2.0 | 1646 | Any-variate universal time-series transformer. |
| [Open Power AI Consortium](https://msites.epri.com/opai) | EPRI and partners |  |  | Consortium developing an open AI model tailored to the power sector. |
| [PatchTST](https://github.com/yuqinie98/PatchTST) | Yuqi Nie et al. | Apache-2.0 | 2767 | Patch time-series transformer baseline. |
| [PowerToys](https://github.com/microsoft/PowerToys) | microsoft | MIT | 143223 | Microsoft PowerToys is a collection of utilities that supercharge productivity and customization on Windows. From microsoft. Useful for open-models. |
| [qlib](https://github.com/microsoft/qlib) | microsoft | MIT | 51695 | Qlib is an AI-oriented Quant investment platform that aims to use AI tech to empower Quant Research, from exploring ideas to implementing productions. Qlib supports diverse ML modeling paradigms, including supervised learning, market dynamics modeling, and RL, and is now equipped with https://github.com/microsoft/RD-Agent to automate R&D process. From microsoft. Useful for open-models. |
| [Sundial](https://github.com/thuml/Sundial) | THUML | Apache-2.0 | 238 | Generative time-series foundation model. |
| [Time-LLM](https://github.com/KimMeen/Time-LLM) | Ming Jin et al. | Apache-2.0 | 2726 | Reprograms an LLM for time-series forecasting. |
| [Time-MoE](https://github.com/Time-MoE/Time-MoE) | Time-MoE authors | Apache-2.0 | 1017 | Billion-scale sparse mixture-of-experts time-series foundation model. |
| [Time-Series-Library](https://github.com/thuml/Time-Series-Library) | THUML (Tsinghua) | MIT | 13196 | Unified deep time-series model library used as forecasting baselines. |
| [TimesFM](https://github.com/google-research/timesfm) | Google Research | Apache-2.0 | 36752 | Decoder-only foundation model for zero-shot time-series forecasting. |
| [TiRex](https://github.com/NX-AI/tirex) | NXAI | NOASSERTION | 318 | xLSTM-based time-series foundation model. |
| [Toto](https://github.com/DataDog/toto) | Datadog | Apache-2.0 | 584 | Open time-series foundation model for observability and energy-like series. |
| [winget-cli](https://github.com/microsoft/winget-cli) | microsoft | MIT | 26783 | WinGet is the Windows Package Manager. This project includes a CLI (Command Line Interface), PowerShell modules, and a COM (Component Object Model) API (Application Programming Interface). From microsoft. Useful for open-models. |

## Models (Hugging Face and open weights) (19)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [Chronos-2](https://huggingface.co/amazon/chronos-2) | Amazon | Apache-2.0 | 542 | Current Chronos time-series foundation model, strong zero-shot load forecasts. |
| [Chronos-Bolt Base](https://huggingface.co/amazon/chronos-bolt-base) | Amazon | Apache-2.0 | 87 | Faster Chronos variant for operational forecasting. |
| [Chronos-Bolt Tiny](https://huggingface.co/amazon/chronos-bolt-tiny) | Amazon |  |  | Tiny Chronos-Bolt checkpoint for cheap load-forecast baselines. |
| [ci-proto](https://huggingface.co/ContinuousIntelligence/ci-proto) | Continuous Intelligence |  |  | 167M-parameter zero-shot time-series forecasting model with public weights. |
| [GENCO Challenge](https://huggingface.co/spaces/gridfm/genco-challenge/discussions/9) | GridFM.org |  |  | Open challenge using the GENCO grid foundation model ahead of the 2026 Porto conference. |
| [GENCO siting explorer](https://huggingface.co/spaces/Bassant-Elsisi/genco-siting-explorer) | Bassant Elsisi |  |  | Interactive space associated with a contribution to the GENCO Challenge. |
| [Granite FlowState r1](https://huggingface.co/ibm-granite/granite-timeseries-flowstate-r1) | IBM Research | Apache-2.0 | 30 | IBM time-series foundation model with state-space structure. |
| [Granite TinyTimeMixer r2](https://huggingface.co/ibm-granite/granite-timeseries-ttm-r2) | IBM Research | Apache-2.0 | 172 | Tiny time-series mixer, cheap enough for laptop load forecasting. |
| [GridFM Hugging Face org](https://huggingface.co/gridfm) | LF Energy OpenGridFM |  |  | Downloadable GridFM checkpoints and datasets. |
| [GridSFM_Open](https://huggingface.co/microsoft/GridSFM_Open) | Microsoft Research | MIT | 32 | Open graph foundation model for AC-OPF operating-point prediction. |
| [Lag-Llama weights](https://huggingface.co/time-series-foundation-models/Lag-Llama) | Lag-Llama authors | Apache-2.0 | 259 | Probabilistic univariate time-series foundation model. |
| [Moirai 1.1 R large](https://huggingface.co/Salesforce/moirai-1.1-R-large) | Salesforce AI Research |  |  | Any-variate time-series model. Check the non-commercial license. |
| [Moirai 2.0 R small](https://huggingface.co/Salesforce/moirai-2.0-R-small) | Salesforce AI Research | CC-BY-NC-4.0 | 53 | Any-variate time-series foundation model. Non-commercial license. |
| [RacineCast-1](https://huggingface.co/racineai/RacineCast-1) | RACINE.AI |  |  | Zero-shot time-series forecasting architecture initially designed for energy; one variant is Apache 2.0. |
| [TimesFM 2.0 500M](https://huggingface.co/google/timesfm-2.0-500m-pytorch) | Google Research |  |  | TimesFM 2.0 weights for zero-shot forecasting. |
| [TimesFM 2.5 200M](https://huggingface.co/google/timesfm-2.5-200m-pytorch) | Google Research | Apache-2.0 | 285 | Decoder-only time-series foundation model. |
| [TimesFM 3.0](https://huggingface.co/google/timesfm-3.0-pytorch) | Google Research | other | 1037 | Latest TimesFM checkpoint on Hugging Face. |
| [TiRex weights](https://huggingface.co/NX-AI/TiRex) | NXAI | other | 102 | xLSTM time-series foundation model. |
| [Toto Open Base 1.0](https://huggingface.co/Datadog/Toto-Open-Base-1.0) | Datadog | Apache-2.0 | 142 | Open Toto time-series foundation model. |

## Datasets (6)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [BuildingsBench corpus pointer](https://github.com/NatLabRockies/BuildingsBench) | NREL | BSD-3-Clause | 123 | Building load forecasting benchmark and pretraining corpus. |
| [DE-LU Electricity Forecasting Benchmark](https://huggingface.co/datasets/AryanSudhirDev/de-lu-electricity-forecasting-benchmark) | Aryan Sudhir |  |  | Dataset of observations, weather covariates, and forecasts from a Chronos-2 electricity forecasting study. |
| [GENCO large-load headroom dataset](https://huggingface.co/datasets/Bassant-Elsisi/genco-large-load-headroom) | Bassant Elsisi |  |  | Dataset associated with a contribution to the GENCO Challenge. |
| [GridSFM US power grid dataset](https://huggingface.co/datasets/microsoft/GridSFM_US_power_grid) | Microsoft Research | MIT |  | Training scenarios released with GridSFM. |
| [OPFData on Hugging Face](https://huggingface.co/datasets/aigrids/OPFData) | Google DeepMind / AI.grids |  |  | Ready-to-load AC-OPF dataset with topological perturbations. |
| [PGLearn datasets](https://huggingface.co/PGLearn) | PGLearn authors |  |  | Standardized OPF datasets for ML surrogates. |

## Papers (48)

| Name | Authors | Year | Link | Why it is useful |
|---|---|---|---|---|
| A decoder-only foundation model for time-series forecasting | Abhimanyu Das, Weihao Kong, Rajat Sen, Yichen Zhou | 2023 | [link](https://arxiv.org/abs/2310.10688) | 2023. TimesFM decoder-only time-series foundation model. |
| A Mathematical Model of Cell Navigation Through Confining Matrix via Protrusion-Based Mechanosensing | Andreas Buttenschön, Paul van Liedekerke, Dirk Drasdo | 2026 | [link](https://arxiv.org/abs/2612.45331) | 2026. Matrix walls confine the body of a migrating cell but not its protrusions, which generate traction and sense the matrix. We model each protrusion as a motor contracting against an adhesion that releases under load. The c |
| A Time Series is Worth 64 Words: Long-term Forecasting with Transformers | Yuqi Nie, Nam H. Nguyen, Phanwadee Sinthong, Jayant Kalagnanam | 2022 | [link](https://arxiv.org/abs/2211.14730) | 2022. PatchTST forecasting baseline. |
| Adapting Molecular Foundation Models for Macrocyclic Peptide Affinity Prediction via Robust Proxy Rehearsal | Loka Li, Kun Zhang | 2026 | [link](https://arxiv.org/abs/2612.44769) | 2026. Adapting a molecular foundation model to macrocyclic peptides should improve peptide affinity prediction without losing the small-molecule accuracy the model already has. We call keeping that accuracy retention. Retentio |
| AlphaBrain 2.0: A Brain-Inspired Embodied Foundation Model with Ultra-Long Memory and Safe Control | AI2 Robotics XLab Team | 2026 | [link](https://arxiv.org/abs/2612.45040) | 2026. Scaling generalist vision-language-action (VLA) foundation models to diverse robots and long-horizon real-world tasks requires more than raw data volume. Existing policies remain constrained by noisy, unaligned multi-sou |
| Are Transformers Effective for Time Series Forecasting? | Ailing Zeng, Muxi Chen, Lei Zhang, Qiang Xu | 2022 | [link](https://arxiv.org/abs/2205.13504) | 2022. Linear LTSF baselines that remain competitive. |
| Asteroseismic Characterization of the Helium Ionization Region: Theoretical Consistency, and Expected Signature Detectability and Precision with PLATO | Avdhesh Mishra, Advik Gupta, Kuldeep Verma, Mark Lykke Winther, Margarida S. Cunha, Sébastien Deheuvels, Martin Bo Nielsen, Reza Samadi et al. | 2026 | [link](https://arxiv.org/abs/2612.44686) | 2026. Asteroseismology provides a powerful tool to probe the internal structure of solar-like stars. A key seismic diagnostic is the oscillatory signature in the mode frequencies produced by the helium ionization zone. However |
| Benchmarking Time Series Foundation Models for Load Forecasting Under Covariate Uncertainty | Tomas Kaljevic, Ivan Arzola, Yu Zhang et al. | 2026 | [link](https://arxiv.org/abs/2610.07232) | 2026. Covariate-informed TSFMs for short-term load forecasting. |
| Benchmarking Time Series Foundation Models for Short-Term Household Electricity Load Forecasting | Marcel Meyer, David Zapata, Sascha Kaltenpoth et al. | 2024 | [link](https://arxiv.org/abs/2410.09487) | 2024. Zero-shot versus fine-tuned TSFMs on smart-meter load. |
| Beyond Invariance: Learning Typed Multiview Representations | Ashley Leung, Jerred Chen, Jacob Lin, Simon Weber, Ronald Clark | 2026 | [link](https://arxiv.org/abs/2612.45388) | 2026. Vision foundation models provide powerful representations for a wide range of visual tasks. Recent multiview approaches improve their cross-view consistency by enforcing feature invariance across viewpoints. However, thi |
| BuildingsBench: A Large-Scale Dataset of 900K Buildings and Benchmark for Short-Term Load Forecasting | Patrick Emami, Abhijeet Sahu, Peter Graf | 2023 | [link](https://arxiv.org/abs/2307.00142) | 2023. NREL building load forecasting benchmark and corpus. |
| Can the late time cosmic acceleration be interpreted as a Steady State attractor? | Jean-Philippe Uzan | 2026 | [link](https://arxiv.org/abs/2612.44712) | 2026. It is a striking fact that the late time cosmic acceleration has a dynamics similar to the Steady state model once the cosmological constant is interpreted as a constant energy density. Indeed, one would require matter c |
| Chronos: Learning the Language of Time Series | Abdul Fatir Ansari, Lorenzo Stella, Caner Turkmen et al. | 2024 | [link](https://arxiv.org/abs/2403.07815) | 2024. Tokenized probabilistic time-series foundation model. |
| Co-Optimizing Storage, Electrolyzer, and Grid Expansion at Nodal Resolution: Implications for German Transmission Planning | Lene Marie Grübler, Martin Klein, Felix Müsgens | 2026 | [link](https://arxiv.org/abs/2612.44725) | 2026. The transition to a renewable energy system requires technologies that provide flexibility across time and space. This study quantifies how battery storage systems and electrolyzers affect transmission expansion requirem |
| Correct, but All the Same: Reward-Tuned Image Models Lose Variety They Don't Have to Lose | Imad Eddine Marouf | 2026 | [link](https://arxiv.org/abs/2612.44956) | 2026. Text-to-image users ask for grids of options that are both correct and different. Reward tuning raises accuracy, yet correct images collapse: eight boats from a tuned model are all correct, only two distinct. Accuracy an |
| CropYield-Bench: A Benchmark for Multivariate Time Series-Based Crop Yield Forecasting | Roshan Kumar Gupta, Manisha Samal, Sreedeepthi Ramanath, Radu Timofte, Fayaz Ali Dharejo | 2026 | [link](https://arxiv.org/abs/2612.44768) | 2026. District yield models are often tested on one to three years and scored with pooled R-squared, which mostly measures how districts differ. We release a German district yield benchmark: a public daily panel for ten field |
| Domain Walls and Dynamical Chern-Simons Levels in Adjusted Higher Gauge Theory | Hyungrok Kim | 2026 | [link](https://arxiv.org/abs/2612.45367) | 2026. We study domain walls in three-dimensional adjusted higher gauge theories. In three dimensions, the electric flux of a two-form potential is a quantised constant, which labels superselection sectors. We show that the adj |
| DynGridFM | Boyang Zhao and Yifan Zhou; Stony Brook University |  | [link](https://arxiv.org/abs/2611.08867) | Extends grid foundation models to phasor-domain dynamic simulation; reports up to 1,232x faster simulations. |
| Empirical Assessment of Time-Series Foundation Models For Power System Forecasting Applications | Muhy Eddin Za'ter, Bri-Mathias Hodge et al. | 2026 | [link](https://arxiv.org/abs/2604.22077) | 2026. Benchmarks Chronos, TimesFM, and Moirai on power-system forecasts. |
| Every pair of non-classical systems is entangleable: Barker's conjecture in infinite dimensions | Shun Umekawa, Koki Ono, Junxuan Wen | 2026 | [link](https://arxiv.org/abs/2612.45218) | 2026. Understanding the physical and mathematical origins of entanglement is a fundamental problem in the foundations of quantum theory. We show that, within the framework of general probabilistic theories, any pair of non-cla |
| Foundation Models for the Electric Power Grid | Hendrik F. Hamann, Thomas Brunschwiler, Blazhe Gjorgiev et al. | 2024 | [link](https://arxiv.org/abs/2407.09434) | 2024. Roadmap for multi-modal grid foundation models. |
| Foundation Models Meet Power Grid Topology for Cascade Prediction | Soumav Biswas; Mia Naeini |  | [link](https://arxiv.org/abs/2610.32696) | Paper combining foundation models and power grid topology for cascade prediction. |
| Foundation-model knowledge distillation for high-throughput molecular dynamics across materials and interfaces | Feiyu Zhou, Wei Qiu, Zihan Yan, Zhiqiang Zhao, Wenwu Jiang, Denan Li, Yu Bao, Xinyu Zhang et al. | 2026 | [link](https://arxiv.org/abs/2612.44716) | 2026. High-throughput materials discovery has largely focused on static properties, as screening dynamical properties requires accurate interatomic potentials and extensive molecular dynamics simulations. Here we present found |
| From Predictive Information to Intervention Value in Time Series Foundation Models | Lilian Xu, Bertrand Hassani | 2026 | [link](https://arxiv.org/abs/2612.44650) | 2026. If observing another time series helps a forecaster, should the model give it more weight? Even a redundant view can change accuracy, and the same recent signal can elicit different responses. We isolate the value of amp |
| GENCO: A Unified Neural Solver Embedded in a Development Framework for Steady-State Grid Analysis | Alban Puech, Matteo Mazzonelli, Tamara R. Govindasamy et al. | 2026 | [link](https://arxiv.org/abs/2608.09921) | 2026. Neural solver and framework for steady-state grid analysis. |
| Geospatial Observability for GeoAIOps: Integrating Time-Series Monitoring Infrastructure into Spatial Informatics | Taiping Liu, Kangyu Liang, Yifei Wang, Guiping Hu, Ziheng Sun, Lizhi Wang | 2026 | [link](https://arxiv.org/abs/2612.44949) | 2026. Geospatial artificial intelligence for operations (GeoAIOps) aims to detect, investigate and respond to events whose meaning depends on where they happen, such as smoke reaching a city or a ship entering a closed zone. W |
| GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data | Ali Sayghe et al. |  | [link](https://www.mdpi.com/1996-1073/19/2/357) | Energies paper on multi-task energy forecasting with a physics-informed model. |
| GridSFM: A Foundation Model for Solving AC Optimal Power Flow | Luke Bhan; Weiwei Yang; Margaret Capetz; Baosen Zhang |  | [link](https://arxiv.org/abs/2609.30173) | Paper on GridSFM as a foundation model for AC optimal power flow. |
| Low-Data Visual Adaptation with Strong Full Fine-Tuning and Ensembling Baselines | Hadi Alsibassi, Nawaf Ahmed, Hassan Ismail | 2026 | [link](https://arxiv.org/abs/2612.45329) | 2026. Vision foundation models adapted using parameter-efficient fine-tuning (PEFT) have been reported to outperform conventional full fine-tuning (FFT) baselines on low-data benchmarks such as VTAB-1K. This has been attribute |
| LUMINA: A Grid Foundation Model for Benchmarking AC Optimal Power Flow Surrogate Learning | Hongwei Jin, Keunju Song, Zeeshan Memon et al. | 2026 | [link](https://arxiv.org/abs/2605.02133) | 2026. Grid foundation model benchmark for AC-OPF surrogate learning. |
| OmniRUA: A Unified Model for Real-Time and Full-Duplex Robot-Use Agents | Yixiang Zhu, Chenxi Xu, Jiangtao Xu, Yonghan Jiang, Ruilong Wu, Yusong Hu, Xinyu Chen | 2026 | [link](https://arxiv.org/abs/2612.45239) | 2026. Multimodal foundation models still operate in a stop-and-wait, half-duplex cycle, staying blind and deaf between requests. Chaining separate speech, vision, and planning models fragments shared context and compounds nois |
| OPFData: Large-scale datasets for AC optimal power flow with topological perturbations | Sean Lovett, Miha Zgubic, Sofia Liguori et al. | 2024 | [link](https://arxiv.org/abs/2406.07234) | 2024. DeepMind AC-OPF dataset with N-1 topology changes. |
| Optimal Power Grid Operations with Foundation Models | Unknown |  | [link](https://arxiv.org/abs/2409.02148) | Paper on optimal power grid operation using foundation models. |
| Physics-Guided Machine Learning for Grid-Scale Prediction of Indian Summer Monsoon Rainfall | Naimish Mani B, James A. Baskaradas, Akhilesh Raja | 2026 | [link](https://arxiv.org/abs/2612.44662) | 2026. Seasonal forecasts of Indian summer monsoon rainfall (ISMR) are usually issued for spatial averages, which can hide regional variability that matters for agriculture and water management. We test how well machine-learnin |
| PowerPM | Unknown |  | [link](https://arxiv.org/abs/2408.04057) | Foundation model for power systems based on electricity time-series data. |
| Reelvolve: Recursively Self-Evolving Code-Video Agents | Merrick Lei, Yujia Zhang, Longbin Ji, Kaifei Wang, Xiaodi Li, Le Wang, Quande Liu, Xi Chen | 2026 | [link](https://arxiv.org/abs/2612.45391) | 2026. Code-video agents use 3D programs to stage scenes and render proxy videos that guide video foundation models. However, collaboration between code and video models still faces the dual challenges of under-following and ov |
| Resummed Power Corrections in Deeply Virtual Compton Scattering with Nuclei | John Terry, Ivan Vitev, Weiyao Ke, Shohini Bhattacharya | 2026 | [link](https://arxiv.org/abs/2612.45394) | 2026. In this paper, we develop a theoretical framework for exploring the spatial partonic structure of nuclei in Deeply Virtual Compton Scattering (DVCS). We demonstrate that nuclear-enhanced power corrections enter through f |
| RoboFlywheel: Towards a Data-Centric Foundation for Embodied AI | Bo Zhao, Chaojian Li, Cong Yan, Ding Pan, Feiran Wu, Gen Li, Hao Zhao, Haoxiao Wang et al. | 2026 | [link](https://arxiv.org/abs/2612.44705) | 2026. As embodied intelligence cycles through new model architectures and training paradigms, one question remains fundamental: what makes embodied data effective? We present RoboFlywheel, an open, reproducible, and continuous |
| Robust Covert Communications in UAV Swarm-Assisted Heterogeneous IoT Networks | Xiaohao Xia, Haitham H. Esmat, Beatriz Lorenzo, Dennis Goeckel, Fikadu Dagefu | 2026 | [link](https://arxiv.org/abs/2612.45292) | 2026. Heterogeneous Internet of Things (IoT) networks assisted by unmanned aerial vehicles (UAVs) operate across diverse protocols (e.g., WiFi, LoRa, and Zigbee) to collect and offload data from distributed sensors. Ensuring t |
| Selective Wireless Energy Transfer With Nonlinear Rectifier Memory | Ahmed Elshafie | 2026 | [link](https://arxiv.org/abs/2612.44587) | 2026. With a common radio-frequency (RF) excitation, receivers with identical static responses but different response times can deliver different load powers when the order and duration of the transmitted power levels change, |
| Sequence-Native Foundation Models for Single-Domain Antibody Representation and Design | Xinwu Ye, Yijingxiu Lu, Benyu Zhou, Tongyu Wu, Yuanlong Feng, Yikai Wu, Yulin Zhang, Tengbo Zhang et al. | 2026 | [link](https://arxiv.org/abs/2612.44950) | 2026. Single-domain antibodies combine compact molecular architectures with remarkable functional diversity, yet the principles governing the development of foundation models for these molecules remain poorly understood. In pa |
| Testing inhomogeneous Einstein-de Sitter and dynamical dark energy cosmologies with cosmic chronometers | G. Dálya, A. Pataki, R. L. Böttger, D. E. R. Kis, D. A. Ködmön, B. Hegyi, P. Raffai | 2026 | [link](https://arxiv.org/abs/2612.44622) | 2026. Cosmic chronometers (CC) measure the late-time expansion rate without a distance ladder or a sound horizon. They offer an independent test of expansion histories proposed to account for cosmic acceleration. We ask whethe |
| Thrashing in the KV Cache: Load Control for Multi-Agent LLM Serving | Reza Sajjadinasab, Xiteng Yao, Martin Herbordt | 2026 | [link](https://arxiv.org/abs/2612.45137) | 2026. Within a year, agentic traffic has grown from a minority to most of the tokens served on large language model (LLM) platforms. A client handles each user request by sending several calls to an LLM. Together, these calls |
| Time Series Foundation Models for Energy Load Forecasting on Consumer Hardware | Luigi Simeone | 2026 | [link](https://arxiv.org/abs/2602.10848) | 2026. Zero-shot TSFM load forecasting on consumer hardware using ERCOT data. |
| Time-LLM: Time Series Forecasting by Reprogramming Large Language Models | Ming Jin, Shiyu Wang, Lintao Ma et al. | 2023 | [link](https://arxiv.org/abs/2310.01728) | 2023. Reprograms a frozen LLM for time-series forecasting. |
| Time-MoE: Billion-Scale Time Series Foundation Models with Mixture of Experts | Xiaoming Shi, Shiyu Wang, Yuqi Nie et al. | 2024 | [link](https://arxiv.org/abs/2409.16040) | 2024. Sparse MoE time-series foundation model. |
| Unified Training of Universal Time Series Forecasting Transformers | Gerald Woo, Chenghao Liu, Akshat Kumar et al. | 2024 | [link](https://arxiv.org/abs/2402.02592) | 2024. Moirai universal time-series transformer. |
| Will This Answer Survive More Search? Forecasting Evidence Fragility in Generative Search | Xingfu Zhou, Pengfei Wang | 2026 | [link](https://arxiv.org/abs/2612.44877) | 2026. Generative search answers questions from a handful of top-ranked pages, implicitly treating the retrieved context as sufficient evidence. Yet Web evidence is a selected view: query wording, ranking, duplication, and sour |

## People and labs (6)

| Name | Affiliation | Profile | Focus |
|---|---|---|---|
| Abdul Fatir Ansari et al. | Amazon Science | [profile](https://github.com/amazon-science/chronos-forecasting) | Amazon Science. Chronos time-series foundation models. |
| Abhimanyu Das et al. | Google Research | [profile](https://github.com/google-research/timesfm) | Google Research. TimesFM. |
| Gerald Woo et al. | Salesforce AI Research | [profile](https://github.com/SalesforceAIResearch/uni2ts) | Salesforce AI Research. Moirai / Uni2TS. |
| Hendrik Hamann et al. | IBM Research | [profile](https://arxiv.org/abs/2407.09434) | IBM Research. Foundation Models for the Electric Power Grid, GridFM. |
| Patrick Emami et al. | NREL | [profile](https://github.com/NREL/BuildingsBench) | NREL. BuildingsBench. |
| Sean Lovett et al. | Google DeepMind | [profile](https://arxiv.org/abs/2406.07234) | Google DeepMind. OPFData. |

## Communities (2)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [AI.grids](https://cresym.eu/ai-grids) | CRESYM / AI.grids |  |  | European initiative for open AI models for electricity grids. |
| [GridFM](https://gridfm.org) | LF Energy OpenGridFM |  |  | Open collaboration on foundation models for power grids. |

## Competitions (3)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [Climate Change AI workshop series](https://www.climatechange.ai/events) | Climate Change AI |  |  | 2019-2026. NeurIPS, ICML, and ICLR workshops on ML for climate and energy, including power systems. Data: Paper tracks. Metric: Peer review. Winners: Accepted papers. |
| [GridFM GENCO Challenge](https://gridfm.org/porto/challenge) | LF Energy GridFM |  |  | 2026. Apply the GENCO grid foundation model to a real power-system task and share reproducible work. Metric: Jury score on originality, quality, and openness. Winners: Announced at the 6th GridFM Conference in Porto. |
| [Open Scientific Intelligence Hackathon](https://llmhackathon.github.io) | OSI / LLM Hackathon community, MIT and UNSW hubs |  |  | 2023-2026. Open models, agents, and scientific software, including energy and physical-science tracks. Metric: Judged projects. Winners: Hub prizes. |
