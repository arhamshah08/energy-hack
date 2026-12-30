#!/usr/bin/env python3
"""Generate talks, competitions, problem statements, and who-built-what pages."""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/hack-2")
POSTS = Path("/home/ubuntu/.cursor/projects/workspace/uploads/posts_finds_8326.csv")
COMPS = json.loads(Path("/tmp/hack2-pass2/competitions_seed.json").read_text())


def cell(s):
    return str(s or "").replace("|", "/").replace("\n", " ").replace("\u2014", "-").replace("\u2013", "-")


def talks():
    with POSTS.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    groups = defaultdict(list)
    for r in rows:
        groups[r["track"]].append(r)
    order = [
        "Track 1: Grid algorithms",
        "Track 2: Intelligence per Joule",
        "Track 3: Self-driving grid",
        "Open energy foundation models",
        "Hackathons",
    ]
    parts = [
        "# Talks and posts\n\n",
        "[Hack 2 home](README.md) · [Catalog](catalog.json)\n\n",
        "Public LinkedIn and X posts found through search, without logging in. ",
        "Each row credits the author and links the post. These posts are pointers, not endorsements.\n\n",
        f"_{len(rows)} posts._\n",
    ]
    for g in order:
        items = groups.get(g) or []
        parts.append(f"\n## {g} ({len(items)})\n\n")
        parts.append("| Date | Platform | Author | Post | Linked resource | Summary |\n|---|---|---|---|---|---|\n")
        for r in items:
            author = cell(r["author"])
            if r.get("author_role_or_org"):
                author += f" ({cell(r['author_role_or_org'])[:80]})"
            res = cell(r.get("linked_resource_name"))
            if r.get("linked_resource_url"):
                res = f"[{res}]({r['linked_resource_url']})"
            parts.append(
                f"| {cell(r['date'])} | {cell(r['platform'])} | {author} | [post]({r['post_url']}) | {res} | {cell(r['one_line_summary'])} |\n"
            )
    (ROOT / "talks-and-posts.md").write_text("".join(parts))
    return len(rows)


def competitions():
    parts = [
        "# Competitions, challenges, prizes, and hackathons\n\n",
        "[Hack 2 home](README.md) · [Catalog](catalog.json) · [Problem statements](problem-statements.md)\n\n",
        "AI and energy contests since about 2015. Credit belongs to the named organizers. ",
        "Winning-solution repos are listed when they are public.\n\n",
        f"_{len(COMPS)} contests._\n\n",
        "| Name | Organizer | Years | Problem | Data or simulator | Metric | Winners and public code | Link |\n",
        "|---|---|---|---|---|---|---|---|\n",
    ]
    for c in COMPS:
        parts.append(
            f"| {cell(c['name'])} | {cell(c['organizer'])} | {cell(c['years'])} | {cell(c['problem'])} | "
            f"{cell(c['data'])} | {cell(c['metric'])} | {cell(c['winners'])} | [link]({c['url']}) |\n"
        )
    (ROOT / "competitions.md").write_text("".join(parts))
    return len(COMPS)


