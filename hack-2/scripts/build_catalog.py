#!/usr/bin/env python3
"""Build hack-2/catalog.json from mined sources plus live GitHub/HF/arXiv metadata.

Read-only: GitHub GraphQL, Hugging Face API, arXiv API, HTTP link checks.
Does not star, fork, comment, or open issues.
"""
from __future__ import annotations

import concurrent.futures as cf
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HACK2 = ROOT / "hack-2"
OUT = HACK2 / "catalog.json"
CACHE = Path("/tmp/hack2-research")
UA = "Mozilla/5.0 (compatible; energy-hack-catalog/1.0; research)"

SKIP_GITHUB = {
    "mzy2240/ESA",
    "mzy2240/EasySimauto.jl",
    "ieeh-tu-dresden/powerfactory-tools",
    "yasirroni/matpower-pip",
    "felipemarkson/dssdata",
    "ames-market/AMES-v4.0",
    "wangzhecheng/DeepSolar",
    "PowerCyberTraining/powercybertraining.github.io",
    "CURENT/demo",
    "CRESYM/colib0.github.io",
    "sagswell/comtrade-sample-files",
    "tamu-engineering-research/COVID-EMDA",
    "owid/energy-data",
}

CAT_TRACK = {
    "steady-state": "track-1",
    "ops": "track-1",
    "opl": "track-1",
    "llm": "track-1",
    "education": "track-1",
    "intf": "track-1",
    "dataman": "track-1",
    "data": "track-1",
    "mrl": "track-3",
    "electro-mechanical": "track-3",
    "emt": "track-3",
    "cosim": "track-3",
    "vis": "track-3",
    "msg": "track-3",
}

WHY = {
    "track-1": "Useful as a solver, model, or benchmark for writing or accelerating grid algorithms.",
    "track-2": "Useful for measuring or reducing energy per AI training or inference step.",
    "track-3": "Useful for autonomous or assisted grid operations, forecasting, or flexibility control.",
    "open-models": "Useful as an open model, dataset, or benchmark for energy and grid foundation models.",
}

