# Track 2: Intelligence per Joule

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

_111 catalog entries in this section._

## Repos and tools (65)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [AI Energy Score](https://github.com/huggingface/AIEnergyScore) | Hugging Face (Sasha Luccioni and collaborators) | MIT | 44 | Evaluation harness for Hugging Face AI Energy Score. |
| [AutoAWQ](https://github.com/casper-hansen/AutoAWQ) | Casper Hansen | MIT | 2341 | Easy AWQ quantization toolkit. Repository is archived. |
| [AutoGPTQ](https://github.com/AutoGPTQ/AutoGPTQ) | AutoGPTQ contributors | MIT | 5064 | GPTQ quantization toolkit for Transformers models. Repository is archived. |
| [AWQ](https://github.com/mit-han-lab/llm-awq) | MIT HAN Lab (Song Han et al.) | MIT | 3693 | Activation-aware 4-bit weight quantization for LLM compression and acceleration. |
| [BitNet](https://github.com/microsoft/BitNet) | Microsoft Research | MIT | 43158 | 1-bit / 1.58-bit LLM inference kernels. |
| [bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) | Tim Dettmers and bitsandbytes-foundation | MIT | 8580 | 8-bit and 4-bit optimizers and inference kernels. |
| [Carbon Aware SDK](https://github.com/Green-Software-Foundation/carbon-aware-sdk) | Green Software Foundation | MIT | 602 | SDK for carbon-aware compute scheduling. |
| [carbontracker](https://github.com/saintslab/carbontracker) | Lasse F. Wolff Anthony et al. | MIT | 491 | Predicts and tracks energy and carbon of training runs. |
| [Cloud Carbon Footprint](https://github.com/cloud-carbon-footprint/cloud-carbon-footprint) | Thoughtworks and community | Apache-2.0 | 1058 | Estimates cloud energy and carbon from billing and usage data. |
| [CodeCarbon](https://github.com/mlco2/codecarbon) | ML CO2 / CodeCarbon contributors (Sasha Luccioni, Victor Schmidt et al.) | MIT | 1970 | Python library tracking CPU/GPU/RAM energy and estimated CO2. |
| [DeepSpeed](https://github.com/deepspeedai/DeepSpeed) | Microsoft | Apache-2.0 | 43530 | Training and inference optimization library (ZeRO, quantization). |
| [DuoAttention](https://github.com/mit-han-lab/duo-attention) | MIT HAN Lab | MIT | 547 | Splits attention heads into retrieval and streaming heads to cut KV-cache memory and energy. |
| [Eco2AI](https://github.com/sb-ai-lab/Eco2AI) | Sber AI Lab | Apache-2.0 | 283 | Python library for tracking energy and CO2 of ML jobs. |
| [EnergyPlus](https://energyplus.net) | US DOE / NREL and partners |  |  | Whole-building energy simulator used for cooling and load studies. |
| [ExecuTorch](https://github.com/pytorch/executorch) | PyTorch | NOASSERTION | 5270 | On-device PyTorch inference runtime. |
| [Experiment Impact Tracker](https://github.com/Breakend/experiment-impact-tracker) | Peter Henderson et al. | MIT | 292 | Tracks energy and carbon of ML experiments. Repository is archived. |
| [FlashAttention](https://github.com/Dao-AILab/flash-attention) | Tri Dao and collaborators | BSD-3-Clause | 25487 | IO-aware exact attention kernels that cut memory traffic and energy. |
| [Gemma](https://github.com/google-deepmind/gemma) | Google DeepMind | Apache-2.0 | 5977 | Open lightweight LLM family for on-device and laptop inference. |
| [GPTQ](https://github.com/IST-DASLab/gptq) | IST Austria DASLab (Elias Frantar et al.) | Apache-2.0 | 2412 | Reference GPTQ post-training quantization code. |
| [Intelligence per Watt project site](https://hazyresearch.stanford.edu/intelligence-per-watt) | Stanford Hazy Research and Scaling Intelligence Lab |  |  | Defines IPJ and IPW and documents the measurement setup. |
| [intelligence-per-watt](https://github.com/HazyResearch/intelligence-per-watt) | Stanford Hazy Research and Scaling Intelligence Lab | Apache-2.0 | 124 | Official IPW/IPJ profiling harness for local LLM inference on Apple Silicon, NVIDIA, AMD, and RAPL. |
| [Kepler](https://github.com/sustainable-computing-io/kepler) | Sustainable Computing / CNCF | Apache-2.0 | 1633 | Kubernetes energy exporter for pods, nodes, and GPUs. |
| [llama-cpp-python](https://github.com/abetlen/llama-cpp-python) | Andrei Betlen | MIT | 10730 | Python bindings for llama.cpp. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Georgi Gerganov and ggml-org contributors | MIT | 141192 | CPU/GPU GGUF inference runtime widely used for laptop energy measurements. |
| [llamafile](https://github.com/mozilla-ai/llamafile) | Mozilla.ai / Justine Tunney | NOASSERTION | 27008 | Single-file local LLM runtime for CPU inference. |
| [LLM Compressor](https://github.com/vllm-project/llm-compressor) | vLLM project / Neural Magic | Apache-2.0 | 4057 | Quantization and sparsity recipes for vLLM serving. |
| [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | EleutherAI | MIT | 14780 | Standard accuracy harness to pair with energy measurements. |
| [LMDeploy](https://github.com/InternLM/lmdeploy) | Shanghai AI Laboratory InternLM team | Apache-2.0 | 8189 | Toolkit for compressing and serving LLMs. |
| [MARO](https://github.com/microsoft/maro) | Microsoft | MIT | 922 | Multi-agent resource optimization platform with data-center VM provisioning scenarios. |
| [ML.ENERGY Leaderboard](https://github.com/ml-energy/leaderboard) | ML.ENERGY Initiative |  | 15 | Open code behind the ML.ENERGY inference-energy leaderboard. |
| [MLC LLM](https://github.com/mlc-ai/mlc-llm) | MLC LLM contributors | Apache-2.0 | 23729 | Universal LLM deployment via TVM compilation. |
| [MLPerf Inference](https://github.com/mlcommons/inference) | MLCommons | Apache-2.0 | 1679 | Industry inference benchmark suite, including power-aware submissions. |
| [MLPerf Power](https://github.com/mlcommons/power-dev) | MLCommons | Apache-2.0 | 28 | Power-measurement code for MLPerf. |
| [MLX](https://github.com/ml-explore/mlx) | Apple Machine Learning Research | MIT | 29670 | Array framework for Apple Silicon, used by mlx-lm for efficient local inference. |
| [mlx-lm](https://github.com/ml-explore/mlx-lm) | Apple Machine Learning Research | MIT | 8116 | Local LLM inference and quantization on Apple Silicon. |
| [Neural Compressor](https://github.com/intel/neural-compressor) | Intel | Apache-2.0 | 2749 | Quantization, pruning, and distillation for Intel hardware. |
| [Ollama](https://github.com/ollama/ollama) | Ollama | MIT | 191859 | Local model runner wrapping llama.cpp and other backends. |
| [ONNX Runtime](https://github.com/microsoft/onnxruntime) | Microsoft | MIT | 354 | Cross-platform inference runtime with quantization support. |
| [OpenG2G](https://github.com/gpu2grid/openg2g) | ML.ENERGY / gpu2grid | Apache-2.0 | 36 | Simulates GPU inference power against OpenDSS grid voltages. |
| [OpenVINO](https://github.com/openvinotoolkit/openvino) | Intel | Apache-2.0 | 13960 | Inference toolkit for Intel CPUs, iGPUs, and NPUs. |
| [Optimum](https://github.com/huggingface/optimum) | Hugging Face | Apache-2.0 | 3560 | Hardware-aware optimization of Transformers models. |
| [PEFT](https://github.com/huggingface/peft) | Hugging Face | Apache-2.0 | 22086 | Parameter-efficient fine-tuning (LoRA and related methods). |
| [Phi-3 Cookbook](https://github.com/microsoft/PhiCookBook) | Microsoft | MIT | 3917 | Recipes for running Phi small language models locally. |
| [PowerAPI](https://github.com/powerapi-ng/powerapi) | PowerAPI / Inria | BSD-3-Clause | 256 | Software-defined power meters for processes and VMs. |
| [Qwen2.5](https://qwenlm.github.io/blog/qwen2.5/) | Alibaba Qwen team | Apache-2.0 |  | Open Qwen2.5 model family used as an efficient local baseline. GitHub repo currently redirects to Qwen3. |
| [Qwen3](https://github.com/QwenLM/Qwen3) | Alibaba Qwen team |  | 27846 | Open LLM family with dense and MoE variants for local inference. |
| [Scaphandre](https://github.com/hubblo-org/scaphandre) | Hubblo | Apache-2.0 | 2026 | Host, VM, and process energy metrology agent. |
| [SGLang](https://github.com/sgl-project/sglang) | SGLang team | Apache-2.0 | 40314 | Structured generation runtime with efficient KV-cache reuse. |
| [SmoothQuant](https://github.com/mit-han-lab/smoothquant) | MIT HAN Lab | MIT | 1708 | W8A8 quantization for efficient LLM inference. |
| [SparseGPT](https://github.com/IST-DASLab/sparsegpt) | IST Austria DASLab | Apache-2.0 | 903 | One-shot pruning of large GPT models. |
| [StreamingLLM](https://github.com/mit-han-lab/streaming-llm) | MIT HAN Lab | MIT | 7270 | Attention-sink method for streaming long-context LLM inference with bounded KV cache. |
| [SustainDC](https://github.com/HewlettPackard/dc-rl) | Hewlett Packard Labs | MIT | 139 | Gymnasium environments for sustainable data-center control: workload scheduling, cooling, and batteries. |
| [TensorRT Model Optimizer](https://github.com/NVIDIA/Model-Optimizer) | NVIDIA | Apache-2.0 | 5892 | Quantization and sparsity toolkit for TensorRT deployment. |
| [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) | NVIDIA | NOASSERTION | 15420 | Optimized LLM inference runtime for NVIDIA GPUs. |
| [Text Generation Inference](https://github.com/huggingface/text-generation-inference) | Hugging Face | Apache-2.0 | 10860 | Production LLM serving stack with quantization and batching. Repository is archived. |
| [TinyChatEngine](https://github.com/mit-han-lab/TinyChatEngine) | MIT HAN Lab | MIT | 973 | On-device LLM inference engine used with AWQ 4-bit models. |
| [torchao](https://github.com/pytorch/ao) | PyTorch | NOASSERTION | 3061 | PyTorch native quantization and sparsity. |
| [Transformers](https://github.com/huggingface/transformers) | Hugging Face | Apache-2.0 | 170498 | Model library used to load open LLMs and energy-score models. |
| [Unsloth](https://github.com/unslothai/unsloth) | Unsloth AI | Apache-2.0 | 85745 | Memory-efficient fine-tuning kernels for open LLMs. |
| [Vessim](https://github.com/dos-group/vessim) | DOS Group (TU Berlin) | MIT | 105 | Co-simulation of computing systems with local energy and storage. |
| [vLLM](https://github.com/vllm-project/vllm) | vLLM project (UC Berkeley Sky Computing and community) | Apache-2.0 | 99838 | High-throughput paged-attention LLM serving, used for GPU energy-per-token tests. |
| [Wanda](https://github.com/locuslab/wanda) | CMU Locus Lab | MIT | 888 | Pruning by weights and activations. |
| [xFormers](https://github.com/facebookresearch/xformers) | Meta | NOASSERTION | 10594 | Memory-efficient attention operators. |
| [Zeus](https://github.com/ml-energy/zeus) | ML.ENERGY (Jae-Won Chung, Mosharaf Chowdhury, University of Michigan) | Apache-2.0 | 394 | Deep-learning energy measurement and optimization library. |
| [Zeus getting started](https://ml.energy/zeus/getting_started) | ML.ENERGY |  |  | Tutorial for GPU and Apple Silicon energy profiling. |

## Models (Hugging Face and open weights) (8)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [BitNet b1.58 2B 4T](https://huggingface.co/microsoft/bitnet-b1.58-2B-4T) | Microsoft Research | MIT | 1532 | 1.58-bit open LLM aimed at low-energy inference. |
| [Gemma 2 2B IT](https://huggingface.co/google/gemma-2-2b-it) | Google | Gemma | 1655 | Compact open model for laptop inference. |
| [Llama 3.2 3B Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | Meta | Llama 3.2 | 3298 | Small open-weight instruct model for on-device IPJ tests. |
| [Phi-3 Mini 4K Instruct](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct) | Microsoft | MIT | 1483 | Small language model designed for efficient local inference. |
| [Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | Alibaba Qwen | Apache-2.0 | 1644 | Open 7B instruct model used as a local efficiency baseline. |
| [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) | Alibaba Qwen | Apache-2.0 | 1610 | Open 8B model for laptop and GPU energy tests. |
| [SmolLM2 1.7B Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) | Hugging Face | Apache-2.0 | 782 | Small fully open model for energy-constrained inference. |
| [TinyLlama 1.1B Chat](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0) | TinyLlama | Apache-2.0 | 1962 | 1.1B chat model useful as a draft model in speculative decoding. |

## Datasets (1)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [Electricity Maps](https://electricitymaps.com) | Electricity Maps |  |  | Grid carbon-intensity data for carbon-aware compute. |

## Papers (17)

| Name | Authors | Year | Link | Why it is useful |
|---|---|---|---|---|
| A Simple and Effective Pruning Approach for Large Language Models | Mingjie Sun, Zhuang Liu, Anna Bair, J. Zico Kolter | 2023 | [link](https://arxiv.org/abs/2306.11695) | 2023. Wanda pruning by weights and activations. |
| AI Energy Score v2 | Sasha Luccioni, Hugging Face |  | [link](https://huggingface.co/blog/sasha/ai-energy-score-v2) | Methodology for Wh per 1,000 queries, including reasoning models. |
| AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration | Ji Lin, Jiaming Tang, Haotian Tang, Shang Yang, Song Han et al. | 2023 | [link](https://arxiv.org/abs/2306.00978) | 2023. 4-bit weight quantization that protects salient channels. |
| Efficient Memory Management for Large Language Model Serving with PagedAttention | Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. | 2023 | [link](https://arxiv.org/abs/2309.06180) | 2023. vLLM PagedAttention for high-throughput serving. |
| Energy Efficiency of Locally Deployed LLMs: A Preliminary Quantitative GPU Power Benchmark | Philipp M. Zahl, Elja Dalipaj, Anika Hennig et al. | 2026 | [link](https://arxiv.org/abs/2608.00008) | 2026. GPU power benchmark of local LLMs on consumer hardware. |
| FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness | Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra, Christopher Re | 2022 | [link](https://arxiv.org/abs/2205.14135) | 2022. Attention kernel that reduces HBM traffic. |
| GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers | Elias Frantar, Saleh Ashkboos, Torsten Hoefler, Dan Alistarh | 2022 | [link](https://arxiv.org/abs/2210.17323) | 2022. One-shot GPTQ weight quantization. |
| Intelligence per Watt: Measuring Intelligence Efficiency of Local AI | Jon Saad-Falcon, Avanika Narayan, Azalia Mirhoseini, Christopher Re, John Hennessy et al. | 2025 | [link](https://arxiv.org/abs/2511.07885) | 2025. Defines IPW; local LMs and accelerators measured on 1M queries. |
| LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale | Tim Dettmers, Mike Lewis, Younes Belkada, Luke Zettlemoyer | 2022 | [link](https://arxiv.org/abs/2208.07339) | 2022. Outlier-aware 8-bit inference. |
| QLoRA: Efficient Finetuning of Quantized LLMs | Tim Dettmers, Artidoro Pagnoni, Ari Holtzman, Luke Zettlemoyer | 2023 | [link](https://arxiv.org/abs/2305.14314) | 2023. 4-bit fine-tuning that cuts training memory and energy. |
| SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models | Guangxuan Xiao, Ji Lin, Mickael Seznec, Hao Wu, Julien Demouth, Song Han | 2022 | [link](https://arxiv.org/abs/2211.10438) | 2022. W8A8 quantization by migrating quantization difficulty from activations to weights. |
| Sustainable LLM Inference for Edge AI: Evaluating Quantized LLMs for Energy Efficiency, Output Quality, and Inference Latency | Erik Johannes Husom, Arda Goknil, Merve Astekin et al. | 2025 | [link](https://arxiv.org/abs/2504.03360) | 2025. Quantized LLMs on edge hardware for energy, accuracy, and latency. |
| SustainDC: Benchmarking for Sustainable Data Center Control | Hewlett Packard Labs authors | 2024 | [link](https://arxiv.org/abs/2408.07841) | 2024. Multi-agent RL benchmark for data-center workload, cooling, and battery control. |
| Systematic Characterization of LLM Quantization: A Performance, Energy, and Quality Perspective | Tianyao Shi, Yi Ding et al. | 2025 | [link](https://arxiv.org/abs/2508.16712) | 2025. Compares INT4/INT8/FP8 quantization on energy and accuracy. |
| The ML.ENERGY Benchmark: Toward Automated Inference Energy Measurement and Optimization | Jae-Won Chung, Jeff J. Ma, Ruofan Wu et al. | 2025 | [link](https://arxiv.org/abs/2505.06371) | 2025. Automated inference energy measurement and optimization. |
| The SIMPLE Law for Energy Cost of LLM Inference | Hiari Pizzini Cavagna, Andrea Proia, Daniele Cesarini et al. | 2026 | [link](https://arxiv.org/abs/2611.03330) | 2026. IPJ peaks at an intermediate reasoning budget. |
| TokenPowerBench: Benchmarking the Power Consumption of LLM Inference | Chenxu Niu, Wei Zhang, Jie Li et al. | 2025 | [link](https://arxiv.org/abs/2512.03024) | 2025. Token-level power and energy benchmarking across models. |

## People and labs (10)

| Name | Affiliation | Profile | Focus |
|---|---|---|---|
| Adam Belay | MIT CSAIL | [profile](https://people.csail.mit.edu/abelay/) | MIT CSAIL. ML.ENERGY collaborator. |
| Azalia Mirhoseini, Christopher Re | Stanford Scaling Intelligence / Hazy Research | [profile](https://scalingintelligence.stanford.edu) | Stanford Scaling Intelligence / Hazy Research. Senior authors of IPW. |
| Jae-Won Chung, Mosharaf Chowdhury | University of Michigan | [profile](https://web.eecs.umich.edu/~mosharaf/) | University of Michigan. ML.ENERGY, Zeus, OpenG2G. |
| John Hennessy | Stanford | [profile](https://hennessy.stanford.edu/) | Stanford. Co-author of Intelligence per Watt. |
| Jon Saad-Falcon, Avanika Narayan | Stanford | [profile](https://hazyresearch.stanford.edu/intelligence-per-watt/) | Stanford. Lead authors of Intelligence per Watt. |
| Sasha Luccioni | Hugging Face | [profile](https://huggingface.co/blog/sasha/ai-energy-score-v2) | Hugging Face. AI Energy Score, CodeCarbon. |
| Song Han | MIT HAN Lab | [profile](https://hanlab.mit.edu) | MIT HAN Lab. AWQ, SmoothQuant, TinyChat, MIT 6.5940. |
| Tim Dettmers | University of Washington / bitsandbytes | [profile](https://timdettmers.com) | University of Washington / bitsandbytes. LLM.int8, QLoRA, bitsandbytes. |
| Tri Dao | Princeton / Together AI | [profile](https://tridao.me) | Princeton / Together AI. FlashAttention. |
| Vivienne Sze | MIT EEMS | [profile](https://eems.mit.edu/principal-investigator-vivienne-sze) | MIT EEMS. Energy-efficient AI hardware. |

## Communities (10)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [CodeCarbon project site](https://codecarbon.io) | CodeCarbon / ML CO2 | MIT |  | Project site for CodeCarbon. |
| [Green Software Foundation](https://greensoftware.foundation) | GSF |  |  | SCI specification and carbon-aware SDK. |
| [Green500](https://www.top500.org/lists/green500) | TOP500 / Green500 |  |  | Energy-efficiency ranking of supercomputers. |
| [MIT 6.5940 TinyML and Efficient AI](https://hanlab.mit.edu/courses/2026-fall-65940) | Song Han, MIT HAN Lab |  |  | Open course on quantization, pruning, and efficient LLM serving. |
| [ML.ENERGY](https://ml.energy) | University of Michigan and collaborators |  |  | Research initiative on measuring and optimizing ML energy. |
| [ML.ENERGY Leaderboard site](https://ml.energy/leaderboard) | ML.ENERGY Initiative |  |  | Public leaderboard of joules per token and latency for open LLMs. |
| [MLCommons Power working group](https://mlcommons.org/working-groups/benchmarks/power) | MLCommons |  |  | Standard power measurement methodology for MLPerf. |
| [MLPerf Inference Datacenter](https://mlcommons.org/benchmarks/inference-datacenter) | MLCommons |  |  | Industry inference benchmark with optional power measurements. |
| [Open Compute Project](https://www.opencompute.org) | OCP |  |  | Open data-center hardware designs affecting facility energy. |
| [Software Carbon Intensity](https://sci.greensoftware.foundation) | Green Software Foundation |  |  | SCI specification for software carbon intensity. |
