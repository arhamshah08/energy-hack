# Open models toolbox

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

On Windows, activate with `.venv\Scripts\activate`.

You should see 24 forecast rows for California ISO (CISO) demand, with 0.1, 0.5, and 0.9 quantiles. The first download of Chronos-2 is about 120 million parameters. Write down the median forecast. A later baseline is a seasonal naive guess: the demand from the same hour one day earlier.

The Chronos README now also documents Chronos-3. This first baseline stays on Chronos-2 because that model card is already in this catalog and runs on CPU.

## How to prepare

1. Run the Chronos-2 baseline from the repo root.
2. Compare it with a seasonal naive guess on the same CISO series.
3. Read [Foundation Models for the Electric Power Grid](https://arxiv.org/abs/2407.09434) if your track needs a grid model, or the [Chronos paper](https://arxiv.org/abs/2403.07815) if you need a forecast.

## References

Full catalog tables for this toolbox: [references.md](references.md). Credits: [CREDITS.md](../CREDITS.md).