# Extra repos not fully covered by best-of-ps. (github_id, track, category, name, author, description)
EXTRAS = [
    ("algorithmicsuperintelligence/openevolve", "track-1", "repo", "OpenEvolve", "Asankhaya Sharma (codelion) and Algorithmic Superintelligence", "Open-source AlphaEvolve-style evolutionary coding agent. An LLM mutates programs and an evaluator scores them, which is the core loop for evolving grid heuristics."),
    ("codelion/openevolve", "track-1", "repo", "OpenEvolve (codelion mirror)", "Asankhaya Sharma", "Earlier GitHub location of OpenEvolve. Prefer algorithmicsuperintelligence/openevolve if both resolve."),
    ("SakanaAI/ShinkaEvolve", "track-1", "repo", "ShinkaEvolve", "Sakana AI", "Sample-efficient LLM program evolution with a tutorial notebook for plugging in a custom evaluator."),
    ("google-deepmind/funsearch", "track-1", "repo", "FunSearch", "Google DeepMind", "Original FunSearch evolutionary code-discovery repo. Reference implementation for LLM-guided heuristic search."),
    ("AI4CO/ReEvo", "track-1", "repo", "ReEvo", "AI4CO / Haoran Ye et al.", "Reflective evolution: LLMs act as hyper-heuristics for combinatorial optimization."),
    ("FeiLiu36/LLM4AD", "track-1", "repo", "LLM4AD", "Fei Liu et al.", "Evolution of Heuristics (EoH) and the LLM4AD algorithm-design benchmark suite."),
    ("FeiLiu36/LLM4AlgorithmDesign", "track-1", "repo", "LLM4AlgorithmDesign", "Fei Liu et al.", "Earlier name of the LLM4AD / EoH algorithm-design suite."),
    ("zhichao-lu/llm-eps", "track-1", "repo", "LLM-EPS", "Zhichao Lu et al.", "LLM evolutionary program search for combinatorial optimization."),
    ("lycl27/LLMModelReduction", "track-1", "repo", "LLMModelReduction", "Yichen Liu, Haiwang Zhong, Chongqing Kang et al. (Tsinghua)", "Code for LLM-driven evolution of unit-commitment model reduction, using a local LLM on IEEE test cases."),
    ("locuslab/DC3", "track-1", "repo", "DC3", "Priya Donti, David Rolnick, J. Zico Kolter (CMU / Mila)", "Deep Constraint Completion and Correction for AC-OPF with hard feasibility constraints."),
    ("ccoffrin/ac-opf-bounds", "track-1", "repo", "ac-opf-bounds", "Carleton Coffrin (LANL)", "AC-OPF relaxation bounds and benchmark scripts used with PGLib and PowerModels."),
    ("Power-Systems-Optimization-Course/power-systems-optimization", "track-1", "repo", "Power Systems Optimization Course", "Power Systems Optimization Course contributors", "Open university course on OPF, unit commitment, and Julia/JuMP formulations."),
    ("lanl-ansi/tutorial-grid-science", "track-1", "repo", "LANL Grid Science Tutorial", "Los Alamos National Laboratory ANSI", "Hands-on notebooks introducing PowerModels.jl OPF formulations and relaxations."),
    ("MOSSLab-MIT/pfdelta", "track-1", "repo", "PFDelta", "MIT MOSSLab (Priya Donti)", "Power-flow benchmark under load, generation, and topology variation."),
    ("microsoft/GridSFM", "track-1", "repo", "GridSFM code", "Microsoft Research", "Training and inference code for Microsoft GridSFM, a graph foundation model for AC-OPF."),
    ("gridfm/gridfm-graphkit", "open-models", "repo", "gridfm-graphkit", "LF Energy OpenGridFM (IBM, Hydro-Quebec and collaborators)", "Graph neural foundation-model training kit for power grids."),
    ("gridfm/gridfm-datakit", "open-models", "repo", "gridfm-datakit", "LF Energy OpenGridFM", "Multi-grid AC-OPF dataset generator for GridFM training."),
    ("Power-Agent/PowerMCP", "track-1", "repo", "PowerMCP", "Harvard PowerAgent (Le Xie lab)", "MCP tools that let LLM agents call power-system analysis software."),
    ("Power-Agent/PowerFM", "open-models", "repo", "PowerFM", "Harvard PowerAgent", "Foundation-model experiments for power-system tasks."),
    ("Power-Agent/PowerWF", "track-1", "repo", "PowerWorkflow", "Harvard PowerAgent", "Agentic workflow tooling for power-system analysis."),
    ("Power-Agent/PowerSkills", "track-1", "repo", "PowerSkills", "Harvard PowerAgent", "Skill library for LLM agents working on power-system problems."),
    ("Power-Agent/PowerAgentBench", "track-1", "repo", "PowerAgentBench", "Harvard PowerAgent", "Benchmark for LLM agents on power-system analysis tasks."),
    ("HazyResearch/intelligence-per-watt", "track-2", "repo", "intelligence-per-watt", "Stanford Hazy Research and Scaling Intelligence Lab", "Official IPW/IPJ profiling harness for local LLM inference on Apple Silicon, NVIDIA, AMD, and RAPL."),
    ("ml-energy/zeus", "track-2", "repo", "Zeus", "ML.ENERGY (Jae-Won Chung, Mosharaf Chowdhury, University of Michigan)", "Deep-learning energy measurement and optimization library."),
    ("ml-energy/leaderboard", "track-2", "repo", "ML.ENERGY Leaderboard", "ML.ENERGY Initiative", "Open code behind the ML.ENERGY inference-energy leaderboard."),
    ("huggingface/AIEnergyScore", "track-2", "repo", "AI Energy Score", "Hugging Face (Sasha Luccioni and collaborators)", "Evaluation harness for Hugging Face AI Energy Score."),
    ("mlco2/codecarbon", "track-2", "repo", "CodeCarbon", "ML CO2 / CodeCarbon contributors (Sasha Luccioni, Victor Schmidt et al.)", "Python library tracking CPU/GPU/RAM energy and estimated CO2."),
    ("ml-explore/mlx-lm", "track-2", "repo", "mlx-lm", "Apple Machine Learning Research", "Local LLM inference and quantization on Apple Silicon."),
    ("ml-explore/mlx", "track-2", "repo", "MLX", "Apple Machine Learning Research", "Array framework for Apple Silicon, used by mlx-lm for efficient local inference."),
    ("mit-han-lab/llm-awq", "track-2", "repo", "AWQ", "MIT HAN Lab (Song Han et al.)", "Activation-aware 4-bit weight quantization for LLM compression and acceleration."),
    ("mit-han-lab/smoothquant", "track-2", "repo", "SmoothQuant", "MIT HAN Lab", "W8A8 quantization for efficient LLM inference."),
    ("mit-han-lab/streaming-llm", "track-2", "repo", "StreamingLLM", "MIT HAN Lab", "Attention-sink method for streaming long-context LLM inference with bounded KV cache."),
    ("mit-han-lab/duo-attention", "track-2", "repo", "DuoAttention", "MIT HAN Lab", "Splits attention heads into retrieval and streaming heads to cut KV-cache memory and energy."),
    ("mit-han-lab/TinyChatEngine", "track-2", "repo", "TinyChatEngine", "MIT HAN Lab", "On-device LLM inference engine used with AWQ 4-bit models."),
    ("vllm-project/vllm", "track-2", "repo", "vLLM", "vLLM project (UC Berkeley Sky Computing and community)", "High-throughput paged-attention LLM serving, used for GPU energy-per-token tests."),
    ("sgl-project/sglang", "track-2", "repo", "SGLang", "SGLang team", "Structured generation runtime with efficient KV-cache reuse."),
    ("ggml-org/llama.cpp", "track-2", "repo", "llama.cpp", "Georgi Gerganov and ggml-org contributors", "CPU/GPU GGUF inference runtime widely used for laptop energy measurements."),
    ("ollama/ollama", "track-2", "repo", "Ollama", "Ollama", "Local model runner wrapping llama.cpp and other backends."),
    ("bitsandbytes-foundation/bitsandbytes", "track-2", "repo", "bitsandbytes", "Tim Dettmers and bitsandbytes-foundation", "8-bit and 4-bit optimizers and inference kernels."),
    ("casper-hansen/AutoAWQ", "track-2", "repo", "AutoAWQ", "Casper Hansen", "Easy AWQ quantization toolkit."),
    ("AutoGPTQ/AutoGPTQ", "track-2", "repo", "AutoGPTQ", "AutoGPTQ contributors", "GPTQ quantization toolkit for Transformers models."),
    ("IST-DASLab/gptq", "track-2", "repo", "GPTQ", "IST Austria DASLab (Elias Frantar et al.)", "Reference GPTQ post-training quantization code."),
    ("IST-DASLab/sparsegpt", "track-2", "repo", "SparseGPT", "IST Austria DASLab", "One-shot pruning of large GPT models."),
    ("princeton-nlp/LLM.int8", "track-2", "repo", "LLM.int8()", "Tim Dettmers et al.", "8-bit matrix multiplication for transformer inference."),
    ("locuslab/wanda", "track-2", "repo", "Wanda", "CMU Locus Lab", "Pruning by weights and activations."),
    ("Dao-AILab/flash-attention", "track-2", "repo", "FlashAttention", "Tri Dao and collaborators", "IO-aware exact attention kernels that cut memory traffic and energy."),
    ("huggingface/text-generation-inference", "track-2", "repo", "Text Generation Inference", "Hugging Face", "Production LLM serving stack with quantization and batching."),
    ("NVIDIA/TensorRT-LLM", "track-2", "repo", "TensorRT-LLM", "NVIDIA", "Optimized LLM inference runtime for NVIDIA GPUs."),
    ("InternLM/lmdeploy", "track-2", "repo", "LMDeploy", "Shanghai AI Laboratory InternLM team", "Toolkit for compressing and serving LLMs."),
    ("mlc-ai/mlc-llm", "track-2", "repo", "MLC LLM", "MLC LLM contributors", "Universal LLM deployment via TVM compilation."),
    ("mozilla-ai/llamafile", "track-2", "repo", "llamafile", "Mozilla.ai / Justine Tunney", "Single-file local LLM runtime for CPU inference."),
    ("abetlen/llama-cpp-python", "track-2", "repo", "llama-cpp-python", "Andrei Betlen", "Python bindings for llama.cpp."),
    ("unslothai/unsloth", "track-2", "repo", "Unsloth", "Unsloth AI", "Memory-efficient fine-tuning kernels for open LLMs."),
    ("huggingface/optimum", "track-2", "repo", "Optimum", "Hugging Face", "Hardware-aware optimization of Transformers models."),
    ("huggingface/peft", "track-2", "repo", "PEFT", "Hugging Face", "Parameter-efficient fine-tuning (LoRA and related methods)."),
    ("pytorch/ao", "track-2", "repo", "torchao", "PyTorch", "PyTorch native quantization and sparsity."),
    ("intel/neural-compressor", "track-2", "repo", "Neural Compressor", "Intel", "Quantization, pruning, and distillation for Intel hardware."),
    ("microsoft/BitNet", "track-2", "repo", "BitNet", "Microsoft Research", "1-bit / 1.58-bit LLM inference kernels."),
    ("microsoft/onnxruntime", "track-2", "repo", "ONNX Runtime", "Microsoft", "Cross-platform inference runtime with quantization support."),
    ("openvinotoolkit/openvino", "track-2", "repo", "OpenVINO", "Intel", "Inference toolkit for Intel CPUs, iGPUs, and NPUs."),
    ("pytorch/executorch", "track-2", "repo", "ExecuTorch", "PyTorch", "On-device PyTorch inference runtime."),
    ("NVIDIA/TensorRT-Model-Optimizer", "track-2", "repo", "TensorRT Model Optimizer", "NVIDIA", "Quantization and sparsity toolkit for TensorRT deployment."),
    ("vllm-project/llm-compressor", "track-2", "repo", "LLM Compressor", "vLLM project / Neural Magic", "Quantization and sparsity recipes for vLLM serving."),
    ("EleutherAI/lm-evaluation-harness", "track-2", "repo", "lm-evaluation-harness", "EleutherAI", "Standard accuracy harness to pair with energy measurements."),
    ("mlcommons/inference", "track-2", "repo", "MLPerf Inference", "MLCommons", "Industry inference benchmark suite, including power-aware submissions."),
    ("mlcommons/power-dev", "track-2", "repo", "MLPerf Power", "MLCommons", "Power-measurement code for MLPerf."),
    ("sustainable-computing-io/kepler", "track-2", "repo", "Kepler", "Sustainable Computing / CNCF", "Kubernetes energy exporter for pods, nodes, and GPUs."),
    ("hubblo-org/scaphandre", "track-2", "repo", "Scaphandre", "Hubblo", "Host, VM, and process energy metrology agent."),
    ("powerapi-ng/powerapi", "track-2", "repo", "PowerAPI", "PowerAPI / Inria", "Software-defined power meters for processes and VMs."),
    ("lf-energy/carbon-aware-sdk", "track-2", "repo", "Carbon Aware SDK (mirror check)", "Green Software Foundation", "SDK for shifting compute to lower-carbon times and regions."),
    ("Green-Software-Foundation/carbon-aware-sdk", "track-2", "repo", "Carbon Aware SDK", "Green Software Foundation", "SDK for carbon-aware compute scheduling."),
    ("cloud-carbon-footprint/cloud-carbon-footprint", "track-2", "repo", "Cloud Carbon Footprint", "Thoughtworks and community", "Estimates cloud energy and carbon from billing and usage data."),
    ("Breakend/experiment-impact-tracker", "track-2", "repo", "Experiment Impact Tracker", "Peter Henderson et al.", "Tracks energy and carbon of ML experiments."),
    ("lfwa/carbontracker", "track-2", "repo", "carbontracker", "Lasse F. Wolff Anthony et al.", "Predicts and tracks energy and carbon of training runs."),
    ("sb-ai-lab/Eco2AI", "track-2", "repo", "Eco2AI", "Sber AI Lab", "Python library for tracking energy and CO2 of ML jobs."),
    ("gpu2grid/openg2g", "track-2", "repo", "OpenG2G", "ML.ENERGY / gpu2grid", "Simulates GPU inference power against OpenDSS grid voltages."),
    ("microsoft/SustainDC", "track-2", "repo", "SustainDC", "Microsoft Research", "RL environment for data-center cooling and energy control."),
    ("dos-group/vessim", "track-2", "repo", "Vessim", "DOS Group (TU Berlin)", "Co-simulation of computing systems with local energy and storage."),
    ("Grid2op/grid2op", "track-3", "repo", "Grid2Op", "RTE France and LF Energy", "Power-grid sequential decision simulator behind L2RPN."),
    ("Grid2op/lightsim2grid", "track-3", "repo", "LightSim2Grid", "RTE / Grid2Op", "Fast C++ AC/DC power-flow backend for Grid2Op."),
    ("Grid2op/l2rpn-baselines", "track-3", "repo", "l2rpn-baselines", "RTE / Grid2Op", "Official L2RPN baseline RL and heuristic agents."),
    ("Grid2op/chronix2grid", "track-3", "repo", "Chronix2Grid", "RTE / Grid2Op", "Generates renewable and load chronics for Grid2Op."),
    ("Grid2op/grid2viz", "track-3", "repo", "grid2viz", "RTE and Artelys", "Visualization of Grid2Op agent rollouts."),
    ("rte-france/Grid2Op", "track-3", "repo", "Grid2Op (RTE France)", "RTE France", "Original RTE location of Grid2Op; current home is Grid2op/grid2op."),
    ("emarche/RL2Grid", "track-3", "repo", "RL2Grid", "Enrico Marchesini, Benjamin Donnot, Cathy Wu et al.", "Standardized RL benchmark suite on Grid2Op."),
    ("DavidKrame/RAD_agent__AI4RealNet_competition", "track-3", "repo", "RAD agent (AI4REALNET 2026)", "David Krame Kadurha, Alessandro Zocca, Sandjai Bhulai (VU Amsterdam)", "Rollout-based topology and dispatch agent from L2RPN 2026."),
    ("hamzaali412/SPAR_GOALUVM_AI4RealNets", "track-3", "repo", "SPAR (Goal@UVM)", "Muhammad Hamza Ali, Amritanshu Pandey, Samuel Chevalier (University of Vermont)", "Second-place L2RPN 2026 entry: splitting and power dispatch with adversarial risk awareness."),
    ("FraunhoferIEE/curriculumagent", "track-3", "repo", "CurriculumAgent", "Malte Lehna et al. (Fraunhofer IEE / Univ. Kassel)", "Curriculum-trained L2RPN topology agent."),
    ("enlite-ai/maze-l2rpn-2022-submission", "track-3", "repo", "Maze L2RPN 2022 submission", "enliteAI (Matthias Dorfer et al.)", "AlphaZero-based topology control agent that won L2RPN WCCI 2022."),
    ("citylearn-project/CityLearn", "track-3", "repo", "CityLearn", "CityLearn community, LF Energy", "Gymnasium environment for building energy coordination and demand response."),
    ("intelligent-environments-lab/CityLearn", "track-3", "repo", "CityLearn (IEL)", "Intelligent Environments Lab", "Earlier CityLearn repository; current home is citylearn-project/CityLearn."),
    ("robinhenry/gym-anm", "track-3", "repo", "Gym-ANM", "Robin Henry and Damien Ernst", "RL environments for active network management on distribution grids."),
    ("siemens/powergym", "track-3", "repo", "PowerGym", "Siemens", "Gym-like Volt-VAR control environment using OpenDSS."),
    ("chrisyeh96/sustaingym", "track-3", "repo", "SustainGym", "Chris Yeh et al.", "RL environments for sustainable energy systems."),
    ("StavrosOrf/EV2Gym", "track-3", "repo", "EV2Gym", "Stavros Orfanoudakis et al.", "V2G simulation environment for large-scale EV smart charging."),
    ("ugr-sail/sinergym", "track-3", "repo", "Sinergym", "University of Granada SAIL", "Gymnasium interface to EnergyPlus for building control."),
    ("ibpsa/project1-boptest", "track-3", "repo", "BOPTEST", "IBPSA Project 1", "Building optimization performance test framework."),
    ("NatLabRockies/BuildingsBench", "open-models", "repo", "BuildingsBench", "NREL / National Laboratory of the Rockies", "Benchmark and pretraining corpus for building load forecasting."),
    ("NREL/BuildingsBench", "open-models", "repo", "BuildingsBench (NREL)", "NREL", "NREL location of BuildingsBench."),
    ("OpenSTEF/openstef", "track-3", "repo", "OpenSTEF", "Alliander and LF Energy", "Production short-term electricity forecasting stack."),
    ("amazon-science/chronos-forecasting", "open-models", "repo", "Chronos", "Amazon Science", "Pretrained probabilistic time-series foundation models."),
    ("google-research/timesfm", "open-models", "repo", "TimesFM", "Google Research", "Decoder-only foundation model for zero-shot time-series forecasting."),
    ("SalesforceAIResearch/uni2ts", "open-models", "repo", "Moirai / Uni2TS", "Salesforce AI Research", "Any-variate universal time-series transformer."),
    ("time-series-foundation-models/lag-llama", "open-models", "repo", "Lag-Llama", "Arjun Ashok, Andrew Robert Williams et al.", "Open probabilistic foundation model for univariate time series."),
    ("Time-MoE/Time-MoE", "open-models", "repo", "Time-MoE", "Time-MoE authors", "Billion-scale sparse mixture-of-experts time-series foundation model."),
    ("thuml/Time-Series-Library", "open-models", "repo", "Time-Series-Library", "THUML (Tsinghua)", "Unified deep time-series model library used as forecasting baselines."),
    ("awslabs/gluonts", "track-3", "repo", "GluonTS", "AWS Labs", "Probabilistic time-series modeling toolkit."),
    ("unit8co/darts", "track-3", "repo", "Darts", "Unit8", "Forecasting library with classical and deep models."),
    ("facebook/prophet", "track-3", "repo", "Prophet", "Meta", "Additive forecasting procedure widely used as a load baseline."),
    ("Nixtla/neuralforecast", "track-3", "repo", "NeuralForecast", "Nixtla", "Neural forecasting models with a sklearn-like API."),
    ("Nixtla/statsforecast", "track-3", "repo", "StatsForecast", "Nixtla", "Fast statistical forecasting baselines."),
    ("sktime/sktime", "track-3", "repo", "sktime", "sktime contributors", "Unified time-series ML toolkit."),
    ("FlexMeasures/flexmeasures", "track-3", "repo", "FlexMeasures", "Seita and LF Energy", "Energy flexibility scheduling for loads, batteries, and generation."),
    ("openleadr/openleadr-python", "track-3", "repo", "OpenLEADR", "OpenLEADR and LF Energy", "OpenADR 2.0b client and server in Python."),
    ("citrineos/citrineos", "track-3", "repo", "CitrineOS", "LF Energy / S44", "OCPP 2.0.1 charger network management software."),
    ("EVerest/everest-core", "track-3", "repo", "EVerest", "PIONIX and LF Energy", "Firmware stack for standards-compliant EV charging."),
    ("mobilityhouse/ocpp", "track-3", "repo", "ocpp", "The Mobility House", "Python implementation of OCPP 1.6 and 2.0.1."),
    ("VOLTTRON/volttron", "track-3", "repo", "VOLTTRON", "PNNL", "Distributed control platform for buildings and grid edge devices."),
    ("GRIDAPPSD/GOSS-GridAPPS-D", "track-3", "repo", "GridAPPS-D", "PNNL", "Application platform for distribution-system operations."),
    ("pnnl/tesp", "track-3", "repo", "TESP", "PNNL", "Transactive Energy Simulation Platform."),
    ("GMLC-TDC/HELICS", "track-3", "repo", "HELICS", "GMLC / LLNL, PNNL, NREL and partners", "Hierarchical co-simulation framework for energy systems."),
    ("pvlib/pvlib-python", "track-3", "repo", "pvlib python", "pvlib community", "PV performance and forecasting library."),
    ("PyPSA/PyPSA", "track-1", "repo", "PyPSA", "Tom Brown and PyPSA contributors", "Python for Power System Analysis: power flow, OPF, and capacity expansion."),
    ("calliope-project/calliope", "track-1", "repo", "Calliope", "Calliope contributors (ETH Zurich origin)", "Multi-scale energy system modelling framework."),
    ("oemof/oemof-solph", "track-1", "repo", "oemof.solph", "oemof community", "Open energy system model generator for dispatch and investment."),
    ("OSeMOSYS/OSeMOSYS", "track-1", "repo", "OSeMOSYS", "OSeMOSYS community", "Open source energy modelling system for long-term planning."),
    ("switch-model/switch", "track-1", "repo", "SWITCH", "SWITCH contributors (University of Hawaii / Berkeley)", "Power system planning model for high-renewable grids."),
    ("TemoaProject/temoa", "track-1", "repo", "TEMOA", "North Carolina State University", "Tools for Energy Model Optimization and Analysis."),
    ("PyPSA/pypsa-eur", "track-1", "repo", "PyPSA-Eur", "PyPSA-Eur contributors", "Open optimization model of the European transmission system."),
    ("PyPSA/atlite", "track-3", "repo", "atlite", "PyPSA / atlite contributors", "Renewable potential and time-series conversion from weather data."),
    ("gridstatus/gridstatus", "track-3", "repo", "gridstatus", "Grid Status", "Python client for ISO market and grid data."),
    ("powsybl/pypowsybl", "track-3", "repo", "pypowsybl", "PowSyBl / LF Energy", "Python bindings for PowSyBl transmission simulation."),
    ("PowerGridModel/power-grid-model", "track-3", "repo", "Power Grid Model", "Alliander / LF Energy", "High-performance distribution power-flow library."),
    ("energnn/energnn", "track-1", "repo", "EnerGNN", "LF Energy EnerGNN", "Graph neural network library for amortized grid optimization."),
    ("google/or-tools", "track-1", "repo", "OR-Tools", "Google", "Operations research solvers used for UC and dispatch prototypes."),
    ("jump-dev/JuMP.jl", "track-1", "repo", "JuMP", "JuMP contributors", "Algebraic modeling language used by PowerModels and UnitCommitment."),
    ("ERGO-Code/HiGHS", "track-1", "repo", "HiGHS", "HiGHS / University of Edinburgh", "Open-source LP/MIP solver used as a hackathon baseline."),
    ("coin-or/Ipopt", "track-1", "repo", "Ipopt", "COIN-OR / Andreas Wachter and Carl Laird", "Interior-point NLP solver used for AC-OPF."),
    ("cvxpy/cvxpy", "track-1", "repo", "CVXPY", "Steven Diamond, Stephen Boyd and CVXPY contributors", "Python convex optimization modeling language."),
    ("Pyomo/pyomo", "track-1", "repo", "Pyomo", "Pyomo / Sandia and community", "Python optimization modeling language used by Egret and Prescient."),
    ("lanl-ansi/PowerModels.jl", "track-1", "repo", "PowerModels.jl", "LANL ANSI (Carleton Coffrin et al.)", "Julia OPF formulations, relaxations, and benchmarks."),
    ("ANL-CEEESA/UnitCommitment.jl", "track-1", "repo", "UnitCommitment.jl", "Argonne CEEESA (Alinson Santos Xavier et al.)", "Security-constrained unit commitment solver and benchmark runner."),
    ("Sienna-Platform/PowerSimulations.jl", "track-1", "repo", "PowerSimulations.jl", "NREL Sienna", "Production-cost, UC, and economic-dispatch modeling in Julia."),
    ("GenXProject/GenX.jl", "track-1", "repo", "GenX", "MIT Energy Initiative and Princeton ZERO Lab", "Electricity resource planning and capacity expansion model."),
    ("e2nIEE/pandapower", "track-1", "repo", "pandapower", "University of Kassel e2n and Fraunhofer IEE", "Python power-flow, OPF, and short-circuit analysis."),
    ("MATPOWER/matpower", "track-1", "repo", "MATPOWER", "Ray Zimmerman et al.", "MATLAB power-flow and OPF package and case format used by PGLib."),
    ("power-grid-lib/pglib-opf", "track-1", "dataset", "PGLib-OPF", "IEEE PES Task Force on Benchmarks for Validation of Emerging Power System Algorithms", "Standard public AC-OPF test cases in MATPOWER format."),
    ("power-grid-lib/pglib-uc", "track-1", "dataset", "PGLib-UC", "IEEE PES PGLib", "Standard public unit-commitment benchmark instances."),
    ("GridMod/RTS-GMLC", "track-3", "dataset", "RTS-GMLC", "NREL and Grid Modernization Lab Consortium", "Reliability Test System of the Grid Modernization Lab Consortium."),
    ("e2nIEE/simbench", "track-3", "dataset", "SimBench", "SimBench project (German universities and partners)", "Benchmark distribution and transmission grids with time series."),
    ("google-deepmind/graphcast", "open-models", "repo", "GraphCast", "Google DeepMind", "Open weather foundation model useful as a covariate source for renewable forecasts."),
    ("microsoft/aurora", "open-models", "repo", "Aurora", "Microsoft Research", "Foundation model of the Earth system for weather and air quality."),
    ("NVIDIA/earth2studio", "open-models", "repo", "Earth2Studio", "NVIDIA", "Inference toolkit for open weather AI models."),
    ("open-meteo/open-meteo", "track-3", "repo", "Open-Meteo", "Open-Meteo", "Open weather API used as covariates for load and renewable forecasts."),
    ("facebookresearch/xformers", "track-2", "repo", "xFormers", "Meta", "Memory-efficient attention operators."),
    ("deepspeedai/DeepSpeed", "track-2", "repo", "DeepSpeed", "Microsoft", "Training and inference optimization library (ZeRO, quantization)."),
    ("huggingface/transformers", "track-2", "repo", "Transformers", "Hugging Face", "Model library used to load open LLMs and energy-score models."),
    ("QwenLM/Qwen2.5", "track-2", "repo", "Qwen2.5", "Alibaba Qwen team", "Open LLM family commonly used as an efficient local baseline."),
    ("QwenLM/Qwen3", "track-2", "repo", "Qwen3", "Alibaba Qwen team", "Open LLM family with dense and MoE variants for local inference."),
    ("google-deepmind/gemma", "track-2", "repo", "Gemma", "Google DeepMind", "Open lightweight LLM family for on-device and laptop inference."),
    ("microsoft/Phi-3CookBook", "track-2", "repo", "Phi-3 Cookbook", "Microsoft", "Recipes for running Phi small language models locally."),
    ("ggerganov/llama.cpp", "track-2", "repo", "llama.cpp (legacy path)", "Georgi Gerganov", "Legacy GitHub path; current home is ggml-org/llama.cpp."),
    ("ml-energy/zeus", "track-2", "repo", "Zeus", "ML.ENERGY", "Energy measurement library."),
    ("huggingface/text-generation-inference", "track-2", "repo", "TGI", "Hugging Face", "LLM serving."),
    ("thuml/Autoformer", "open-models", "repo", "Autoformer", "THUML", "Decomposition transformer for long-term series forecasting."),
    ("thuml/iTransformer", "open-models", "repo", "iTransformer", "THUML", "Inverted transformer for multivariate time series."),
    ("KimMeen/Time-LLM", "open-models", "repo", "Time-LLM", "Ming Jin et al.", "Reprograms an LLM for time-series forecasting."),
    ("yuqinie98/PatchTST", "open-models", "repo", "PatchTST", "Yuqi Nie et al.", "Patch time-series transformer baseline."),
    ("cure-lab/LTSF-Linear", "open-models", "repo", "LTSF-Linear", "Ailing Zeng et al.", "Simple linear baselines that remain strong on long-term forecasting."),
    ("ServiceNow/context-is-key", "open-models", "repo", "Context is Key", "ServiceNow Research", "Benchmark for context-aware time-series forecasting."),
    ("SalesforceAIResearch/gift-eval", "open-models", "repo", "GIFT-Eval", "Salesforce AI Research", "General time-series forecasting model evaluation benchmark."),
    ("autogluon/fev", "open-models", "repo", "fev", "AutoGluon", "Forecasting evaluation library used with Chronos."),
    ("amazon-science/chronos-forecasting", "open-models", "repo", "Chronos forecasting", "Amazon Science", "Chronos training and inference code."),
    ("ibm-granite/granite-tsfm", "open-models", "repo", "Granite TSFM", "IBM Research", "TinyTimeMixer and related IBM time-series foundation models."),
    ("datadog/toto", "open-models", "repo", "Toto", "Datadog", "Open time-series foundation model for observability and energy-like series."),
    ("NX-AI/tirex", "open-models", "repo", "TiRex", "NXAI", "xLSTM-based time-series foundation model."),
    ("thuml/Sundial", "open-models", "repo", "Sundial", "THUML", "Generative time-series foundation model."),
    ("google-research/timesfm", "open-models", "repo", "TimesFM code", "Google Research", "TimesFM training and inference code."),
    ("gridfm/gridfm", "open-models", "repo", "GridFM org landing", "LF Energy OpenGridFM", "Organization landing for OpenGridFM repositories."),
    ("aistairc/rnnalayzer", "track-2", "repo", "skip-placeholder", "n/a", "placeholder"),
]

