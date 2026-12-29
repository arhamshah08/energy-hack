# Open energy foundation models and open time-series models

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

_63 catalog entries in this section._

## Repos and tools (24)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [Aurora](https://github.com/microsoft/aurora) | Microsoft Research | NOASSERTION | 1060 | Foundation model of the Earth system for weather and air quality. |
| [Autoformer](https://github.com/thuml/Autoformer) | THUML | MIT | 2497 | Decomposition transformer for long-term series forecasting. |
| [BuildingsBench](https://github.com/NatLabRockies/BuildingsBench) | NREL / National Laboratory of the Rockies | BSD-3-Clause | 123 | Benchmark and pretraining corpus for building load forecasting. |
| [Chronos](https://github.com/amazon-science/chronos-forecasting) | Amazon Science | Apache-2.0 | 6649 | Pretrained probabilistic time-series foundation models. |
| [Context is Key](https://github.com/ServiceNow/context-is-key-forecasting) | ServiceNow Research | Apache-2.0 | 104 | Benchmark for context-aware time-series forecasting with textual side information. |
| [Earth2Studio](https://github.com/NVIDIA/earth2studio) | NVIDIA | Apache-2.0 | 1302 | Inference toolkit for open weather AI models. |
| [fev](https://github.com/autogluon/fev) | AutoGluon | Apache-2.0 | 203 | Forecasting evaluation library used with Chronos. |
| [GIFT-Eval](https://github.com/SalesforceAIResearch/gift-eval) | Salesforce AI Research | Apache-2.0 | 296 | General time-series forecasting model evaluation benchmark. |
| [Granite TSFM](https://github.com/ibm-granite/granite-tsfm) | IBM Research | Apache-2.0 | 929 | TinyTimeMixer and related IBM time-series foundation models. |
| [GraphCast](https://github.com/google-deepmind/weathernext) | Google DeepMind | Apache-2.0 | 7796 | Open weather foundation model useful as a covariate source for renewable forecasts. |
| [gridfm-datakit](https://github.com/gridfm/gridfm-datakit) | LF Energy OpenGridFM | Apache-2.0 | 176 | Multi-grid AC-OPF dataset generator for GridFM training. |
| [gridfm-graphkit](https://github.com/gridfm/gridfm-graphkit) | LF Energy OpenGridFM (IBM, Hydro-Quebec and collaborators) | Apache-2.0 | 115 | Graph neural foundation-model training kit for power grids. |
| [iTransformer](https://github.com/thuml/iTransformer) | THUML | MIT | 2263 | Inverted transformer for multivariate time series. |
| [Lag-Llama](https://github.com/time-series-foundation-models/lag-llama) | Arjun Ashok, Andrew Robert Williams et al. | Apache-2.0 | 1611 | Open probabilistic foundation model for univariate time series. |
| [LTSF-Linear](https://github.com/cure-lab/LTSF-Linear) | Ailing Zeng et al. | Apache-2.0 | 2545 | Simple linear baselines that remain strong on long-term forecasting. |
| [Moirai / Uni2TS](https://github.com/SalesforceAIResearch/uni2ts) | Salesforce AI Research | Apache-2.0 | 1646 | Any-variate universal time-series transformer. |
| [PatchTST](https://github.com/yuqinie98/PatchTST) | Yuqi Nie et al. | Apache-2.0 | 2767 | Patch time-series transformer baseline. |
| [Sundial](https://github.com/thuml/Sundial) | THUML | Apache-2.0 | 238 | Generative time-series foundation model. |
| [Time-LLM](https://github.com/KimMeen/Time-LLM) | Ming Jin et al. | Apache-2.0 | 2726 | Reprograms an LLM for time-series forecasting. |
| [Time-MoE](https://github.com/Time-MoE/Time-MoE) | Time-MoE authors | Apache-2.0 | 1017 | Billion-scale sparse mixture-of-experts time-series foundation model. |
| [Time-Series-Library](https://github.com/thuml/Time-Series-Library) | THUML (Tsinghua) | MIT | 13196 | Unified deep time-series model library used as forecasting baselines. |
| [TimesFM](https://github.com/google-research/timesfm) | Google Research | Apache-2.0 | 36752 | Decoder-only foundation model for zero-shot time-series forecasting. |
| [TiRex](https://github.com/NX-AI/tirex) | NXAI | NOASSERTION | 318 | xLSTM-based time-series foundation model. |
| [Toto](https://github.com/DataDog/toto) | Datadog | Apache-2.0 | 584 | Open time-series foundation model for observability and energy-like series. |

## Models (Hugging Face and open weights) (12)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [Chronos-2](https://huggingface.co/amazon/chronos-2) | Amazon | Apache-2.0 | 542 | Current Chronos time-series foundation model, strong zero-shot load forecasts. |
| [Chronos-Bolt Base](https://huggingface.co/amazon/chronos-bolt-base) | Amazon | Apache-2.0 | 87 | Faster Chronos variant for operational forecasting. |
| [Granite FlowState r1](https://huggingface.co/ibm-granite/granite-timeseries-flowstate-r1) | IBM Research | Apache-2.0 | 30 | IBM time-series foundation model with state-space structure. |
| [Granite TinyTimeMixer r2](https://huggingface.co/ibm-granite/granite-timeseries-ttm-r2) | IBM Research | Apache-2.0 | 172 | Tiny time-series mixer, cheap enough for laptop load forecasting. |
| [GridFM Hugging Face org](https://huggingface.co/gridfm) | LF Energy OpenGridFM |  |  | Downloadable GridFM checkpoints and datasets. |
| [GridSFM_Open](https://huggingface.co/microsoft/GridSFM_Open) | Microsoft Research | MIT | 32 | Open graph foundation model for AC-OPF operating-point prediction. |
| [Lag-Llama weights](https://huggingface.co/time-series-foundation-models/Lag-Llama) | Lag-Llama authors | Apache-2.0 | 259 | Probabilistic univariate time-series foundation model. |
| [Moirai 2.0 R small](https://huggingface.co/Salesforce/moirai-2.0-R-small) | Salesforce AI Research | CC-BY-NC-4.0 | 53 | Any-variate time-series foundation model. Non-commercial license. |
| [TimesFM 2.5 200M](https://huggingface.co/google/timesfm-2.5-200m-pytorch) | Google Research | Apache-2.0 | 285 | Decoder-only time-series foundation model. |
| [TimesFM 3.0](https://huggingface.co/google/timesfm-3.0-pytorch) | Google Research | other | 1037 | Latest TimesFM checkpoint on Hugging Face. |
| [TiRex weights](https://huggingface.co/NX-AI/TiRex) | NXAI | other | 102 | xLSTM time-series foundation model. |
| [Toto Open Base 1.0](https://huggingface.co/Datadog/Toto-Open-Base-1.0) | Datadog | Apache-2.0 | 142 | Open Toto time-series foundation model. |

## Datasets (3)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [GridSFM US power grid dataset](https://huggingface.co/datasets/microsoft/GridSFM_US_power_grid) | Microsoft Research | MIT |  | Training scenarios released with GridSFM. |
| [OPFData on Hugging Face](https://huggingface.co/datasets/aigrids/OPFData) | Google DeepMind / AI.grids |  |  | Ready-to-load AC-OPF dataset with topological perturbations. |
| [PGLearn datasets](https://huggingface.co/PGLearn) | PGLearn authors |  |  | Standardized OPF datasets for ML surrogates. |

## Papers (16)

| Name | Authors | Year | Link | Why it is useful |
|---|---|---|---|---|
| A decoder-only foundation model for time-series forecasting | Abhimanyu Das, Weihao Kong, Rajat Sen, Yichen Zhou | 2023 | [link](https://arxiv.org/abs/2310.10688) | 2023. TimesFM decoder-only time-series foundation model. |
| A Time Series is Worth 64 Words: Long-term Forecasting with Transformers | Yuqi Nie, Nam H. Nguyen, Phanwadee Sinthong, Jayant Kalagnanam | 2022 | [link](https://arxiv.org/abs/2211.14730) | 2022. PatchTST forecasting baseline. |
| Are Transformers Effective for Time Series Forecasting? | Ailing Zeng, Muxi Chen, Lei Zhang, Qiang Xu | 2022 | [link](https://arxiv.org/abs/2205.13504) | 2022. Linear LTSF baselines that remain competitive. |
| Benchmarking Time Series Foundation Models for Load Forecasting Under Covariate Uncertainty | Tomas Kaljevic, Ivan Arzola, Yu Zhang et al. | 2026 | [link](https://arxiv.org/abs/2610.07232) | 2026. Covariate-informed TSFMs for short-term load forecasting. |
| Benchmarking Time Series Foundation Models for Short-Term Household Electricity Load Forecasting | Marcel Meyer, David Zapata, Sascha Kaltenpoth et al. | 2024 | [link](https://arxiv.org/abs/2410.09487) | 2024. Zero-shot versus fine-tuned TSFMs on smart-meter load. |
| BuildingsBench: A Large-Scale Dataset of 900K Buildings and Benchmark for Short-Term Load Forecasting | Patrick Emami, Abhijeet Sahu, Peter Graf | 2023 | [link](https://arxiv.org/abs/2307.00142) | 2023. NREL building load forecasting benchmark and corpus. |
| Chronos: Learning the Language of Time Series | Abdul Fatir Ansari, Lorenzo Stella, Caner Turkmen et al. | 2024 | [link](https://arxiv.org/abs/2403.07815) | 2024. Tokenized probabilistic time-series foundation model. |
| Empirical Assessment of Time-Series Foundation Models For Power System Forecasting Applications | Muhy Eddin Za'ter, Bri-Mathias Hodge et al. | 2026 | [link](https://arxiv.org/abs/2604.22077) | 2026. Benchmarks Chronos, TimesFM, and Moirai on power-system forecasts. |
| Foundation Models for the Electric Power Grid | Hendrik F. Hamann, Thomas Brunschwiler, Blazhe Gjorgiev et al. | 2024 | [link](https://arxiv.org/abs/2407.09434) | 2024. Roadmap for multi-modal grid foundation models. |
| GENCO: A Unified Neural Solver Embedded in a Development Framework for Steady-State Grid Analysis | Alban Puech, Matteo Mazzonelli, Tamara R. Govindasamy et al. | 2026 | [link](https://arxiv.org/abs/2608.09921) | 2026. Neural solver and framework for steady-state grid analysis. |
| LUMINA: A Grid Foundation Model for Benchmarking AC Optimal Power Flow Surrogate Learning | Hongwei Jin, Keunju Song, Zeeshan Memon et al. | 2026 | [link](https://arxiv.org/abs/2605.02133) | 2026. Grid foundation model benchmark for AC-OPF surrogate learning. |
| OPFData: Large-scale datasets for AC optimal power flow with topological perturbations | Sean Lovett, Miha Zgubic, Sofia Liguori et al. | 2024 | [link](https://arxiv.org/abs/2406.07234) | 2024. DeepMind AC-OPF dataset with N-1 topology changes. |
| Time Series Foundation Models for Energy Load Forecasting on Consumer Hardware | Luigi Simeone | 2026 | [link](https://arxiv.org/abs/2602.10848) | 2026. Zero-shot TSFM load forecasting on consumer hardware using ERCOT data. |
| Time-LLM: Time Series Forecasting by Reprogramming Large Language Models | Ming Jin, Shiyu Wang, Lintao Ma et al. | 2023 | [link](https://arxiv.org/abs/2310.01728) | 2023. Reprograms a frozen LLM for time-series forecasting. |
| Time-MoE: Billion-Scale Time Series Foundation Models with Mixture of Experts | Xiaoming Shi, Shiyu Wang, Yuqi Nie et al. | 2024 | [link](https://arxiv.org/abs/2409.16040) | 2024. Sparse MoE time-series foundation model. |
| Unified Training of Universal Time Series Forecasting Transformers | Gerald Woo, Chenghao Liu, Akshat Kumar et al. | 2024 | [link](https://arxiv.org/abs/2402.02592) | 2024. Moirai universal time-series transformer. |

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