PROBLEMS = [
    ("track-1", "Beat HiGHS on a PGLib-UC case without breaking feasibility", "PGLib-UC via UnitCommitment.jl", "UnitCommitment.jl", "Optimality gap and solve time", "Solve 5 cases, add one learned variable-fixing rule, report gap and violations."),
    ("track-1", "Warm-start AC-OPF with a learned guess", "PGLib-OPF or OPFData", "PowerModels.jl or pandapower", "Feasibility and iterations to converge", "Load a cheap predictor, warm-start Ipopt, compare to cold start."),
    ("track-1", "Evolve a unit-commitment heuristic with an LLM loop", "A 10-unit UC instance plus PGLib-UC", "OpenEvolve", "Cost and feasibility", "Wire an evaluator, run a short evolution, show the code diff."),
    ("track-1", "Reproduce Learning to Fix on a public UC set", "EPRI-style UC instances or PGLib-UC", "UnitCommitment.jl", "Gap and speedup versus full MILP", "Predict binaries, fix a confident subset, solve the reduced MILP."),
    ("track-1", "Score an ML OPF surrogate on topology changes", "OPFData N-1 split", "OPFData loaders", "Cost MAPE and feasibility F1", "Train a small GNN, test on unseen outages, reject infeasible outputs."),
    ("track-1", "Find a hosting-capacity limit on a public feeder", "A SimBench or IEEE feeder", "pandapower or OpenDSS", "Voltage and thermal violations", "Increase DER in steps and record the first violation."),
    ("track-2", "Raise intelligence per joule on a laptop", "A 100-question MMLU or MATH slice", "intelligence-per-watt or Zeus", "IPJ and accuracy", "Lock a baseline, apply 4-bit quantization, remeasure joules per query."),
    ("track-2", "Cap reasoning tokens at the energy peak", "A reasoning eval slice", "llama.cpp or vLLM", "Accuracy versus joules", "Sweep max thinking tokens and plot the Pareto front."),
    ("track-2", "Route easy queries to a 1B model", "Mixed easy and hard questions", "A 1B and a 7B open model", "Accuracy and joules versus always-7B", "Add a confidence router and measure the energy saved."),
    ("track-2", "Measure GPU energy of two serving engines", "A fixed prompt set", "vLLM and llama.cpp plus Zeus", "Joules per token", "Serve the same model twice and compare energy and latency."),
    ("track-2", "Estimate data-center cooling energy under a load trace", "A public workload trace", "SustainDC", "Energy and SLA violations", "Compare a default controller with a simple carbon-aware policy."),
    ("track-3", "Keep a Grid2Op sandbox alive longer than DoNothing", "l2rpn_case14_sandbox", "Grid2Op and l2rpn-baselines", "Survival steps", "Add a reconnect heuristic and a loading threshold."),
    ("track-3", "Reproduce a public L2RPN agent on bus118", "l2rpn_wcci_2022", "GridSentinel or RAD or La Javaness agent", "Score and decision time", "Run 10 chronics, log failures, add one fallback."),
    ("track-3", "Cut CityLearn neighborhood peak and carbon", "CityLearn challenge data", "CityLearn", "Comfort, emissions, peak", "Beat a no-control baseline with a rule or RL agent."),
    ("track-3", "Forecast day-ahead load with an open foundation model", "EIA-930 or DE-LU benchmark", "Chronos-2 or TimesFM", "MAE versus seasonal naive", "Zero-shot forecast one balancing authority for 14 days."),
    ("track-3", "Schedule EV charging against a transformer limit", "EV2Gym default scenario", "EV2Gym", "Unserved energy and peak", "Compare uncontrolled charging with a simple valley-filling rule."),
    ("track-3", "Dispatch a battery against public prices", "A public price series", "FlexMeasures or a CVXPY script", "Cost and constraint violations", "Optimize one week of charge and discharge."),
    ("open-models", "Compare three time-series foundation models on one ISO", "EIA-930 hourly load", "Chronos-2, TimesFM, Moirai", "MAE and runtime", "Zero-shot all three, plot errors, note licenses."),
    ("open-models", "Evaluate a grid foundation model on one OPF case", "OPFData or PGLearn", "GridSFM or GENCO", "Cost error and feasibility", "Evaluate zero-shot, then a short fine-tune if the toolkit allows."),
    ("open-models", "Use weather covariates with a multivariate forecaster", "Load plus Open-Meteo temperatures", "Moirai or OpenSTEF", "MAE with and without weather", "Add temperature, measure the lift, keep the simpler model if it wins."),
]


def problems():
    parts = [
        "# Problem statements\n\n",
        "[Hack 2 home](README.md) · [Competitions](competitions.md)\n\n",
        "Concrete 24-hour problems drawn from public competitions, papers, and operator pain points. ",
        "Each row names data, a baseline, a metric, and a scope that fits one day.\n",
    ]
    groups = defaultdict(list)
    for p in PROBLEMS:
        groups[p[0]].append(p)
    titles = {
        "track-1": "Track 1: Grid algorithms",
        "track-2": "Track 2: Intelligence per joule",
        "track-3": "Track 3: Self-driving grid",
        "open-models": "Open models",
    }
    for key, title in titles.items():
        parts.append(f"\n## {title}\n\n")
        parts.append("| Problem | Data or simulator | Baseline | Metric | 24-hour scope |\n|---|---|---|---|---|\n")
        for _, problem, data, base, metric, scope in groups[key]:
            parts.append(f"| {cell(problem)} | {cell(data)} | {cell(base)} | {cell(metric)} | {cell(scope)} |\n")
    (ROOT / "problem-statements.md").write_text("".join(parts))
    return len(PROBLEMS)