# Non-GitHub extras: url, track, category, name, author, license, description
WEB = [
    ("https://power-grid-lib.github.io/", "track-1", "dataset", "PGLib", "IEEE PES Task Force", "CC-BY", "Home of PGLib-OPF and PGLib-UC benchmark libraries."),
    ("https://github.com/power-grid-lib/pglib-opf", "track-1", "dataset", "PGLib-OPF GitHub", "IEEE PES PGLib", "CC-BY", "MATPOWER-format AC-OPF cases used as the standard public OPF benchmark."),
    ("https://data.openei.org/submissions/5997", "track-1", "dataset", "ARPA-E GO Competition Challenge 3", "ARPA-E, PNNL, ASU", "open", "Downloadable multi-period SCUC/OPF benchmark dataset on OEDI."),
    ("https://gocompetition.energy.gov/", "track-1", "community", "ARPA-E GO Competition", "ARPA-E", "", "DOE competition for power-system optimization solvers."),
    ("https://huggingface.co/datasets/aigrids/OPFData", "open-models", "dataset", "OPFData on Hugging Face", "Google DeepMind / AI.grids", "", "Ready-to-load AC-OPF dataset with topological perturbations."),
    ("https://huggingface.co/datasets/microsoft/GridSFM_US_power_grid", "open-models", "dataset", "GridSFM US power grid dataset", "Microsoft Research", "MIT", "Training scenarios released with GridSFM."),
    ("https://huggingface.co/PGLearn", "open-models", "dataset", "PGLearn datasets", "PGLearn authors", "", "Standardized OPF datasets for ML surrogates."),
    ("https://huggingface.co/gridfm", "open-models", "model", "GridFM Hugging Face org", "LF Energy OpenGridFM", "", "Downloadable GridFM checkpoints and datasets."),
    ("https://huggingface.co/microsoft/GridSFM_Open", "open-models", "model", "GridSFM_Open", "Microsoft Research", "MIT", "Open graph foundation model for AC-OPF operating-point prediction."),
    ("https://huggingface.co/amazon/chronos-2", "open-models", "model", "Chronos-2", "Amazon", "Apache-2.0", "Current Chronos time-series foundation model, strong zero-shot load forecasts."),
    ("https://huggingface.co/amazon/chronos-bolt-base", "open-models", "model", "Chronos-Bolt Base", "Amazon", "Apache-2.0", "Faster Chronos variant for operational forecasting."),
    ("https://huggingface.co/google/timesfm-2.5-200m-pytorch", "open-models", "model", "TimesFM 2.5 200M", "Google Research", "Apache-2.0", "Decoder-only time-series foundation model."),
    ("https://huggingface.co/google/timesfm-3.0-pytorch", "open-models", "model", "TimesFM 3.0", "Google Research", "", "Latest TimesFM checkpoint on Hugging Face."),
    ("https://huggingface.co/Salesforce/moirai-2.0-R-small", "open-models", "model", "Moirai 2.0 R small", "Salesforce AI Research", "CC-BY-NC-4.0", "Any-variate time-series foundation model. Non-commercial license."),
    ("https://huggingface.co/ibm-granite/granite-timeseries-ttm-r2", "open-models", "model", "Granite TinyTimeMixer r2", "IBM Research", "Apache-2.0", "Tiny time-series mixer, cheap enough for laptop load forecasting."),
    ("https://huggingface.co/ibm-granite/granite-timeseries-flowstate-r1", "open-models", "model", "Granite FlowState r1", "IBM Research", "Apache-2.0", "IBM time-series foundation model with state-space structure."),
    ("https://huggingface.co/time-series-foundation-models/Lag-Llama", "open-models", "model", "Lag-Llama", "Lag-Llama authors", "Apache-2.0", "Probabilistic univariate time-series foundation model."),
    ("https://huggingface.co/Datadog/Toto-Open-Base-1.0", "open-models", "model", "Toto Open Base 1.0", "Datadog", "Apache-2.0", "Open Toto time-series foundation model."),
    ("https://huggingface.co/NX-AI/TiRex", "open-models", "model", "TiRex", "NXAI", "", "xLSTM time-series foundation model."),
    ("https://huggingface.co/Qwen/Qwen2.5-7B-Instruct", "track-2", "model", "Qwen2.5-7B-Instruct", "Alibaba Qwen", "Apache-2.0", "Open 7B instruct model used as a local efficiency baseline."),
    ("https://huggingface.co/Qwen/Qwen3-8B", "track-2", "model", "Qwen3-8B", "Alibaba Qwen", "Apache-2.0", "Open 8B model for laptop and GPU energy tests."),
    ("https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct", "track-2", "model", "Llama 3.2 3B Instruct", "Meta", "Llama 3.2", "Small open-weight instruct model for on-device IPJ tests."),
    ("https://huggingface.co/microsoft/Phi-3-mini-4k-instruct", "track-2", "model", "Phi-3 Mini 4K Instruct", "Microsoft", "MIT", "Small language model designed for efficient local inference."),
    ("https://huggingface.co/google/gemma-2-2b-it", "track-2", "model", "Gemma 2 2B IT", "Google", "Gemma", "Compact open model for laptop inference."),
    ("https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct", "track-2", "model", "SmolLM2 1.7B Instruct", "Hugging Face", "Apache-2.0", "Small fully open model for energy-constrained inference."),
    ("https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0", "track-2", "model", "TinyLlama 1.1B Chat", "TinyLlama", "Apache-2.0", "1.1B chat model useful as a draft model in speculative decoding."),
    ("https://huggingface.co/microsoft/bitnet-b1.58-2B-4T", "track-2", "model", "BitNet b1.58 2B 4T", "Microsoft Research", "MIT", "1.58-bit open LLM aimed at low-energy inference."),
    ("https://hazyresearch.stanford.edu/intelligence-per-watt/", "track-2", "repo", "Intelligence per Watt project site", "Stanford Hazy Research and Scaling Intelligence Lab", "", "Defines IPJ and IPW and documents the measurement setup."),
    ("https://ml.energy/leaderboard/", "track-2", "community", "ML.ENERGY Leaderboard", "ML.ENERGY Initiative", "", "Public leaderboard of joules per token and latency for open LLMs."),
    ("https://ml.energy/zeus/getting_started/", "track-2", "repo", "Zeus getting started", "ML.ENERGY", "", "Tutorial for GPU and Apple Silicon energy profiling."),
    ("https://huggingface.co/blog/sasha/ai-energy-score-v2", "track-2", "paper", "AI Energy Score v2", "Sasha Luccioni, Hugging Face", "", "Methodology for Wh per 1,000 queries, including reasoning models."),
    ("https://hanlab.mit.edu/courses/2026-fall-65940", "track-2", "community", "MIT 6.5940 TinyML and Efficient AI", "Song Han, MIT HAN Lab", "", "Open course on quantization, pruning, and efficient LLM serving."),
    ("https://see.stanford.edu/Course/EE364A/", "track-1", "community", "Stanford EE364A Convex Optimization", "Stephen Boyd, Stanford", "", "Foundational convex optimization course used for OPF formulations."),
    ("https://grid2op.readthedocs.io/en/latest/quickstart.html", "track-3", "repo", "Grid2Op quickstart", "RTE / Grid2Op", "MPL-2.0", "Install guide and environment API for Grid2Op."),
    ("https://l2rpn.chalearn.org/", "track-3", "community", "L2RPN", "RTE and ChaLearn", "", "Learning to Run a Power Network competition series."),
    ("https://ai4realnet.eu/ai-competitions/", "track-3", "community", "AI4REALNET competitions", "AI4REALNET, RTE, TenneT", "", "L2RPN 2026 Sim2Real challenge page."),
    ("https://www.citylearn.net/", "track-3", "community", "CityLearn", "CityLearn community", "MIT", "Docs and challenges for building flexibility RL."),
    ("https://community.climatechange.ai/c/power-and-energy-systems/power-systems-working-group", "track-3", "community", "Climate Change AI Power Systems Working Group", "Climate Change AI", "", "Workshops and community for ML on power systems."),
    ("https://forum.openmod.org/", "track-1", "community", "Open Energy Modelling Initiative forum", "openmod", "", "Forum of the open energy modelling community."),
    ("https://wiki.openmod-initiative.org/wiki/Open_Models", "track-1", "community", "openmod Open Models wiki", "openmod", "", "Catalog of open energy system models."),
    ("https://lfenergy.org/projects/", "track-3", "community", "LF Energy projects", "LF Energy", "", "Linux Foundation Energy open-source project directory."),
    ("https://lists.lfenergy.org/g/grid2op-discussion", "track-3", "community", "Grid2Op discussion list", "LF Energy / RTE", "", "Mailing list for Grid2Op maintainers and L2RPN competitors."),
    ("https://pypsa.org/events", "track-1", "community", "PyPSA community events", "PyPSA", "", "Workshops and community meetings for open grid modeling."),
    ("https://www.tapestryenergy.com/en", "track-3", "community", "Tapestry", "Google X", "", "Industry AI platform for grid planning and operations."),
    ("https://bitsandwatts.stanford.edu/", "track-3", "community", "Stanford Bits and Watts", "Stanford", "", "Stanford grid and AI initiative."),
    ("https://www.mitenergyhack.org/", "track-3", "community", "MIT Energy and Climate Hack", "MIT", "", "Annual MIT energy hackathon."),
    ("https://gridfm.org/", "open-models", "community", "GridFM", "LF Energy OpenGridFM", "", "Open collaboration on foundation models for power grids."),
    ("https://cresym.eu/ai-grids/", "open-models", "community", "AI.grids", "CRESYM / AI.grids", "", "European initiative for open AI models for electricity grids."),
    ("https://poweragent.seas.harvard.edu/", "track-1", "community", "PowerAgent", "Harvard SEAS", "", "Open community for LLM agents on power-system analysis."),
    ("https://www.nrel.gov/grid/pglib.html", "track-1", "dataset", "NREL PGLib note", "NREL", "", "NREL pointer to power grid library resources."),
    ("https://www.energy.gov/oe/articles/arpa-e-grid-optimization-go-competition", "track-1", "community", "ARPA-E GO Competition overview", "US DOE ARPA-E", "", "Official overview of the GO Competition."),
    ("https://openstef.github.io/openstef/", "track-3", "repo", "OpenSTEF docs", "Alliander / LF Energy", "", "Documentation for the OpenSTEF forecasting stack."),
    ("https://www.gridstatus.io/", "track-3", "dataset", "Grid Status", "Grid Status", "", "Live and historical ISO data used for forecasting and dispatch demos."),
    ("https://www.eia.gov/electricity/gridmonitor/", "track-3", "dataset", "EIA-930 Grid Monitor", "US EIA", "public domain", "Hourly demand, forecast, and generation by US balancing authority."),
    ("https://open-meteo.com/", "track-3", "dataset", "Open-Meteo", "Open-Meteo", "CC-BY", "Open weather forecasts used as model covariates."),
    ("https://nsrdb.nrel.gov/", "track-3", "dataset", "NSRDB", "NREL", "", "National Solar Radiation Database."),
    ("https://www.nrel.gov/grid/wind-toolkit.html", "track-3", "dataset", "WIND Toolkit", "NREL", "", "Meteorological and wind power dataset for the continental US."),
    ("https://traces.cs.umass.edu/docs/traces/smartstar/", "track-3", "dataset", "UMass Smart* traces", "UMass", "", "Home energy traces used in NILM and flexibility research."),
    ("https://www.pecanstreet.org/dataport/", "track-3", "dataset", "Pecan Street Dataport", "Pecan Street", "", "Circuit-level residential energy data. Registration required."),
    ("https://data.nrel.gov/submissions/81", "track-3", "dataset", "SMART-DS", "NREL", "", "Synthetic models for advanced realistic testing of distribution systems."),
    ("https://github.com/GRIDAPPSD/Powergrid-Models", "track-3", "dataset", "GridAPPS-D Powergrid Models", "PNNL", "", "CIM distribution models used by GridAPPS-D."),
    ("https://electricitymaps.com/", "track-2", "dataset", "Electricity Maps", "Electricity Maps", "", "Grid carbon-intensity data for carbon-aware compute."),
    ("https://mlcommons.org/benchmarks/inference-datacenter/", "track-2", "community", "MLPerf Inference", "MLCommons", "", "Industry inference benchmark with optional power measurements."),
    ("https://mlcommons.org/working-groups/benchmarks/power/", "track-2", "community", "MLCommons Power working group", "MLCommons", "", "Standard power measurement methodology for MLPerf."),
    ("https://www.top500.org/lists/green500/", "track-2", "community", "Green500", "TOP500 / Green500", "", "Energy-efficiency ranking of supercomputers."),
    ("https://ml.energy/", "track-2", "community", "ML.ENERGY", "University of Michigan and collaborators", "", "Research initiative on measuring and optimizing ML energy."),
    ("https://codecarbon.io/", "track-2", "community", "CodeCarbon", "CodeCarbon / ML CO2", "MIT", "Project site for CodeCarbon."),
    ("https://sci.greensoftware.foundation/", "track-2", "community", "Software Carbon Intensity", "Green Software Foundation", "", "SCI specification for software carbon intensity."),
    ("https://www.opencompute.org/", "track-2", "community", "Open Compute Project", "OCP", "", "Open data-center hardware designs affecting facility energy."),
    ("https://energyplus.net/", "track-2", "repo", "EnergyPlus", "US DOE / NREL and partners", "", "Whole-building energy simulator used for cooling and load studies."),
    ("https://www.osti.gov/biblio/1784302", "track-1", "paper", "PGLib-OPF report", "IEEE PES Task Force / Stephen Elbert et al.", "", "Documentation of the PGLib-OPF benchmark library."),
]

