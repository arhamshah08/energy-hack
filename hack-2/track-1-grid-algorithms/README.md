# Track 1: Algorithms That Write Better Grid Algorithms

[Hack 2 home](../README.md) · [Catalog](../catalog.json) · [Credits](../CREDITS.md)

This track is about AI and LLM agents that write or improve grid solvers: power flow, AC-OPF, unit commitment, state estimation, and hosting capacity. It also covers learned or accelerated solvers and the public benchmarks used to score them.

Credit: every tool, dataset, and paper below belongs to the named authors and organizations. This repo only catalogs them.

## How to learn it

1. Read a short OPF primer, then run a tiny case in [pandapower](https://github.com/e2nIEE/pandapower) or [PowerModels.jl](https://github.com/lanl-ansi/PowerModels.jl).
2. Work the [Power Systems Optimization Course](https://github.com/Power-Systems-Optimization-Course/power-systems-optimization) notebooks on OPF and unit commitment.
3. Reproduce a PGLib case from [PGLib-OPF](https://github.com/power-grid-lib/pglib-opf) with HiGHS or Ipopt and log objective and runtime.
4. Read [DC3](https://arxiv.org/abs/2104.12225) and [OPFData](https://arxiv.org/abs/2406.07234) to see learned solvers and public training sets.
5. Read [FunSearch for unit commitment](https://arxiv.org/abs/2506.12495) and try [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) on a scored heuristic.

## 24-hour build path

| Hours | Step |
|---|---|
| 0 to 2 | Pick PGLib-UC or PGLib-OPF. Solve 5 small cases. Lock a feasibility checker. |
| 2 to 6 | Wrap OpenEvolve or ShinkaEvolve around one mutable heuristic: variable fixing, warm start, or cut selection. |
| 6 to 14 | Run 50 to 150 evolution steps. Feed solver logs back into the mutation prompt. |
| 14 to 20 | Test the top heuristics on held-out PGLib or ARPA-E GO Challenge 3 cases. |
| 20 to 24 | Ship a script, a gap-versus-runtime chart, and the evolved code diff. |

## Cross-references

Grid simulators used as verifiers also appear in Track 3, including Grid2Op and LightSim2Grid. Open grid foundation models and OPF datasets are listed once under [open models](../open-models/README.md).

_190 catalog entries in this section._

## Repos and tools (134)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [ac-opf-bounds](https://github.com/ccoffrin/ac-opf-bounds) | Carleton Coffrin (LANL) | MIT | 32 | AC-OPF relaxation bounds and benchmark scripts used with PGLib and PowerModels. |
| [AltDSS-Python](https://github.com/dss-extensions/AltDSS-Python) | dss-extensions | BSD-3-Clause | 20 | Modern Python bindings for an alternative implementation of OpenDSS. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [AltDSS/DSS C-API](https://github.com/dss-extensions/dss_capi) | dss-extensions | BSD-3-Clause | 44 | a plain C interface to OpenDSS. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [AMES - Version 5.0](https://github.com/ames-market/AMES-V5.0) | ames-market | NOASSERTION | 39 | Wholesale Power Market Test Bed. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [AMPLPY](https://github.com/ampl/amplpy) | ampl | BSD-3-Clause | 87 | Python API for AMPL. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Andes.jl](https://github.com/cuihantao/Andes.jl) | cuihantao | MIT | 9 | Julia interface for ANDES. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [ASSET](https://github.com/NatLabRockies/ASSET) | NatLabRockies | BSD-3-Clause | 27 | Assess and analyze grid strength. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Calliope](https://github.com/calliope-project/calliope) | Calliope contributors (ETH Zurich origin) | Apache-2.0 | 383 | Multi-scale energy system modelling framework. |
| [CBC](https://github.com/coin-or/Cbc) | coin-or | NOASSERTION | 1034 | COIN-OR Branch-and-Cut solver. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [CIMpy](https://github.com/sogno-platform/cimpy) | sogno-platform | Apache-2.0 | 80 | CIM files to the XML/RDF format. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [cimpyorm](https://github.com/RWTH-IAEW/cimpyorm) | RWTH-IAEW | BSD-3-Clause | 12 | Python ORM middleware for IEC CIM and CGMES datasets. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [CIMTool](https://github.com/cimug-org/CIMTool) | cimug-org | LGPL-2.1 | 84 | CIMug's CIMTool for the CIM.. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [CIMTool-Builders-Library](https://github.com/cimug-org/CIMTool-Builders-Library) | cimug-org | Apache-2.0 | 11 | Publically available XSLT builders. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Clarabel.jl](https://github.com/oxfordcontrol/Clarabel.jl) | oxfordcontrol | Apache-2.0 | 300 | Interior-point solver for convex conic optimisation in Julia. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Clarabel.rs](https://github.com/oxfordcontrol/Clarabel.rs) | oxfordcontrol | Apache-2.0 | 651 | Interior-point solver for convex conic optimisation in Rust. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Clp](https://github.com/coin-or/Clp) | coin-or | NOASSERTION | 503 | COIN-OR Linear Programming Solver. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [CVXOPT](https://github.com/cvxopt/cvxopt) | cvxopt | NOASSERTION | 1042 | Python Software for Convex Optimization. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [CVXPY](https://github.com/cvxpy/cvxpy) | cvxpy | Apache-2.0 | 6453 | Convex optimization modeling language. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [DC3](https://github.com/locuslab/DC3) | Priya Donti, David Rolnick, J. Zico Kolter (CMU / Mila) | Apache-2.0 | 179 | Deep Constraint Completion and Correction for AC-OPF with hard feasibility constraints. |
| [dGen](https://github.com/NatLabRockies/dgen) | NatLabRockies | BSD-3-Clause | 79 | The Distributed Generation Market Demand (dGen) model. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [DOPER](https://github.com/LBNL-ETA/DOPER) | LBNL-ETA | NOASSERTION | 26 | Distributed Optimal and Predictive Energy Resources. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [dsgrid](https://github.com/dsgrid/dsgrid) | dsgrid | BSD-3-Clause | 33 | Demand-side grid projects, datasets and queries. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [DSS MATLAB](https://github.com/dss-extensions/dss_matlab) | dss-extensions | BSD-3-Clause | 12 | MATLAB interface to OpenDSS. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [DSS Sharp](https://github.com/dss-extensions/dss_sharp) | dss-extensions | BSD-3-Clause | 12 | C#/.NET wrapper library for DSS C-API. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [ECOS](https://github.com/embotech/ecos) | embotech | GPL-3.0 | 554 | Conic solver for second-order cone programming. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [EGRET](https://github.com/grid-parity-exchange/Egret) | grid-parity-exchange | NOASSERTION | 177 | Tools for Power Systems Optimization Modeling. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [EGRIP.jl](https://github.com/ANL-CEEESA/EGRIP.jl) | ANL-CEEESA | BSD-3 | 11 | Julia/MATALB package for power system restoration planning and verification. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [ELEC0447 Analysis of Electric Power and Energy Systems](https://github.com/bcornelusse/ELEC0447-analysis-power-systems) | bcornelusse | BSD-2.0 | 27 | Master's course of power systems analysis at ULiège.. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [EnerGNN](https://github.com/energnn/energnn) | LF Energy EnerGNN | MPL-2.0 | 37 | Graph neural network library for amortized grid optimization. |
| [EnergyDataModel](https://github.com/rebase-energy/energydatamodel) | rebase-energy | MIT | 100 | Represent energy systems as Python data classes. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [ERAD](https://github.com/NLR-Distribution-Suite/erad) | NLR-Distribution-Suite | BSD-3-Clause | 27 | Toolkit for computing resilience metrics for power distribution systems. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [ExaGO](https://github.com/ORNL/ExaGO) | ORNL | NOASSERTION | 18 | Large-scale power grid optimization. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [ExaModels](https://github.com/madsuite-org/ExaModels.jl) | madsuite-org | MIT | 91 | An algebraic modeling and automatic differentiation tool in Julia Language, specialized for SIMD abstraction of nonlinear programs.. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [FunSearch](https://github.com/google-deepmind/funsearch) | Google DeepMind | Apache-2.0 | 1169 | Original FunSearch evolutionary code-discovery repo. Reference implementation for LLM-guided heuristic search. |
| [GasModels.jl](https://github.com/lanl-ansi/GasModels.jl) | lanl-ansi | NOASSERTION | 83 | Gas Network Optimization. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [GenSAS](https://github.com/ANL-CEEESA/gensas) | ANL-CEEESA | NOASSERTION | 1 | A C++ based generalized simulation tool based on semi-analytical solutions. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [GenX](https://github.com/GenXProject/GenX.jl) | GenXProject | GPL-2.0 | 373 | Configurable capacity expansion model. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [grg-pssedata](https://github.com/lanl-ansi/grg-pssedata) | lanl-ansi | NOASSERTION | 35 | Python tools for working with PSSE v33 data files. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [grid-operator-sim](https://github.com/Kursat6155/grid-operator-sim) | Kursat6155 | MIT | 0 | Frequency, adequacy, cascade and operator models with teaching pages and a browser game. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [GridLAB-D](https://github.com/gridlab-d/gridlab-d) | gridlab-d | NOASSERTION | 225 | Distribution power system simulator. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [GridMargin](https://github.com/nazeeh111/GridMargin) | nazeeh111 | MIT | 0 | Checks joint renewable, storage and demand flexibility on radial three-phase feeders with replayable AC certificates. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [GridPath](https://github.com/sylvan-energy/gridpath) | sylvan-energy | Apache-2.0 | 138 | Power system planning and operations. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [GridSFM code](https://github.com/microsoft/GridSFM) | Microsoft Research | MIT | 189 | Training and inference code for Microsoft GridSFM, a graph foundation model for AC-OPF. |
| [Gurobi OptiMods](https://github.com/Gurobi/gurobi-optimods) | Gurobi | Apache-2.0 | 179 | Implemented optimization use cases using Gurobi. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [HiGHS](https://github.com/ERGO-Code/HiGHS) | ERGO-Code | MIT | 2044 | Large-scale Sparse Linear Problem Optimizer. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Ipopt](https://github.com/coin-or/Ipopt) | coin-or | EPL-2.0 | 1812 | COIN-OR Interior Point Optimizer. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [JuMP](https://github.com/jump-dev/JuMP.jl) | jump-dev | NOASSERTION | 2503 | Julia-based Optimization Modeling Language. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [KVXOPT](https://github.com/kvxopt/kvxopt) | kvxopt | NOASSERTION | 14 | CVXOPT with additional SuiteSparse wrappers.. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [LANL Grid Science Tutorial](https://github.com/lanl-ansi/tutorial-grid-science) | Los Alamos National Laboratory ANSI | MIT | 43 | Hands-on notebooks introducing PowerModels.jl OPF formulations and relaxations. |
| [LLM-EPS](https://github.com/zhichao-lu/llm-eps) | Zhichao Lu et al. |  | 13 | LLM evolutionary program search for combinatorial optimization. |
| [LLM4AD](https://github.com/FeiLiu36/llm4ad) | Fei Liu et al. | MIT | 4 | Evolution of Heuristics (EoH) and the LLM4AD algorithm-design benchmark suite. |
| [LLM4AlgorithmDesign](https://github.com/FeiLiu36/LLM4AlgorithmDesign) | Fei Liu et al. |  | 417 | Earlier name of the LLM4AD / EoH algorithm-design suite. |
| [LLMModelReduction](https://github.com/lycl27/LLMModelReduction) | Yichen Liu, Haiwang Zhong, Chongqing Kang et al. (Tsinghua) |  | 0 | Code for LLM-driven evolution of unit-commitment model reduction, using a local LLM on IEEE test cases. |
| [LTB AMS](https://github.com/CURENT/ams) | CURENT | NOASSERTION | 28 | Scheduling Modeling and Simulation; CURENT LTB. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [MadNLP](https://github.com/madsuite-org/MadNLP.jl) | madsuite-org | MIT | 258 | A solver for nonlinear programming with GPU support. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [MATPOWER](https://github.com/MATPOWER/matpower) | MATPOWER | NOASSERTION | 613 | Steady state power flow simulation. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [matpowercaseframes](https://github.com/UGM-EPSLab/matpowercaseframes) | UGM-EPSLab | NOASSERTION | 6 | Parse MATPOWER case into pandas DataFrame.. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [MOST](https://github.com/MATPOWER/most) | MATPOWER | NOASSERTION | 40 | MATPOWER Optimal Scheduling Tool. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [MPNG](https://github.com/MATPOWER/mpng) | MATPOWER | BSD-3-Clause | 11 | Simulator for Optimal Power and Natural Gas Flow. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [mypower](https://github.com/yasirroni/mypower) | yasirroni | MIT | 8 | Supplementary function of MATPOWER in Python. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [OATS](https://github.com/bukhsh/oats) | bukhsh | GPL-3.0 | 29 | Optimisation and Analysis Toolbox for Power Systems. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [odys](https://github.com/ramirocrc/odys) | ramirocrc | MIT | 3 | Stochastic scheduling of an energy asset portfolio across electricity markets. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [oemof.solph](https://github.com/oemof/oemof-solph) | oemof community |  | 440 | Open energy system model generator for dispatch and investment. |
| [Open RAO](https://github.com/powsybl/powsybl-open-rao) | powsybl | MPL-2.0 | 34 | Power systems coordinated capacity calculation and security analysis. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [OpenDER interface](https://github.com/epri-dev/OpenDER_interface) | epri-dev | NOASSERTION | 6 | Interface for OpenDER. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [OpenDSSDirect.jl](https://github.com/dss-extensions/OpenDSSDirect.jl) | dss-extensions | NOASSERTION | 30 | Cross-platform Julia interface to OpenDSS. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [OpenDSSDirect.py](https://github.com/dss-extensions/OpenDSSDirect.py) | dss-extensions | NOASSERTION | 121 | A "direct" library interface to OpenDSS. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) | Asankhaya Sharma (codelion) and Algorithmic Superintelligence | Apache-2.0 | 8155 | Open-source AlphaEvolve-style evolutionary coding agent. An LLM mutates programs and an evaluator scores them, which is the core loop for evolving grid heuristics. |
| [OpenFlux](https://github.com/d1ff1cult0/OpenFlux) | d1ff1cult0 | Apache-2.0 | 0 | AC/DC power flow, outage screening and PV curves in Rust, Python and the browser. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [openTEPES](https://github.com/IIT-EnergySystemModels/openTEPES) | IIT-EnergySystemModels | AGPL-3.0 | 58 | Open Generation, Storage, and Transmission Operation and Expansion Planning Model. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [OptiVerse](https://github.com/feyntech-opt/OptiVerse) | feyntech-opt | MIT | 14 | A library with innovative optimization solutions. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [OR-Tools](https://github.com/google/or-tools) | google | Apache-2.0 | 16880 | Google Optimization Tools. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [OSeMOSYS](https://github.com/OSeMOSYS/OSeMOSYS) | OSeMOSYS community | Apache-2.0 | 201 | Open source energy modelling system for long-term planning. |
| [OSQP](https://github.com/osqp/osqp) | osqp | Apache-2.0 | 2250 | Operator Splitting QP Solver. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [P-V Curve LLM](https://github.com/CURENT/pv-curve-llm) | CURENT | MIT | 5 | Using LLMs in Power-Voltage Curves for Voltage Stability analysis.. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [pandapipes](https://github.com/e2nIEE/pandapipes) | e2nIEE | NOASSERTION | 260 | Pipeflow Calculation Tool. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [pandapower](https://github.com/e2nIEE/pandapower) | e2nIEE | NOASSERTION | 1366 | Convenient Power System Modelling and Analysis. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PFDelta](https://github.com/MOSSLab-MIT/pfdelta) | MIT MOSSLab (Priya Donti) | MIT | 34 | Power-flow benchmark under load, generation, and topology variation. |
| [PIQP](https://github.com/PREDICT-EPFL/piqp) | PREDICT-EPFL | BSD-2-Clause | 174 | Proximal Interior Point Quadratic Programming solver. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Power Grid Model](https://github.com/PowerGridModel/power-grid-model) | PowerGridModel | MPL-2.0 | 267 | Steady-state distribution power system analysis. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Power Systems Optimization Course](https://github.com/Power-Systems-Optimization-Course/power-systems-optimization) | Power Systems Optimization Course contributors | NOASSERTION | 255 | Open university course on OPF, unit commitment, and Julia/JuMP formulations. |
| [PowerAgentBench](https://github.com/Power-Agent/PowerAgentBench) | Harvard PowerAgent | MIT | 56 | Benchmark for LLM agents on power-system analysis tasks. |
| [PowerDynData.jl](https://github.com/cuihantao/PowerDynData.jl) | cuihantao | MIT | 5 | Julia package for parsing PSS/E DYR dynamic data files. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowerFlows.jl](https://github.com/Sienna-Platform/PowerFlows.jl) | Sienna-Platform | BSD-3-Clause | 31 | Collection of Power Flow solution; NREL Sienna. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowerFM](https://github.com/Power-Agent/PowerFM) | Power-Agent | MIT | 61 | Foundation models in the power and energy domain. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowerfulCases](https://github.com/cuihantao/PowerfulCases) | cuihantao | MIT | 5 | Test case data management for power systems simulation. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowerGenome](https://github.com/PowerGenome/PowerGenome) | PowerGenome | MIT | 239 | Create inputs for power systems models. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowerMCP](https://github.com/Power-Agent/PowerMCP) | Power-Agent | MIT | 267 | Collection of MCP servers for power system software. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowerModels.jl](https://github.com/lanl-ansi/PowerModels.jl) | lanl-ansi | NOASSERTION | 491 | Power Network Optimization. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowerNetworkMatrices.jl](https://github.com/Sienna-Platform/PowerNetworkMatrices.jl) | Sienna-Platform | BSD-3-Clause | 31 | Power systems matrices; NREL Sienna. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [powerplantmatching](https://github.com/PyPSA/powerplantmatching) | PyPSA | BSD-2 | 239 | Tools to combine multiple power plant databases. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowerSimulations.jl](https://github.com/Sienna-Platform/PowerSimulations.jl) | Sienna-Platform | BSD-3-Clause | 320 | Power Systems optimization simulation and modeling; NREL Sienna. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowerSkills](https://github.com/Power-Agent/PowerSkills) | Harvard PowerAgent | MIT | 104 | Skill library for LLM agents working on power-system problems. |
| [PowerSystemsInvestments.jl](https://github.com/Sienna-Platform/PowerSystemsInvestments.jl) | Sienna-Platform | BSD-3-Clause | 23 | Power Systems investment models; NREL Sienna. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowerSystemsInvestmentsPortfolios.jl](https://github.com/Sienna-Platform/PowerSystemsInvestmentsPortfolios.jl) | Sienna-Platform | BSD-3-Clause | 14 | Data models for Power Systems investment models; NREL Sienna. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowerWorkflow](https://github.com/Power-Agent/PowerWF) | Power-Agent | MIT | 46 | Collection of agentic workflows for power system applications. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [powfacpy](https://github.com/FraunhIEE-UniKassel-PowSysStability/powfacpy) | FraunhIEE-UniKassel-PowSysStability | MIT | 17 | Python wrapper around the DIgSILENT PowerFactory API. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PowSyBl Core](https://github.com/powsybl/powsybl-core) | powsybl | MPL-2.0 | 200 | Framework to build power system software. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Prescient](https://github.com/grid-parity-exchange/Prescient) | grid-parity-exchange | NOASSERTION | 42 | Production cost modeling for power generation and distribution networks. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PSSE RAW](https://github.com/anderson-optimization/em-psse) | anderson-optimization | MIT | 39 | PSSE RAW parser. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PSST](https://github.com/ames-market/psst) | ames-market | NOASSERTION | 45 | Power System Simulation Toolbox for SCUC and SCED in electricity market simulation. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [py-dss-interface](https://github.com/PauloRadatz/py_dss_interface) | PauloRadatz | MIT | 51 | A package for access to direct dll version of OpenDSS. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PyDSS](https://github.com/NatLabRockies/PyDSS) | NatLabRockies | NOASSERTION | 44 | A Python wrapper for OpenDSS. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Pyomo](https://github.com/Pyomo/pyomo) | Pyomo | NOASSERTION | 2594 | Python-based Optimization Modeling Language. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PyOptInterface](https://github.com/metab0t/PyOptInterface) | metab0t | NOASSERTION | 322 | Efficient modeling interface for optimization in Python. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PYPOWER](https://github.com/rwl/PYPOWER) | rwl | NOASSERTION | 417 | Port of MATPOWER to Python. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PyPowSyBl](https://github.com/powsybl/pypowsybl) | powsybl | MPL-2.0 | 109 | A PowSyBl and Python integration. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PyPSA](https://github.com/PyPSA/PyPSA) | PyPSA | MIT | 2307 | Python for Power System Analysis. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PyPSA MCP](https://github.com/open-energy-transition/pypsa-mcp) | open-energy-transition | MIT | 75 | PyPSA Energy Modeling for LLMs. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PyPSA-Distribution](https://github.com/pypsa-meets-earth/pypsa-distribution) | pypsa-meets-earth | GPL-3.0 | 31 | Multi-energy model for small scale applications in high spatial and temporal resolution. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PyPSA-Earth](https://github.com/pypsa-meets-earth/pypsa-earth) | pypsa-meets-earth | AGPL-3 | 398 | Open optimisation model for study energy system futures. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PyPSA-Eur](https://github.com/PyPSA/pypsa-eur) | PyPSA | MIT | 655 | Sector-Coupled Optimisation Model of the European Energy System. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PyPSA-stochUC](https://github.com/PPGS-Tools/PyPSA-stochUC) | PPGS-Tools | MIT | 21 | Stochastic unit commitment extension for PyPSA with market and multistage optimization. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PyPSA-USA](https://github.com/PyPSA/pypsa-usa) | PyPSA | MIT | 155 | Power System Model for the United States. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PySCIPOpt](https://github.com/scipopt/PySCIPOpt) | scipopt | MIT | 1007 | Python interface for SCIP. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [ReEDS](https://github.com/ReEDS-Model/ReEDS) | ReEDS-Model | BSD-3-Clause | 43 | Capacity planning and dispatch model. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [ReEvo](https://github.com/ai4co/reevo) | AI4CO / Haoran Ye et al. | MIT | 316 | Reflective evolution: LLMs act as hyper-heuristics for combinatorial optimization. |
| [REopt](https://github.com/NatLabRockies/REopt_API) | NatLabRockies | NOASSERTION | 130 | Renewable Energy Integration & Optimization. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [RSOME](https://github.com/XiongPengNUS/rsome) | XiongPengNUS | GPL-3.0 | 352 | Robust Stochastic Optimization Made Easy. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [SCS](https://github.com/cvxgrp/scs) | cvxgrp | MIT | 641 | Splitting Conic Solver. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [ShinkaEvolve](https://github.com/SakanaAI/ShinkaEvolve) | Sakana AI | Apache-2.0 | 1643 | Sample-efficient LLM program evolution with a tutorial notebook for plugging in a custom evaluator. |
| [SWITCH](https://github.com/switch-model/switch) | SWITCH contributors (University of Hawaii / Berkeley) | NOASSERTION | 159 | Power system planning model for high-renewable grids. |
| [TEMOA](https://github.com/TemoaProject/temoa) | North Carolina State University | MIT | 116 | Tools for Energy Model Optimization and Analysis. |
| [TextbookSimulations](https://github.com/Power-Systems-Textbook/TextbookSimulations) | Power-Systems-Textbook | CC0-1.0 | 12 | Examples and problems accompanying Daniel Kirschen's Power Systems Textbook. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Tulip](https://github.com/ds4dm/Tulip.jl) | ds4dm | NOASSERTION | 164 | Interior-point solver in pure Julia. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Tutorial on DER Hosting Capacity Part 0](https://github.com/Team-Nando/Tutorial-DERHostingCapacity-0-dss_python) | Team-Nando | BSD-3-Clause | 6 | Using dss_python. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Tutorial on DER Hosting Capacity Part 1](https://github.com/Team-Nando/Tutorial-DERHostingCapacity-1-AdvancedTools_LV) | Team-Nando | BSD-3-Clause | 5 | Advanced Tools for the Analysis of Three-Phase Unbalanced LV Networks. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Tutorial on DER Hosting Capacity Part 2](https://github.com/Team-Nando/Tutorial-DERHostingCapacity-2-TimeSeries_LV) | Team-Nando | BSD-3-Clause | 2 | Time-Series Analysis and PV Hosting Capacity of LV Networks. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Tutorial on DER Hosting Capacity Part 3](https://github.com/Team-Nando/Tutorial-DERHostingCapacity-3-VoltWatt_LV) | Team-Nando | BSD-3-Clause | 1 | Volt-Watt Control and PV Hosting Capacity of LV Networks. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Tutorial on DER Hosting Capacity Part 4](https://github.com/Team-Nando/Tutorial-DERHostingCapacity-4-MonteCarlo_MV-LV) | Team-Nando | BSD-3-Clause | 4 | Monte Carlo Assessment of PV Hosting Capacity of an Integrated MV-LV Network. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [UnitCommitment.jl](https://github.com/ANL-CEEESA/UnitCommitment.jl) | ANL-CEEESA | NOASSERTION | 157 | Optimization package for the Security-Constrained Unit Commitment Problem. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [US-REGEN](https://github.com/epri-dev/US-REGEN) | epri-dev | BSD-3-Clause | 25 | U.S. regional economy, greenhouse gas, and energy model. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [UTK ECE 522 - Power System Analysis II](https://github.com/CURENT/ece522) | CURENT | MIT | 8 | Hands-on Project for Power System Analysis II (UTK ECE 522). Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Xopt](https://github.com/xopt-org/Xopt) | xopt-org | Apache-2.0 | 97 | Flexible high-level optimization in Python. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |

## Models (Hugging Face and open weights) (0)

_None in this track. See other track pages and `hack-2/catalog.json`._

## Datasets (13)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [A new power system benchmark](https://github.com/lbl-hub/CSEE-Benchmark) | lbl-hub |  | 54 | A new type of power system calculation example by the China EPRI. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [ARPA-E GO Competition Challenge 3](https://data.openei.org/submissions/5997) | ARPA-E, PNNL, ASU | open |  | Downloadable multi-period SCUC/OPF benchmark dataset on OEDI. |
| [Australian MV-LV Networks](https://github.com/Team-Nando/MV-LV-Networks) | Team-Nando | BSD-3-Clause | 31 | Large-scale three-phase Australian MV distribution networks with pseudo LV networks. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [DPLib](https://github.com/LSU-RAISE-LAB/DPLib) | LSU-RAISE-LAB | Academic and Research Use Only | 14 | MATLAB-based distributed benchmark library and solvers for power system analysis and optimization. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Electrical Signals Databases](https://github.com/rte-france/digital-fault-recording-database) | rte-france | ODbL-1.0 | 39 | Voltage and current samples from Digital Fault Recorder. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [PGLib](https://power-grid-lib.github.io) | IEEE PES Task Force | CC-BY |  | Home of PGLib-OPF and PGLib-UC benchmark libraries. |
| [pmuBAGE](https://github.com/NanpengYu/pmuBAGE) | NanpengYu |  | 10 | Synthetic phasor measurement unit dataset. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Power Grid Lib - Optimal Power Flow](https://github.com/power-grid-lib/pglib-opf) | power-grid-lib | NOASSERTION | 440 | Benchmarks for OPF. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Power Grid Lib - Optimal Power Flow with HVDC Lines](https://github.com/power-grid-lib/pglib-opf-hvdc) | power-grid-lib | NOASSERTION | 26 | Benchmarks for OPF with HVDC. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [Power Grid Lib - Unit Commitment](https://github.com/power-grid-lib/pglib-uc) | power-grid-lib | NOASSERTION | 142 | Benchmarks for UC. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [RTS-GMLC](https://github.com/GridMod/RTS-GMLC) | GridMod | DOE/NREL/ALLIANCE data use disclaimer agreement | 274 | Reliability Test System dataset for Grid Modernization Lab Consortium studies. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [SimBench](https://github.com/e2nIEE/simbench) | e2nIEE | NOASSERTION | 156 | Benchmark dataset of German LV/MV/HV grids including 15min time series for 1 year. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |
| [WECC-and-NPCC-Electricity-Economic-Data](https://github.com/enliten/ENLITEN-Grid-Econ-Data) | enliten | GPL-3.0 | 15 | Economic data on WECC and NPCC. Useful as a solver, model, or benchmark for writing or accelerating grid algorithms. |

## Papers (16)

| Name | Authors | Year | Link | Why it is useful |
|---|---|---|---|---|
| AlphaEvolve: A coding agent for scientific and algorithmic discovery | Alexander Novikov, Ngan Vu, Marvin Eisenberger et al. | 2025 | [link](https://arxiv.org/abs/2506.13131) | 2025. DeepMind evolutionary coding agent; improved data-center scheduling and algorithms. |
| Automated Heuristic Design for Unit Commitment Using Large Language Models | Junjin Lv, Chenggang Cui, Shaodi Zhang, Hui Chen, Chunyang Gong, Jiaming Liu | 2025 | [link](https://arxiv.org/abs/2506.12495) | 2025. FunSearch-style LLM program search for unit commitment. |
| Can Large Language Model Agents Balance Energy Systems? | Xinxing Ren, Chun Sing Lai, Gareth Taylor, Zekun Guo | 2025 | [link](https://arxiv.org/abs/2502.10557) | 2025. LLM agent guiding stochastic unit commitment under wind uncertainty. |
| Can Large Language Models Reason and Optimize Under Constraints? | Fabien Bernier, Salah Ghamizi, Pantelis Dogoulis et al. | 2026 | [link](https://arxiv.org/abs/2603.23004) | 2026. Tests whether LLMs can reason about OPF constraints. |
| DC3: A learning method for optimization with hard constraints | Priya L. Donti, David Rolnick, J. Zico Kolter | 2021 | [link](https://arxiv.org/abs/2104.12225) | 2021. Hard-constraint completion and correction for AC-OPF. |
| DeepOPF: A Feasibility-Optimized Deep Neural Network Approach for AC Optimal Power Flow Problems | Xiang Pan, Tianyu Zhao, Minghua Chen, Shengyu Zhang | 2020 | [link](https://arxiv.org/abs/2007.01002) | 2020. DNN surrogate for AC-OPF with power-flow reconstruction. |
| GO Competition Challenge 3: Problem, Solvers, and Solution Analysis | Jesse T. Holzer, Stephen Elbert, Hans Mittelmann et al. | 2024 | [link](https://arxiv.org/abs/2411.12033) | 2024. Public analysis of ARPA-E GO Challenge 3 multi-period ACOPF. |
| Integrating Agentic Artificial Intelligence with High-Performance Computing for Grid Planning | Samim Konjicija, Slaven Peles et al. | 2026 | [link](https://arxiv.org/abs/2609.04544) | 2026. ORNL AgentiGrid: an LLM agent drives ExaGO ACOPF/SCOPF runs. |
| Learning to Fix: Optimisation-Aware Machine Learning for Accelerated Unit Commitment | Benjamin Fritz, Andreas Makrides, Maryam Fetanat, Pierre Pinson et al. | 2026 | [link](https://arxiv.org/abs/2609.39396) | 2026. ML-accelerated unit commitment; EPRI AI-ccelerating UC 2025 winning approach. |
| Learning to Solve and Optimize by Evolving Code | Veronika Semmelrock, Benedetta Strizzolo, Francesco Zuccato et al. | 2026 | [link](https://arxiv.org/abs/2605.31049) | 2026. Evolved solvers for configuration and scheduling, relevant to grid heuristics. |
| Optimization Problem Solving Can Transition to Evolutionary Agentic Workflows | Wenhao Li, Bo Jin, Mingyi Hong et al. | 2025 | [link](https://arxiv.org/abs/2505.04354) | 2025. Survey and framework for evolutionary LLM agents in mathematical optimization. |
| PGLearn: An Open-Source Learning Toolkit for Optimal Power Flow | PGLearn authors | 2025 | [link](https://arxiv.org/abs/2505.22825) | 2025. Standardized OPF datasets and evaluation tools for ML surrogates. |
| PGLib-OPF report | IEEE PES Task Force / Stephen Elbert et al. |  | [link](https://www.osti.gov/biblio/1784302) | Documentation of the PGLib-OPF benchmark library. |
| PowerGraph-LLM: Novel Power Grid Graph Embedding and Optimization with Large Language Models | Fabien Bernier, Jun Cao, Maxime Cordy et al. | 2025 | [link](https://arxiv.org/abs/2501.07639) | 2025. Combines grid graph embeddings with LLMs for power-system optimization. |
| ProOPF: Benchmarking and Improving LLMs for Professional-Grade Power Systems Optimization Modeling | Chao Shen, Zihan Guo, Xu Wan et al. | 2026 | [link](https://arxiv.org/abs/2602.03070) | 2026. Benchmarks LLMs on professional OPF modeling and solver code generation. |
| Structure-Aware Commitment Reduction for Network-Constrained Unit Commitment with Solver-Preserving Feasibility | Guangwen Wang, Jiaqi Wu, Yang Weng, Baosen Zhang | 2026 | [link](https://arxiv.org/abs/2604.02788) | 2026. LLM selects binaries to fix while a MILP solver preserves feasibility. |

## People and labs (21)

| Name | Affiliation | Profile | Focus |
|---|---|---|---|
| Alinson Santos Xavier | Argonne National Laboratory | [profile](https://www.anl.gov/profile/alinson-santos-xavier) | Argonne National Laboratory. UnitCommitment.jl maintainer. |
| Andy Sun | MIT Sloan | [profile](https://mitsloan.mit.edu/faculty/directory/andy-sun) | MIT Sloan. Unit commitment and electricity markets. |
| Benjamin Fritz, Pierre Pinson et al. | Imperial College London | [profile](https://arxiv.org/abs/2609.39396) | Imperial College London. ML-accelerated UC (EPRI winner). |
| Carleton Coffrin | Los Alamos National Laboratory | [profile](https://github.com/ccoffrin) | Los Alamos National Laboratory. PowerModels.jl, PGLib, ac-opf-bounds. |
| DeepMind AlphaEvolve Team | Google DeepMind | [profile](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms) | Google DeepMind. AlphaEvolve, FunSearch. |
| Dharik Mallapragada | NYU Tandon | [profile](https://engineering.nyu.edu/faculty/dharik-mallapragada) | NYU Tandon. Energy system optimization, GenX. |
| Gabriela Hug | ETH Zurich | [profile](https://ee.ethz.ch/the-department/faculty/professors/person-detail.hug.html) | ETH Zurich. Power Systems Laboratory. |
| Guangwen Wang, Yang Weng, Baosen Zhang | US academia | [profile](https://arxiv.org/abs/2604.02788) | US academia. LLM-guided variable fixing for UC. |
| Haiwang Zhong, Chongqing Kang et al. | Tsinghua University | [profile](https://doi.org/10.1016/j.apenergy.2026.128745) | Tsinghua University. LLM algorithm evolution for UC model reduction. |
| Jesse Holzer, Stephen Elbert | PNNL | [profile](https://arxiv.org/abs/2411.12033) | PNNL. ARPA-E GO Competition Challenge 3. |
| Junjin Lv, Chenggang Cui et al. | Shanghai University of Electric Power | [profile](https://arxiv.org/abs/2506.12495) | Shanghai University of Electric Power. FunSearch for unit commitment. |
| Le Xie | Harvard PowerAgent | [profile](https://seas.harvard.edu/person/le-xie) | Harvard PowerAgent. LLM agents for power systems. |
| Line Roald | University of Wisconsin-Madison | [profile](https://engineering.wisc.edu/directory/profile/line-roald) | University of Wisconsin-Madison. Power system optimization under uncertainty. |
| Pascal Van Hentenryck | Georgia Tech AI4OPT | [profile](https://sites.gatech.edu/pascal-van-hentenryck/energy) | Georgia Tech AI4OPT. AI plus optimization for power grids. |
| Priya Donti | MIT MOSSLab | [profile](https://www.eecs.mit.edu/people/priya-donti) | MIT MOSSLab. DC3, learning-to-optimize OPF, Climate Change AI. |
| Priya Donti (Climate Change AI) | Climate Change AI | [profile](https://www.climatechange.ai/) | Climate Change AI. Co-founder, ML for power systems. |
| Ray D. Zimmerman | MATPOWER | [profile](https://matpower.org) | MATPOWER. MATPOWER and PGLib case format. |
| Sakana AI | Sakana AI | [profile](https://sakana.ai/) | Sakana AI. ShinkaEvolve. |
| Slaven Peles | Oak Ridge National Laboratory | [profile](https://arxiv.org/abs/2609.04544) | Oak Ridge National Laboratory. ExaGO, AgentiGrid. |
| Stephen Boyd | Stanford | [profile](https://web.stanford.edu/~boyd) | Stanford. Convex optimization, CVXPY, EE364A. |
| Tom Brown | TU Berlin / PyPSA | [profile](https://pypsa.org) | TU Berlin / PyPSA. PyPSA open grid modeling. |

## Communities (6)

| Name | Author / org | License | Stars | What it is and why it is useful |
|---|---|---|---|---|
| [EPRI AI-ccelerating Unit Commitment](https://www.epri.com) | EPRI |  |  | Challenge on ML-accelerated unit commitment. |
| [IEEE PES](https://ieee-pes.org) | IEEE Power and Energy Society |  |  | Power-system standards, PGLib task force, and conferences. |
| [Open Energy Modelling Initiative forum](https://forum.openmod.org) | openmod |  |  | Forum of the open energy modelling community. |
| [PowerAgent](https://poweragent.seas.harvard.edu) | Harvard SEAS |  |  | Open community for LLM agents on power-system analysis. |
| [PyPSA community events](https://pypsa.org/events) | PyPSA |  |  | Workshops and community meetings for open grid modeling. |
| [Stanford EE364A Convex Optimization](https://see.stanford.edu/Course/EE364A) | Stephen Boyd, Stanford |  |  | Foundational convex optimization course used for OPF formulations. |