BUILDERS = {
    "National labs": [
        ("NREL / National Laboratory of the Rockies", "Sienna, REopt, NSRDB, WIND Toolkit, BuildingsBench", "https://github.com/NatLabRockies"),
        ("PNNL", "GridLAB-D, GridAPPS-D, TESP, VOLTTRON, GO Competition evaluation", "https://github.com/pnnl"),
        ("LBNL", "DOPER and Energy Technologies Area grid software", "https://github.com/LBNL-ETA"),
        ("ANL", "UnitCommitment.jl and CEEESA optimization tools", "https://github.com/ANL-CEEESA"),
        ("ORNL", "ExaGO grid optimization", "https://github.com/ORNL/ExaGO"),
        ("LANL", "PowerModels.jl and grid science tutorials", "https://github.com/lanl-ansi/PowerModels.jl"),
        ("Sandia", "Open energy and resilience software", "https://github.com/sandialabs"),
        ("INL", "National laboratory open-source energy tools", "https://github.com/idaholab"),
        ("LLNL", "GO Competition Challenge 1 winner gollnlp", "https://data.openei.org/submissions/6153"),
        ("Fraunhofer IEE", "pandapower collaboration and CurriculumAgent", "https://github.com/FraunhoferIEE/curriculumagent"),
        ("KIT / e2n", "pandapower and SimBench", "https://github.com/e2nIEE/pandapower"),
        ("CSIRO", "Australian open energy system modelling, including NEM tools shown at openmod workshops", "https://wiki.openmod-initiative.org/wiki/Open_Models"),
    ],
    "Companies and research labs": [
        ("Google DeepMind", "OPFData and AlphaEvolve / FunSearch", "https://arxiv.org/abs/2406.07234"),
        ("Google Research", "TimesFM", "https://github.com/google-research/timesfm"),
        ("Microsoft Research", "GridSFM", "https://huggingface.co/microsoft/GridSFM_Open"),
        ("IBM Research", "GridFM roadmap and OpenGridFM collaboration", "https://gridfm.org/"),
        ("Amazon Science", "Chronos", "https://github.com/amazon-science/chronos-forecasting"),
        ("Salesforce AI Research", "Moirai / Uni2TS", "https://github.com/SalesforceAIResearch/uni2ts"),
        ("NVIDIA", "TensorRT-LLM and Earth2Studio", "https://github.com/NVIDIA/TensorRT-LLM"),
        ("Hugging Face", "AI Energy Score and model hosting", "https://huggingface.co/spaces/AIEnergyScore/Leaderboard"),
        ("RTE", "Grid2Op and L2RPN", "https://github.com/Grid2op/grid2op"),
        ("Alliander", "OpenSTEF and Power Grid Model", "https://github.com/OpenSTEF/openstef"),
        ("Siemens", "PowerGym", "https://github.com/siemens/powergym"),
        ("LF Energy", "OpenGridFM, CityLearn, PowSyBl, OpenLEADR", "https://lfenergy.org/projects/"),
        ("EPRI", "OpenDSS and the AI-ccelerating Unit Commitment challenge", "https://www.epri.com/pages/sa/opendss"),
        ("MLCommons", "MLPerf Power", "https://mlcommons.org/working-groups/benchmarks/power/"),
    ],
    "Universities": [
        ("MIT MOSSLab, Priya Donti", "DC3 and PFDelta", "https://github.com/MOSSLab-MIT/pfdelta"),
        ("MIT HAN Lab, Song Han", "AWQ, SmoothQuant, efficient inference", "https://github.com/mit-han-lab/llm-awq"),
        ("Stanford Hazy Research", "Intelligence per Watt", "https://github.com/HazyResearch/intelligence-per-watt"),
        ("Stanford / Boyd group", "CVXPY", "https://github.com/cvxpy/cvxpy"),
        ("University of Michigan ML.ENERGY", "Zeus and the ML.ENERGY leaderboard", "https://github.com/ml-energy/zeus"),
        ("Georgia Tech AI4OPT, Pascal Van Hentenryck", "Learning for optimal power flow", "https://sites.gatech.edu/pascal-van-hentenryck/energy/"),
        ("TU Delft", "L2RPN Delft 2023 and Constraint-Driven SCOPF", "https://github.com/TU-Delft-AI-Energy-Lab/Constraint-Driven-SCOPF"),
        ("Imperial College London", "Learning to Fix, EPRI UC winner", "https://arxiv.org/abs/2609.39396"),
        ("KAUST ANGLE Lab", "GridSentinel, L2RPN 2026 winner", "https://github.com/kaust-merge/GridSentinel"),
        ("Tsinghua THUML", "Time-Series-Library and TSFM research", "https://github.com/thuml/Time-Series-Library"),
        ("ETH Zurich / Calliope community", "Calliope energy system modelling", "https://github.com/calliope-project/calliope"),
        ("Harvard PowerAgent, Le Xie", "PowerMCP and PowerAgentBench", "https://poweragent.seas.harvard.edu/"),
        ("Princeton ZERO Lab", "GenX and MacroEnergy.jl", "https://github.com/macroenergy/MacroEnergy.jl"),
        ("UT Austin Intelligent Environments Lab", "CityLearn Challenge", "https://www.citylearn.net/"),
    ],
    "Startups and independents": [
        ("Sakana AI", "ShinkaEvolve", "https://github.com/SakanaAI/ShinkaEvolve"),
        ("Asankhaya Sharma / OpenEvolve", "OpenEvolve", "https://github.com/algorithmicsuperintelligence/openevolve"),
        ("enliteAI", "L2RPN 2022 winning Maze agent", "https://github.com/enlite-ai/maze-l2rpn-2022-submission"),
        ("La Javaness", "L2RPN Paris 2023 winning agent", "https://github.com/lajavaness/l2rpn-2023-ljn-agent"),
        ("Grid Status", "gridstatus ISO data client", "https://github.com/gridstatus/gridstatus"),
        ("Seita", "FlexMeasures", "https://github.com/FlexMeasures/flexmeasures"),
        ("CodeCarbon contributors", "CodeCarbon", "https://github.com/mlco2/codecarbon"),
        ("Georgi Gerganov and ggml-org", "llama.cpp", "https://github.com/ggml-org/llama.cpp"),
        ("Tom Brown and PyPSA contributors", "PyPSA", "https://github.com/PyPSA/PyPSA"),
        ("Ray Zimmerman and MATPOWER", "MATPOWER", "https://github.com/MATPOWER/matpower"),
        ("Carleton Coffrin", "ac-opf-bounds and PowerModels leadership", "https://github.com/ccoffrin/ac-opf-bounds"),
        ("David Krame Kadurha", "RAD agent, L2RPN 2026", "https://github.com/DavidKrame/RAD_agent__AI4RealNet_competition"),
    ],
}


def builders():
    parts = [
        "# Who built what\n\n",
        "[Hack 2 home](README.md) · [Catalog](catalog.json)\n\n",
        "A builder index for Hack 2. Each row credits the organization or person and links the project. ",
        "This repo did not build these tools.\n",
    ]
    n = 0
    for group, rows in BUILDERS.items():
        parts.append(f"\n## {group}\n\n")
        parts.append("| Builder | What they built | Link |\n|---|---|---|\n")
        for name, what, url in rows:
            parts.append(f"| {cell(name)} | {cell(what)} | [project]({url}) |\n")
            n += 1
    (ROOT / "who-built-what.md").write_text("".join(parts))
    return n


def main():
    print("talks", talks())
    print("competitions", competitions())
    print("problems", problems())
    print("builders", builders())


if __name__ == "__main__":
    main()