PAPERS = [
    ("2506.12495", "track-1", "Automated Heuristic Design for Unit Commitment Using Large Language Models", "Junjin Lv, Chenggang Cui, Shaodi Zhang, Hui Chen, Chunyang Gong, Jiaming Liu", 2025, "FunSearch-style LLM program search for unit commitment."),
    ("2604.02788", "track-1", "Structure-Aware Commitment Reduction for Network-Constrained Unit Commitment with Solver-Preserving Feasibility", "Guangwen Wang, Jiaqi Wu, Yang Weng, Baosen Zhang", 2026, "LLM selects binaries to fix while a MILP solver preserves feasibility."),
    ("2609.39396", "track-1", "Learning to Fix: Optimisation-Aware Machine Learning for Accelerated Unit Commitment", "Benjamin Fritz, Andreas Makrides, Maryam Fetanat, Pierre Pinson et al.", 2026, "ML-accelerated unit commitment; EPRI AI-ccelerating UC 2025 winning approach."),
    ("2602.03070", "track-1", "ProOPF: Benchmarking and Improving LLMs for Professional-Grade Power Systems Optimization Modeling", "Chao Shen, Zihan Guo, Xu Wan et al.", 2026, "Benchmarks LLMs on professional OPF modeling and solver code generation."),
    ("2501.07639", "track-1", "PowerGraph-LLM: Novel Power Grid Graph Embedding and Optimization with Large Language Models", "Fabien Bernier, Jun Cao, Maxime Cordy et al.", 2025, "Combines grid graph embeddings with LLMs for power-system optimization."),
    ("2602.07275", "track-3", "Evolving LLM-Derived Control Policies for Residential EV Charging and Vehicle-to-Grid Energy Management", "Vishesh Purnananda, Benjamin John Wruck, Mingyu Guo et al.", 2026, "Evolved Python policies for EV charging and V2G in EV2Gym."),
    ("2609.04544", "track-1", "Integrating Agentic Artificial Intelligence with High-Performance Computing for Grid Planning", "Samim Konjicija, Slaven Peles et al.", 2026, "ORNL AgentiGrid: an LLM agent drives ExaGO ACOPF/SCOPF runs."),
    ("2605.31049", "track-1", "Learning to Solve and Optimize by Evolving Code", "Veronika Semmelrock, Benedetta Strizzolo, Francesco Zuccato et al.", 2026, "Evolved solvers for configuration and scheduling, relevant to grid heuristics."),
    ("2505.04354", "track-1", "Optimization Problem Solving Can Transition to Evolutionary Agentic Workflows", "Wenhao Li, Bo Jin, Mingyi Hong et al.", 2025, "Survey and framework for evolutionary LLM agents in mathematical optimization."),
    ("2506.13131", "track-1", "AlphaEvolve: A coding agent for scientific and algorithmic discovery", "Alexander Novikov, Ngan Vu, Marvin Eisenberger et al.", 2025, "DeepMind evolutionary coding agent; improved data-center scheduling and algorithms."),
    ("2411.12033", "track-1", "GO Competition Challenge 3: Problem, Solvers, and Solution Analysis", "Jesse T. Holzer, Stephen Elbert, Hans Mittelmann et al.", 2024, "Public analysis of ARPA-E GO Challenge 3 multi-period ACOPF."),
    ("2502.10557", "track-1", "Can Large Language Model Agents Balance Energy Systems?", "Xinxing Ren, Chun Sing Lai, Gareth Taylor, Zekun Guo", 2025, "LLM agent guiding stochastic unit commitment under wind uncertainty."),
    ("2603.23004", "track-1", "Can Large Language Models Reason and Optimize Under Constraints?", "Fabien Bernier, Salah Ghamizi, Pantelis Dogoulis et al.", 2026, "Tests whether LLMs can reason about OPF constraints."),
    ("2007.01002", "track-1", "DeepOPF: A Feasibility-Optimized Deep Neural Network Approach for AC Optimal Power Flow Problems", "Xiang Pan, Tianyu Zhao, Minghua Chen, Shengyu Zhang", 2020, "DNN surrogate for AC-OPF with power-flow reconstruction."),
    ("2104.12225", "track-1", "DC3: A learning method for optimization with hard constraints", "Priya L. Donti, David Rolnick, J. Zico Kolter", 2021, "Hard-constraint completion and correction for AC-OPF."),
    ("2505.22825", "track-1", "PGLearn: An Open-Source Learning Toolkit for Optimal Power Flow", "PGLearn authors", 2025, "Standardized OPF datasets and evaluation tools for ML surrogates."),
    ("2406.07234", "open-models", "OPFData: Large-scale datasets for AC optimal power flow with topological perturbations", "Sean Lovett, Miha Zgubic, Sofia Liguori et al.", 2024, "DeepMind AC-OPF dataset with N-1 topology changes."),
    ("2407.09434", "open-models", "Foundation Models for the Electric Power Grid", "Hendrik F. Hamann, Thomas Brunschwiler, Blazhe Gjorgiev et al.", 2024, "Roadmap for multi-modal grid foundation models."),
    ("2605.02133", "open-models", "LUMINA: A Grid Foundation Model for Benchmarking AC Optimal Power Flow Surrogate Learning", "Hongwei Jin, Keunju Song, Zeeshan Memon et al.", 2026, "Grid foundation model benchmark for AC-OPF surrogate learning."),
    ("2608.09921", "open-models", "GENCO: A Unified Neural Solver Embedded in a Development Framework for Steady-State Grid Analysis", "Alban Puech, Matteo Mazzonelli, Tamara R. Govindasamy et al.", 2026, "Neural solver and framework for steady-state grid analysis."),
    ("2511.07885", "track-2", "Intelligence per Watt: Measuring Intelligence Efficiency of Local AI", "Jon Saad-Falcon, Avanika Narayan, Azalia Mirhoseini, Christopher Re, John Hennessy et al.", 2025, "Defines IPW; local LMs and accelerators measured on 1M queries."),
    ("2611.03330", "track-2", "The SIMPLE Law for Energy Cost of LLM Inference", "Hiari Pizzini Cavagna, Andrea Proia, Daniele Cesarini et al.", 2026, "IPJ peaks at an intermediate reasoning budget."),
    ("2512.03024", "track-2", "TokenPowerBench: Benchmarking the Power Consumption of LLM Inference", "Chenxu Niu, Wei Zhang, Jie Li et al.", 2025, "Token-level power and energy benchmarking across models."),
    ("2505.06371", "track-2", "The ML.ENERGY Benchmark: Toward Automated Inference Energy Measurement and Optimization", "Jae-Won Chung, Jeff J. Ma, Ruofan Wu et al.", 2025, "Automated inference energy measurement and optimization."),
    ("2608.00008", "track-2", "Energy Efficiency of Locally Deployed LLMs: A Preliminary Quantitative GPU Power Benchmark", "Philipp M. Zahl, Elja Dalipaj, Anika Hennig et al.", 2026, "GPU power benchmark of local LLMs on consumer hardware."),
    ("2508.16712", "track-2", "Systematic Characterization of LLM Quantization: A Performance, Energy, and Quality Perspective", "Tianyao Shi, Yi Ding et al.", 2025, "Compares INT4/INT8/FP8 quantization on energy and accuracy."),
    ("2504.03360", "track-2", "Sustainable LLM Inference for Edge AI: Evaluating Quantized LLMs for Energy Efficiency, Output Quality, and Inference Latency", "Erik Johannes Husom, Arda Goknil, Merve Astekin et al.", 2025, "Quantized LLMs on edge hardware for energy, accuracy, and latency."),
    ("2306.00978", "track-2", "AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration", "Ji Lin, Jiaming Tang, Haotian Tang, Shang Yang, Song Han et al.", 2023, "4-bit weight quantization that protects salient channels."),
    ("2211.10438", "track-2", "SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models", "Guangxuan Xiao, Ji Lin, Mickael Seznec, Hao Wu, Julien Demouth, Song Han", 2022, "W8A8 quantization by migrating quantization difficulty from activations to weights."),
    ("2210.17323", "track-2", "GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers", "Elias Frantar, Saleh Ashkboos, Torsten Hoefler, Dan Alistarh", 2022, "One-shot GPTQ weight quantization."),
    ("2305.14314", "track-2", "QLoRA: Efficient Finetuning of Quantized LLMs", "Tim Dettmers, Artidoro Pagnoni, Ari Holtzman, Luke Zettlemoyer", 2023, "4-bit fine-tuning that cuts training memory and energy."),
    ("2208.07339", "track-2", "LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale", "Tim Dettmers, Mike Lewis, Younes Belkada, Luke Zettlemoyer", 2022, "Outlier-aware 8-bit inference."),
    ("2205.14135", "track-2", "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness", "Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra, Christopher Re", 2022, "Attention kernel that reduces HBM traffic."),
    ("2309.06180", "track-2", "Efficient Memory Management for Large Language Model Serving with PagedAttention", "Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al.", 2023, "vLLM PagedAttention for high-throughput serving."),
    ("2306.11695", "track-2", "A Simple and Effective Pruning Approach for Large Language Models", "Mingjie Sun, Zhuang Liu, Anna Bair, J. Zico Kolter", 2023, "Wanda pruning by weights and activations."),
    ("2611.20985", "track-3", "A Rollout-Based Approach to Real-Time Topology and Dispatch Control in the AI4RealNet L2RPN Challenge", "David Krame Kadurha, Robbert van der Burg, Alessandro Zocca et al.", 2026, "VU Amsterdam rollout agent; 189 of 208 final-test scenarios."),
    ("2608.14114", "track-3", "Learning to Run Power Networks: Effective AlphaZero-inspired Topological Control", "Lukas Zetto, Benjamin Schafer, Qiong Huang et al.", 2026, "MCTS plus AlphaZero topology control on Grid2Op."),
    ("2503.23101", "track-3", "RL2Grid: Benchmarking Reinforcement Learning in Power Grid Operations", "Enrico Marchesini, Benjamin Donnot, Constance Crozier et al.", 2025, "Standard RL benchmark on Grid2Op; pure RL still struggles on bus118."),
    ("2411.11180", "track-3", "Robust Defense Against Extreme Grid Events Using Dual-Policy Reinforcement Learning Agents", "Benjamin M. Peter, Mert Korkali", 2024, "Dual-policy RL defending against cascading line failures."),
    ("2304.00765", "track-3", "Managing power grids through topology actions: A comparative study between advanced rule-based and reinforcement learning agents", "Malte Lehna, Jan Viebahn, Christoph Scholz et al.", 2023, "Rule-based versus RL topology agents on Grid2Op."),
    ("2302.07654", "track-3", "Reinforcement Learning Based Power Grid Day-Ahead Planning and AI-Assisted Control", "Anton R. Fuxjager, Kristian Kozak, Matthias Dorfer et al.", 2023, "Bridges day-ahead scheduling with real-time Grid2Op control."),
    ("2211.05612", "track-3", "Power Grid Congestion Management via Topology Optimization with AlphaZero", "Matthias Dorfer, Anton R. Fuxjager, Kristian Kozak, Patrick Blies, Marcel Wasserer", 2022, "L2RPN WCCI 2022 winning AlphaZero topology agent."),
    ("2403.07815", "open-models", "Chronos: Learning the Language of Time Series", "Abdul Fatir Ansari, Lorenzo Stella, Caner Turkmen et al.", 2024, "Tokenized probabilistic time-series foundation model."),
    ("2310.10688", "open-models", "A decoder-only foundation model for time-series forecasting", "Abhimanyu Das, Weihao Kong, Rajat Sen, Yichen Zhou", 2023, "TimesFM decoder-only time-series foundation model."),
    ("2402.02592", "open-models", "Unified Training of Universal Time Series Forecasting Transformers", "Gerald Woo, Chenghao Liu, Akshat Kumar et al.", 2024, "Moirai universal time-series transformer."),
    ("2409.16040", "open-models", "Time-MoE: Billion-Scale Time Series Foundation Models with Mixture of Experts", "Xiaoming Shi, Shiyu Wang, Yuqi Nie et al.", 2024, "Sparse MoE time-series foundation model."),
    ("2604.22077", "open-models", "Empirical Assessment of Time-Series Foundation Models For Power System Forecasting Applications", "Muhy Eddin Za'ter, Bri-Mathias Hodge et al.", 2026, "Benchmarks Chronos, TimesFM, and Moirai on power-system forecasts."),
    ("2410.09487", "open-models", "Benchmarking Time Series Foundation Models for Short-Term Household Electricity Load Forecasting", "Marcel Meyer, David Zapata, Sascha Kaltenpoth et al.", 2024, "Zero-shot versus fine-tuned TSFMs on smart-meter load."),
    ("2602.10848", "open-models", "Time Series Foundation Models for Energy Load Forecasting on Consumer Hardware", "Luigi Simeone", 2026, "Zero-shot TSFM load forecasting on consumer hardware using ERCOT data."),
    ("2610.07232", "open-models", "Benchmarking Time Series Foundation Models for Load Forecasting Under Covariate Uncertainty", "Tomas Kaljevic, Ivan Arzola, Yu Zhang et al.", 2026, "Covariate-informed TSFMs for short-term load forecasting."),
    ("2307.00142", "open-models", "BuildingsBench: A Large-Scale Dataset of 900K Buildings and Benchmark for Short-Term Load Forecasting", "Patrick Emami, Abhijeet Sahu, Peter Graf", 2023, "NREL building load forecasting benchmark and corpus."),
    ("2307.07191", "track-3", "Bridging AI and Energy Forecasting: An Autonomous Workflow with Customized Toolkit and Benchmark", "Zhixian Wang, Leandro Von Krannichfeldt, Qingsong Wen et al.", 2023, "Electrical load forecasting benchmarks and toolkit."),
    ("2310.01728", "open-models", "Time-LLM: Time Series Forecasting by Reprogramming Large Language Models", "Ming Jin, Shiyu Wang, Lintao Ma et al.", 2023, "Reprograms a frozen LLM for time-series forecasting."),
    ("2211.14730", "open-models", "A Time Series is Worth 64 Words: Long-term Forecasting with Transformers", "Yuqi Nie, Nam H. Nguyen, Phanwadee Sinthong, Jayant Kalagnanam", 2022, "PatchTST forecasting baseline."),
    ("2205.13504", "open-models", "Are Transformers Effective for Time Series Forecasting?", "Ailing Zeng, Muxi Chen, Lei Zhang, Qiang Xu", 2022, "Linear LTSF baselines that remain competitive."),
]

PEOPLE = [
    ("Junjin Lv, Chenggang Cui et al.", "Shanghai University of Electric Power", "FunSearch for unit commitment", "https://arxiv.org/abs/2506.12495", "track-1"),
    ("Haiwang Zhong, Chongqing Kang et al.", "Tsinghua University", "LLM algorithm evolution for UC model reduction", "https://doi.org/10.1016/j.apenergy.2026.128745", "track-1"),
    ("Guangwen Wang, Yang Weng, Baosen Zhang", "US academia", "LLM-guided variable fixing for UC", "https://arxiv.org/abs/2604.02788", "track-1"),
    ("Benjamin Fritz, Pierre Pinson et al.", "Imperial College London", "ML-accelerated UC (EPRI winner)", "https://arxiv.org/abs/2609.39396", "track-1"),
    ("Pascal Van Hentenryck", "Georgia Tech AI4OPT", "AI plus optimization for power grids", "https://sites.gatech.edu/pascal-van-hentenryck/energy/", "track-1"),
    ("Priya Donti", "MIT MOSSLab", "DC3, learning-to-optimize OPF, Climate Change AI", "https://www.eecs.mit.edu/people/priya-donti/", "track-1"),
    ("Andy Sun", "MIT Sloan", "Unit commitment and electricity markets", "https://mitsloan.mit.edu/faculty/directory/andy-sun", "track-1"),
    ("Stephen Boyd", "Stanford", "Convex optimization, CVXPY, EE364A", "https://web.stanford.edu/~boyd/", "track-1"),
    ("Alinson Santos Xavier", "Argonne National Laboratory", "UnitCommitment.jl maintainer", "https://www.anl.gov/profile/alinson-santos-xavier", "track-1"),
    ("Carleton Coffrin", "Los Alamos National Laboratory", "PowerModels.jl, PGLib, ac-opf-bounds", "https://github.com/ccoffrin", "track-1"),
    ("Jesse Holzer, Stephen Elbert", "PNNL", "ARPA-E GO Competition Challenge 3", "https://arxiv.org/abs/2411.12033", "track-1"),
    ("Slaven Peles", "Oak Ridge National Laboratory", "ExaGO, AgentiGrid", "https://arxiv.org/abs/2609.04544", "track-1"),
    ("Dharik Mallapragada", "NYU Tandon", "Energy system optimization, GenX", "https://engineering.nyu.edu/faculty/dharik-mallapragada", "track-1"),
    ("Line Roald", "University of Wisconsin-Madison", "Power system optimization under uncertainty", "https://engineering.wisc.edu/directory/profile/line-roald/", "track-1"),
    ("Gabriela Hug", "ETH Zurich", "Power Systems Laboratory", "https://ee.ethz.ch/the-department/faculty/professors/person-detail.hug.html", "track-1"),
    ("DeepMind AlphaEvolve Team", "Google DeepMind", "AlphaEvolve, FunSearch", "https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/", "track-1"),
    ("Sakana AI", "Sakana AI", "ShinkaEvolve", "https://github.com/SakanaAI/ShinkaEvolve", "track-1"),
    ("Tom Brown", "TU Berlin / PyPSA", "PyPSA open grid modeling", "https://pypsa.org/", "track-1"),
    ("Ray D. Zimmerman", "MATPOWER", "MATPOWER and PGLib case format", "https://matpower.org/", "track-1"),
    ("Le Xie", "Harvard PowerAgent", "LLM agents for power systems", "https://poweragent.seas.harvard.edu/", "track-1"),
    ("Jon Saad-Falcon, Avanika Narayan", "Stanford", "Lead authors of Intelligence per Watt", "https://hazyresearch.stanford.edu/intelligence-per-watt/", "track-2"),
    ("Azalia Mirhoseini, Christopher Re", "Stanford Scaling Intelligence / Hazy Research", "Senior authors of IPW", "https://scalingintelligence.stanford.edu/", "track-2"),
    ("John Hennessy", "Stanford", "Co-author of Intelligence per Watt", "https://arxiv.org/abs/2511.07885", "track-2"),
    ("Song Han", "MIT HAN Lab", "AWQ, SmoothQuant, TinyChat, MIT 6.5940", "https://hanlab.mit.edu/", "track-2"),
    ("Vivienne Sze", "MIT EEMS", "Energy-efficient AI hardware", "https://eems.mit.edu/principal-investigator-vivienne-sze/", "track-2"),
    ("Jae-Won Chung, Mosharaf Chowdhury", "University of Michigan", "ML.ENERGY, Zeus, OpenG2G", "https://ml.energy/", "track-2"),
    ("Adam Belay", "MIT CSAIL", "ML.ENERGY collaborator", "https://ml.energy/", "track-2"),
    ("Sasha Luccioni", "Hugging Face", "AI Energy Score, CodeCarbon", "https://huggingface.co/blog/sasha/ai-energy-score-v2", "track-2"),
    ("Tri Dao", "Princeton / Together AI", "FlashAttention", "https://tridao.me/", "track-2"),
    ("Tim Dettmers", "University of Washington / bitsandbytes", "LLM.int8, QLoRA, bitsandbytes", "https://timdettmers.com/", "track-2"),
    ("Yousef Abdelaziz, Guang An Ooi, Charalambos Konstantinou", "KAUST ANGLE Lab", "GridSentinel, L2RPN 2026 winner", "https://cemse.kaust.edu.sa/articles/2026/11/29/double-success-kaust-angle-lab", "track-3"),
    ("Antoine Marot, Benjamin Donnot", "RTE", "Creators of L2RPN and Grid2Op", "https://github.com/Grid2op/grid2op", "track-3"),
    ("David Krame Kadurha, Alessandro Zocca, Sandjai Bhulai", "VU Amsterdam", "Rollout agent, 189/208 scenarios", "https://arxiv.org/abs/2611.20985", "track-3"),
    ("Adrian Maldonado, Mohammad Ramadan, Mihai Anitescu", "Argonne National Laboratory", "SAGE x ANL, 3rd in L2RPN 2026", "https://www.anl.gov/mcs/article/argonneled-sage-anl-team-takes-third-place-in-international-gridcontrol-competition", "track-3"),
    ("Ming Jin, Ahmad Al-Tawaha", "Virginia Tech", "SAGE lab, L2RPN 2026", "https://www.anl.gov/mcs/article/argonneled-sage-anl-team-takes-third-place-in-international-gridcontrol-competition", "track-3"),
    ("Enrico Marchesini, Cathy Wu", "MIT", "RL2Grid benchmark authors", "https://arxiv.org/abs/2503.23101", "track-3"),
    ("Liang Min, Ram Rajagopal", "Stanford Bits and Watts", "Grid plus AI initiative", "https://bitsandwatts.stanford.edu/", "track-3"),
    ("Steven Low, Adam Wierman", "Caltech", "Power network optimization and sustainable AI", "https://directory.caltech.edu/personnel/slow", "track-3"),
    ("Matthias Dorfer et al. (enliteAI)", "enliteAI", "AlphaZero topology agent, WCCI 2022 winner", "https://github.com/enlite-ai/maze-l2rpn-2022-submission", "track-3"),
    ("Malte Lehna", "Fraunhofer IEE / Univ. Kassel", "CurriculumAgent", "https://github.com/FraunhoferIEE/curriculumagent", "track-3"),
    ("TenneT", "TenneT", "L2RPN 2026 co-organizer", "https://ai4realnet.eu/ai-competitions/", "track-3"),
    ("Jose R. Vazquez-Canteli, Jan Drgona, Zoltan Nagy", "CityLearn", "CityLearn demand-response environment", "https://www.citylearn.net/", "track-3"),
    ("Abdul Fatir Ansari et al.", "Amazon Science", "Chronos time-series foundation models", "https://github.com/amazon-science/chronos-forecasting", "open-models"),
    ("Abhimanyu Das et al.", "Google Research", "TimesFM", "https://github.com/google-research/timesfm", "open-models"),
    ("Gerald Woo et al.", "Salesforce AI Research", "Moirai / Uni2TS", "https://github.com/SalesforceAIResearch/uni2ts", "open-models"),
    ("Hendrik Hamann et al.", "IBM Research", "Foundation Models for the Electric Power Grid, GridFM", "https://arxiv.org/abs/2407.09434", "open-models"),
    ("Sean Lovett et al.", "Google DeepMind", "OPFData", "https://arxiv.org/abs/2406.07234", "open-models"),
    ("Patrick Emami et al.", "NREL", "BuildingsBench", "https://github.com/NREL/BuildingsBench", "open-models"),
]

COMMUNITIES = [
    ("Climate Change AI Power Systems Working Group", "Climate Change AI", "https://community.climatechange.ai/c/power-and-energy-systems/power-systems-working-group", "track-3", "Discord, workshops, and a power-grid AI reading group."),
    ("Open Energy Modelling Initiative", "openmod", "https://forum.openmod.org/", "track-1", "Global open energy modeling network, forum, and workshops."),
    ("LF Energy", "LF Energy Foundation", "https://lfenergy.org/projects/", "track-3", "Hosts OpenGridFM, Grid2Op, PowSyBl, Power Grid Model, OpenSTEF, CityLearn."),
    ("Grid2Op discussion group", "LF Energy / RTE", "https://lists.lfenergy.org/g/grid2op-discussion", "track-3", "Mailing list for Grid2Op maintainers and L2RPN competitors."),
    ("PyPSA community", "PyPSA", "https://pypsa.org/events", "track-1", "Open grid modeling workshops and community."),
    ("L2RPN / ChaLearn", "RTE and ChaLearn", "https://l2rpn.chalearn.org/", "track-3", "Competition series for autonomous grid operation."),
    ("AI4REALNET", "AI4REALNET consortium", "https://ai4realnet.eu/ai-competitions/", "track-3", "2026 Sim2Real L2RPN challenge with RTE and TenneT."),
    ("CityLearn challenge", "CityLearn / LF Energy", "https://www.citylearn.net/", "track-3", "Demand-response and building flexibility challenges."),
    ("ML.ENERGY", "University of Michigan and collaborators", "https://ml.energy/", "track-2", "Inference energy measurement, Zeus, and the ML.ENERGY leaderboard."),
    ("Hugging Face energy and climate", "Hugging Face", "https://huggingface.co/blog/sasha/ai-energy-score-v2", "track-2", "AI Energy Score and open model hosting."),
    ("MLCommons", "MLCommons", "https://mlcommons.org/working-groups/benchmarks/power/", "track-2", "MLPerf inference and power measurement."),
    ("Green Software Foundation", "GSF", "https://greensoftware.foundation/", "track-2", "SCI specification and carbon-aware SDK."),
    ("Stanford Bits and Watts", "Stanford", "https://bitsandwatts.stanford.edu/", "track-3", "Grid and AI research initiative."),
    ("MIT Energy and Climate Hack", "MIT", "https://www.mitenergyhack.org/", "track-3", "Annual MIT energy hackathon."),
    ("GridFM", "LF Energy OpenGridFM", "https://gridfm.org/", "open-models", "Open foundation models for power grids."),
    ("AI.grids", "CRESYM", "https://cresym.eu/ai-grids/", "open-models", "European open AI models for electricity grids."),
    ("PowerAgent", "Harvard SEAS", "https://poweragent.seas.harvard.edu/", "track-1", "LLM agents and tools for power-system analysis."),
    ("ARPA-E GO Competition", "ARPA-E", "https://gocompetition.energy.gov/", "track-1", "Power system optimization competition and public datasets."),
    ("EPRI AI-ccelerating Unit Commitment", "EPRI", "https://www.epri.com/", "track-1", "Challenge on ML-accelerated unit commitment."),
    ("NeurIPS Climate Change AI workshop", "Climate Change AI", "https://www.climatechange.ai/events", "track-3", "Workshop series on ML for climate and energy."),
    ("IEEE PES", "IEEE Power and Energy Society", "https://ieee-pes.org/", "track-1", "Power-system standards, PGLib task force, and conferences."),
    ("openmod wiki Open Models", "openmod", "https://wiki.openmod-initiative.org/wiki/Open_Models", "track-1", "Catalog of open energy system models."),
]


def slug(s: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:80] or "entry"


def http_json(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def gh_graphql(query: str):
    p = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={query}"],
        capture_output=True, text=True, timeout=60,
    )
    if p.returncode != 0:
        raise RuntimeError(p.stderr[:500])
    return json.loads(p.stdout)


def fetch_github_batch(ids):
    """ids: list of owner/name. Returns dict id -> meta or None if missing."""
    out = {}
    # GraphQL aliases
    parts = []
    alias_map = {}
    for i, gid in enumerate(ids):
        if "/" not in gid:
            continue
        owner, name = gid.split("/", 1)
        alias = f"r{i}"
        alias_map[alias] = gid
        parts.append(
            f'{alias}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) {{'
            f' nameWithOwner stargazerCount description isArchived url '
            f' licenseInfo {{ spdxId name }} owner {{ login }} }}'
        )
    if not parts:
        return out
    q = "query { " + " ".join(parts) + " }"
    try:
        data = gh_graphql(q)
    except Exception as e:
        # fallback one by one
        for gid in ids:
            try:
                owner, name = gid.split("/", 1)
                d = gh_graphql(
                    "query { repository(owner: %s, name: %s) { nameWithOwner stargazerCount description isArchived url licenseInfo { spdxId name } owner { login } } }"
                    % (json.dumps(owner), json.dumps(name))
                )
                repo = (d.get("data") or {}).get("repository")
                out[gid] = repo
            except Exception:
                out[gid] = None
        return out
    repos = data.get("data") or {}
    errors = data.get("errors") or []
    for alias, gid in alias_map.items():
        out[gid] = repos.get(alias)
    # GraphQL returns null + error for missing repos
    return out


def check_url(url: str):
    last = None
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status, url
        except urllib.error.HTTPError as e:
            last = e.code
            if e.code in (403, 405, 429) and method == "HEAD":
                continue
            if method == "GET":
                return e.code, url
        except Exception as e:
            last = type(e).__name__
            if method == "GET":
                return last, url
    return last, url


def load_best_of_ps():
    import yaml
    path = CACHE / "best-of-ps.yaml"
    d = yaml.safe_load(path.read_text())
    rows = []
    for p in d["projects"]:
        gid = p.get("github_id")
        if not gid or gid in SKIP_GITHUB:
            continue
        cat = p.get("category") or ""
        track = CAT_TRACK.get(cat, "track-1")
        # forecasting-ish data stays track-3 if gridstatus
        if gid in {"gridstatus/gridstatus", "PyPSA/atlite"}:
            track = "track-3"
        if gid in {"Grid2op/grid2op", "Grid2op/lightsim2grid"}:
            track = "track-3"
        kind = "dataset" if cat == "data" else "repo"
        desc = (p.get("description") or p["name"]).strip()
        why = WHY[track]
        rows.append({
            "track": track,
            "category": kind,
            "name": p["name"],
            "url": f"https://github.com/{gid}",
            "author": gid.split("/")[0],
            "license": p.get("license") or "",
            "stars": None,
            "description": f"{desc}. {why}",
            "github_id": gid,
            "source": "ps-wiki/best-of-ps",
        })
    return rows


def main():
    entries = []
    seen_url = set()
    seen_gh = set()

    def add(e):
        url = e["url"].rstrip("/")
        e["url"] = url
        key = url.lower()
        gh = e.get("github_id")
        if gh and gh.lower() in seen_gh:
            return
        if key in seen_url:
            return
        seen_url.add(key)
        if gh:
            seen_gh.add(gh.lower())
        entries.append(e)

    for r in load_best_of_ps():
        add(r)

    for gid, track, cat, name, author, desc in EXTRAS:
        if name.startswith("skip") or desc == "placeholder":
            continue
        add({
            "track": track, "category": cat, "name": name,
            "url": f"https://github.com/{gid}", "author": author,
            "license": "", "stars": None, "description": desc,
            "github_id": gid, "source": "curated-research",
        })

    for url, track, cat, name, author, lic, desc in WEB:
        add({
            "track": track, "category": cat, "name": name, "url": url,
            "author": author, "license": lic, "stars": None,
            "description": desc, "source": "curated-research",
        })

    for aid, track, title, authors, year, desc in PAPERS:
        add({
            "track": track, "category": "paper", "name": title,
            "url": f"https://arxiv.org/abs/{aid}", "author": authors,
            "license": "arXiv", "stars": None,
            "description": f"{year}. {desc}", "year": year, "source": "arxiv",
        })

    for name, aff, focus, url, track in PEOPLE:
        add({
            "track": track, "category": "people", "name": name, "url": url,
            "author": aff, "license": "", "stars": None,
            "description": f"{aff}. {focus}.", "source": "landscape-seed-and-research",
        })

    for name, author, url, track, desc in COMMUNITIES:
        add({
            "track": track, "category": "community", "name": name, "url": url,
            "author": author, "license": "", "stars": None,
            "description": desc, "source": "landscape-seed-and-research",
        })

    # GitHub metadata
    gids = [e["github_id"] for e in entries if e.get("github_id")]
    meta = {}
    for i in range(0, len(gids), 40):
        batch = gids[i:i+40]
        print(f"github batch {i}-{i+len(batch)} / {len(gids)}", flush=True)
        meta.update(fetch_github_batch(batch))
        time.sleep(0.2)

    kept = []
    dropped_gh = []
    for e in entries:
        gid = e.get("github_id")
        if gid:
            m = meta.get(gid)
            if not m:
                dropped_gh.append(gid)
                continue
            e["url"] = m.get("url") or e["url"]
            e["stars"] = m.get("stargazerCount")
            lic = (m.get("licenseInfo") or {}) or {}
            e["license"] = lic.get("spdxId") or lic.get("name") or e.get("license") or ""
            if m.get("owner", {}).get("login") and e["author"] in {gid.split("/")[0], ""}:
                e["author"] = m["owner"]["login"]
            if m.get("isArchived"):
                e["description"] = e["description"] + " Repository is archived."
            gh_desc = (m.get("description") or "").strip()
            if gh_desc and gh_desc.lower() not in e["description"].lower():
                # keep curated description; append short gh desc if curated is generic
                pass
        kept.append(e)

    # HF likes as stars proxy for models
    for e in kept:
        if "huggingface.co/" in e["url"] and e["category"] == "model":
            mid = e["url"].split("huggingface.co/")[-1]
            if mid.count("/") == 1:
                try:
                    d = http_json(f"https://huggingface.co/api/models/{mid}")
                    e["stars"] = d.get("likes")
                    for t in d.get("tags") or []:
                        if t.startswith("license:") and not e.get("license"):
                            e["license"] = t.split(":", 1)[1]
                    if d.get("author") and not e.get("author"):
                        e["author"] = d["author"]
                except Exception:
                    pass

    # Link check
    print(f"checking {len(kept)} urls", flush=True)
    results = {}
    with cf.ThreadPoolExecutor(20) as ex:
        futs = {ex.submit(check_url, e["url"]): e["url"] for e in kept}
        for fut in cf.as_completed(futs):
            status, url = fut.result()
            results[url] = status

    final = []
    dropped_links = []
    warn_links = []
    for e in kept:
        st = results.get(e["url"])
        e["link_status"] = st
        if st == 404:
            dropped_links.append((e["name"], e["url"], st))
            continue
        if not (isinstance(st, int) and st < 400):
            warn_links.append((e["name"], e["url"], st))
            # keep non-404 failures that may block bots
        # strip helper fields
        e.pop("github_id", None)
        final.append(e)

    # stable sort
    order_track = {"track-1": 0, "track-2": 1, "track-3": 2, "open-models": 3}
    order_cat = {"repo": 0, "model": 1, "dataset": 2, "paper": 3, "people": 4, "community": 5}
    final.sort(key=lambda e: (order_track.get(e["track"], 9), order_cat.get(e["category"], 9), e["name"].lower()))

    OUT.write_text(json.dumps(final, indent=1, ensure_ascii=False) + "\n")
    report = {
        "entries": len(final),
        "dropped_missing_github": dropped_gh,
        "dropped_404": dropped_links,
        "warn_non_404": warn_links,
        "by_track": {},
        "by_category": {},
    }
    from collections import Counter
    report["by_track"] = dict(Counter(e["track"] for e in final))
    report["by_category"] = dict(Counter(e["category"] for e in final))
    (CACHE / "build_report.json").write_text(json.dumps(report, indent=1))
    print(json.dumps({k: report[k] for k in ("entries", "by_track", "by_category")}, indent=2))
    print("dropped github", len(dropped_gh), "dropped 404", len(dropped_links), "warn", len(warn_links))


if __name__ == "__main__":
    main()
