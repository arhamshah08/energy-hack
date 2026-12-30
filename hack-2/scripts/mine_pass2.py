#!/usr/bin/env python3
"""Pass-2 miner: GitHub, Hugging Face, arXiv, Semantic Scholar, Zenodo, OpenEI, awesome lists.

Read-only. Writes /tmp/hack2-pass2/candidates.json
"""
from __future__ import annotations

import json
import re
import subprocess
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

OUT = Path("/tmp/hack2-pass2")
OUT.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (compatible; energy-hack-catalog/2.0; research)"
EXISTING = json.loads(Path("/workspace/hack-2/catalog.json").read_text())
SEEN_URL = {e["url"].rstrip("/").lower() for e in EXISTING}
SEEN_GH = set()
for e in EXISTING:
    m = re.match(r"https://github.com/([^/]+/[^/]+)", e["url"], re.I)
    if m:
        SEEN_GH.add(m.group(1).lower().rstrip("/"))

CANDS = []
SOURCES = []


def add(c):
    url = (c.get("url") or "").rstrip("/")
    if not url:
        return
    key = url.lower()
    if key in SEEN_URL:
        return
    m = re.match(r"https://github.com/([^/]+/[^/]+)", url, re.I)
    if m and m.group(1).lower() in SEEN_GH:
        return
    SEEN_URL.add(key)
    if m:
        SEEN_GH.add(m.group(1).lower())
    CANDS.append(c)


def gh_json(path):
    p = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        return None
    try:
        return json.loads(p.stdout)
    except Exception:
        return None


def http_json(url, timeout=40):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def http_text(url, timeout=40):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "ignore")


# ---------- GitHub topics and queries ----------
TOPICS = [
    ("power-systems", "track-1"),
    ("optimal-power-flow", "track-1"),
    ("unit-commitment", "track-1"),
    ("energy-systems", "track-1"),
    ("smart-grid", "track-3"),
    ("demand-response", "track-3"),
    ("vpp", "track-3"),
    ("virtual-power-plant", "track-3"),
    ("der", "track-3"),
    ("distributed-energy-resources", "track-3"),
    ("battery-management", "track-3"),
    ("reinforcement-learning", "track-3"),  # filtered later
    ("load-forecasting", "track-3"),
    ("electricity-forecasting", "track-3"),
    ("time-series-foundation-model", "open-models"),
    ("time-series-forecasting", "open-models"),
    ("green-ai", "track-2"),
    ("energy-efficiency", "track-2"),
    ("llm-inference", "track-2"),
    ("quantization", "track-2"),
    ("carbon-aware", "track-2"),
    ("datacenter", "track-2"),
    ("data-center", "track-2"),
    ("power-flow", "track-1"),
    ("opf", "track-1"),
    ("microgrid", "track-3"),
    ("openadr", "track-3"),
    ("ocpp", "track-3"),
    ("grid2op", "track-3"),
    ("energy-forecasting", "track-3"),
    ("solar-forecasting", "track-3"),
    ("wind-forecasting", "track-3"),
]

QUERIES = [
    ("optimal power flow language:Python stars:>5", "track-1"),
    ("optimal power flow language:Julia stars:>3", "track-1"),
    ("unit commitment power system stars:>3", "track-1"),
    ("AC-OPF OR ACOPF stars:>3", "track-1"),
    ("power flow solver stars:>10", "track-1"),
    ("hosting capacity distribution grid stars:>2", "track-1"),
    ("state estimation power system stars:>3", "track-1"),
    ("LLM power system OR grid optimization stars:>2", "track-1"),
    ("Grid2Op OR L2RPN stars:>1", "track-3"),
    ("demand response reinforcement learning stars:>2", "track-3"),
    ("virtual power plant open source stars:>2", "track-3"),
    ("OpenADR OR OCPP OR 2030.5 stars:>3", "track-3"),
    ("load forecasting electricity stars:>5", "track-3"),
    ("building energy reinforcement learning stars:>3", "track-3"),
    ("EV charging optimization stars:>3", "track-3"),
    ("digital twin power grid stars:>2", "track-3"),
    ("LLM inference energy OR joule OR watt stars:>3", "track-2"),
    ("quantization LLM energy OR efficient stars:>5", "track-2"),
    ("carbon aware computing stars:>3", "track-2"),
    ("GPU power measurement machine learning stars:>3", "track-2"),
    ("datacenter cooling reinforcement learning stars:>2", "track-2"),
    ("time series foundation model stars:>5", "open-models"),
    ("electricity load foundation model stars:>1", "open-models"),
    ("power grid foundation model stars:>1", "open-models"),
]

ORGS = [
    ("NREL", "track-1"),
    ("NatLabRockies", "track-1"),
    ("NREL-Sienna", "track-1"),
    ("Sienna-Platform", "track-1"),
    ("LBNL-ETA", "track-3"),
    ("lbl-srg", "track-3"),
    ("pnnl", "track-3"),
    ("GRIDAPPSD", "track-3"),
    ("GMLC-TDC", "track-3"),
    ("ANL-CEEESA", "track-1"),
    ("argonne-lcf", "track-1"),
    ("ORNL", "track-1"),
    ("sandialabs", "track-1"),
    ("idaholab", "track-1"),
    ("lanl-ansi", "track-1"),
    ("PyPSA", "track-1"),
    ("oemof", "track-1"),
    ("calliope-project", "track-1"),
    ("powsybl", "track-3"),
    ("Grid2op", "track-3"),
    ("LF-Energy", "track-3"),
    ("OpenSTEF", "track-3"),
    ("citylearn-project", "track-3"),
    ("e2nIEE", "track-1"),
    ("PowerGridModel", "track-3"),
    ("dss-extensions", "track-1"),
    ("CURENT", "track-3"),
    ("MOSSLab-MIT", "track-1"),
    ("Power-Agent", "track-1"),
    ("HazyResearch", "track-2"),
    ("ml-energy", "track-2"),
    ("mit-han-lab", "track-2"),
    ("mlco2", "track-2"),
    ("sustainable-computing-io", "track-2"),
    ("Green-Software-Foundation", "track-2"),
    ("mlcommons", "track-2"),
    ("google-research", "open-models"),
    ("amazon-science", "open-models"),
    ("SalesforceAIResearch", "open-models"),
    ("ibm-granite", "open-models"),
    ("microsoft", "open-models"),
    ("ETH-PBL", "track-1"),
    ("DESL-EPFL", "track-1"),
    ("TUDelft-DataDrivenControl", "track-3"),
    ("DTU-Wind-and-Energy-Systems", "track-1"),
    ("ImperialCollegeLondon", "track-1"),
    ("KAUST-KSL", "track-3"),
    ("climatechange-ai", "track-3"),
    ("CCI-MIT", "track-1"),
    ("breakthrough-energy", "track-1"),
    ("OpenEnergyPlatform", "track-1"),
    ("openmod", "track-1"),
    ("FlexMeasures", "track-3"),
    ("openleadr", "track-3"),
    ("EVerest", "track-3"),
    ("citrineos", "track-3"),
    ("gridstatus", "track-3"),
    ("Nixtla", "track-3"),
    ("awslabs", "open-models"),
    ("thuml", "open-models"),
    ("Time-MoE", "open-models"),
    ("amazon-science", "open-models"),
    ("google", "track-2"),
    ("vllm-project", "track-2"),
    ("ggml-org", "track-2"),
    ("huggingface", "track-2"),
    ("pytorch", "track-2"),
    ("NVIDIA", "track-2"),
    ("intel", "track-2"),
    ("apple", "track-2"),
    ("ml-explore", "track-2"),
    ("QwenLM", "track-2"),
    ("meta-llama", "track-2"),
    ("EleutherAI", "track-2"),
    ("Dao-AILab", "track-2"),
    ("IST-DASLab", "track-2"),
    ("casper-hansen", "track-2"),
    ("AutoGPTQ", "track-2"),
    ("bitsandbytes-foundation", "track-2"),
    ("hubblo-org", "track-2"),
    ("powerapi-ng", "track-2"),
    ("cloud-carbon-footprint", "track-2"),
    ("HewlettPackard", "track-2"),
    ("ugr-sail", "track-3"),
    ("ibpsa", "track-3"),
    ("pvlib", "track-3"),
    ("NREL-Distribution-Suite", "track-3"),
    ("power-grid-lib", "track-1"),
    ("MATPOWER", "track-1"),
    ("jump-dev", "track-1"),
    ("coin-or", "track-1"),
    ("ERGO-Code", "track-1"),
    ("cvxpy", "track-1"),
    ("Pyomo", "track-1"),
    ("GenXProject", "track-1"),
    ("ReEDS-Model", "track-1"),
    ("grid-parity-exchange", "track-1"),
    ("GridMod", "track-3"),
    ("tamu-engineering-research", "track-1"),
    ("electricitymaps", "track-2"),
    ("open-meteo", "track-3"),
    ("OpenFAST", "track-3"),
    ("WISDEM", "track-3"),
    ("pybamm-team", "track-3"),
    ("catalyst-cooperative", "track-3"),
    ("RWTH-IAEW", "track-1"),
    ("sogno-platform", "track-3"),
    ("dynawo", "track-3"),
    ("OpenIPSL", "track-3"),
    ("modelica-3rdparty", "track-3"),
    ("GMLC-TDC", "track-3"),
    ("FNCS", "track-3"),
    ("VOLTTRON", "track-3"),
    ("gridlab-d", "track-3"),
    ("arras-energy", "track-3"),
    ("energnn", "track-1"),
    ("gridfm", "open-models"),
    ("aistairc", "open-models"),
    ("ServiceNow", "open-models"),
    ("Datadog", "open-models"),
    ("NX-AI", "open-models"),
    ("time-series-foundation-models", "open-models"),
    ("Maple728", "open-models"),
    ("amazon-science", "open-models"),
    ("awslabs", "open-models"),
    ("Nixtla", "open-models"),
    ("unit8co", "track-3"),
    ("sktime", "track-3"),
    ("facebook", "track-3"),
    ("ourownstory", "track-3"),
    ("google-research", "open-models"),
    ("google-deepmind", "open-models"),
    ("microsoft", "track-2"),
    ("microsoft", "open-models"),
    ("StanfordASL", "track-3"),
    ("Stanford-NavLab", "track-3"),
    ("Stanford-ILIAD", "track-3"),
    ("HazyResearch", "track-2"),
    ("scalingintelligence", "track-2"),
    ("stanford-futuredata", "track-2"),
    ("mlresearch", "track-2"),
    ("ucbrise", "track-2"),
    ("sky-computing", "track-2"),
    ("sgl-project", "track-2"),
    ("InternLM", "track-2"),
    ("mlc-ai", "track-2"),
    ("unslothai", "track-2"),
    ("Mozilla-Ocho", "track-2"),
    ("abetlen", "track-2"),
    ("ollama", "track-2"),
    ("nomic-ai", "track-2"),
    ("mudler", "track-2"),
    ("ggerganov", "track-2"),
    ("TimDettmers", "track-2"),
    ("mit-han-lab", "track-2"),
    ("SqueezeAILab", "track-2"),
    ("FMInference", "track-2"),
    ("FasterDecoding", "track-2"),
    ("SafeAILab", "track-2"),
    ("princeton-nlp", "track-2"),
    ("locuslab", "track-1"),
    ("locuslab", "track-2"),
    ("ZicoKolter", "track-1"),
    ("bamos", "track-1"),
    ("facebookresearch", "track-2"),
    ("deepspeedai", "track-2"),
    ("hpcaitech", "track-2"),
    ("NVIDIA", "track-2"),
    ("ROCm", "track-2"),
    ("openvinotoolkit", "track-2"),
    ("intel", "track-2"),
    ("apache", "track-2"),
    ("tensorflow", "track-2"),
    ("google", "track-2"),
    ("ARM-software", "track-2"),
    ("pytorch", "track-2"),
    ("huggingface", "track-2"),
    ("mlcommons", "track-2"),
    ("Green-Software-Foundation", "track-2"),
    ("thegreenwebfoundation", "track-2"),
    ("Boavizta", "track-2"),
    ("mlco2", "track-2"),
    ("Breakend", "track-2"),
    ("lfwa", "track-2"),
    ("sb-ai-lab", "track-2"),
    ("climatechange-ai", "track-3"),
    ("climatechange-ai", "track-1"),
    ("CCI-MIT", "track-3"),
    ("L2RPN", "track-3"),
    ("rte-france", "track-3"),
    ("Artelys", "track-3"),
    ("chalearn", "track-3"),
    ("enlite-ai", "track-3"),
    ("FraunhoferIEE", "track-3"),
    ("Fraunhofer-IEE", "track-3"),
    ("UniKassel", "track-3"),
    ("e2nIEE", "track-3"),
    ("Team-Nando", "track-1"),
    ("Power-Systems-Optimization-Course", "track-1"),
    ("lanl-ansi", "track-1"),
    ("ccoffrin", "track-1"),
    ("ANL-CEEESA", "track-1"),
    ("pnnl", "track-1"),
    ("ORNL", "track-1"),
    ("ExascaleComputingProject", "track-1"),
    ("LLNL", "track-1"),
    ("LLNL", "track-2"),
    ("NREL", "track-2"),
    ("NREL", "track-3"),
    ("NatLabRockies", "track-2"),
    ("NatLabRockies", "track-3"),
    ("LBNL-ETA", "track-1"),
    ("lbl-hub", "track-1"),
    ("pnnl", "track-2"),
    ("sandialabs", "track-3"),
    ("idaholab", "track-3"),
    ("ORNL", "track-3"),
    ("ANL-CEEESA", "track-3"),
    ("argonne-lcf", "track-2"),
    ("mit-han-lab", "track-2"),
    ("MIT-HAN-LAB", "track-2"),
    ("eems-mit", "track-2"),
    ("StanfordVL", "track-2"),
    ("stanfordnlp", "track-2"),
    ("stanford-crfm", "track-2"),
    ("HazyResearch", "open-models"),
    ("BerkeleyLearnVerify", "track-1"),
    ("Caltech-IPD", "track-3"),
    ("caltech-netlab", "track-3"),
    ("ETH-PBL", "track-3"),
    ("EPFL-LCAV", "track-3"),
    ("tudelft", "track-1"),
    ("tudelft-cda-lab", "track-3"),
    ("DTUWindEnergy", "track-3"),
    ("DTU-Compute", "track-3"),
    ("imperialcollegelondon", "track-3"),
    ("ImperialCollegeLondon", "track-3"),
    ("KAUST-Visual-Computing", "track-3"),
    ("kaust-es", "track-3"),
    ("tsinghua-fib-lab", "open-models"),
    ("thuml", "track-3"),
    ("tsinghua-ml", "open-models"),
    ("OpenEnergyPlatform", "track-3"),
    ("openmod-initiative", "track-1"),
    ("G-PST", "track-1"),
    ("ESIG", "track-1"),
    ("energy-systems-integration", "track-1"),
    ("gpst", "track-3"),
]

REL_TRACK1 = re.compile(r"power|grid|opf|unit.?commit|dispatch|solver|optim|julia|pandapower|matpower|pypower|pypsa|load.?flow|state.?estim|hosting", re.I)
REL_TRACK2 = re.compile(r"energy|power|watt|joule|carbon|quant|infer|llm|gpu|efficien|green|datacenter|data.?center|serving|token", re.I)
REL_TRACK3 = re.compile(r"grid|energy|demand|forecast|load|der|vpp|microgrid|battery|ev|charg|reinforc|gym|smart|flexib|openadr|ocpp|building|solar|wind", re.I)
REL_OPEN = re.compile(r"time.?series|forecast|foundation|chronos|timesfm|moirai|grid|power|load|energy|opf", re.I)


def relevant(track, name, desc, topics):
    blob = " ".join([name or "", desc or "", " ".join(topics or [])])
    if track == "track-1":
        return bool(REL_TRACK1.search(blob))
    if track == "track-2":
        return bool(REL_TRACK2.search(blob))
    if track == "track-3":
        return bool(REL_TRACK3.search(blob))
    return bool(REL_OPEN.search(blob))


def mine_github_search():
    SOURCES.append("GitHub search API: topics and query variants")
    searches = 0
    for topic, track in TOPICS:
        for page in (1, 2):
            q = urllib.parse.quote(f"topic:{topic}")
            data = gh_json(f"search/repositories?q={q}&sort=stars&order=desc&per_page=100&page={page}")
            searches += 1
            time.sleep(2.1)
            if not data:
                continue
            for it in data.get("items") or []:
                if it.get("fork"):
                    continue
                name = it["full_name"]
                desc = it.get("description") or ""
                stars = it.get("stargazers_count") or 0
                if stars < 3 and not desc:
                    continue
                if topic == "reinforcement-learning" and not REL_TRACK3.search(name + " " + desc):
                    continue
                if not relevant(track, name, desc, it.get("topics") or []):
                    continue
                add({
                    "track": track, "category": "repo", "name": it["name"],
                    "url": it["html_url"], "author": it["owner"]["login"],
                    "license": ((it.get("license") or {}) or {}).get("spdx_id") or "",
                    "stars": stars, "description": (desc or name) + f". Useful for {track}.",
                    "github_id": name, "source": f"github-topic:{topic}",
                })
            if (data.get("total_count") or 0) <= page * 100:
                break
    for query, track in QUERIES:
        q = urllib.parse.quote(query)
        data = gh_json(f"search/repositories?q={q}&sort=stars&order=desc&per_page=50&page=1")
        searches += 1
        time.sleep(2.1)
        if not data:
            continue
        for it in data.get("items") or []:
            if it.get("fork"):
                continue
            name = it["full_name"]
            desc = it.get("description") or ""
            if not relevant(track, name, desc, it.get("topics") or []):
                continue
            add({
                "track": track, "category": "repo", "name": it["name"],
                "url": it["html_url"], "author": it["owner"]["login"],
                "license": ((it.get("license") or {}) or {}).get("spdx_id") or "",
                "stars": it.get("stargazers_count"),
                "description": (desc or name) + f". Useful for {track}.",
                "github_id": name, "source": f"github-query:{query}",
            })
    print("github searches", searches, "cands", len(CANDS), flush=True)


def mine_orgs():
    SOURCES.append("GitHub org listings: national labs, universities, LF Energy, model orgs")
    seen_org = set()
    for org, track in ORGS:
        key = (org.lower(), track)
        if key in seen_org:
            continue
        seen_org.add(key)
        # list up to 100 repos
        data = gh_json(f"orgs/{org}/repos?per_page=100&sort=updated&type=public")
        if data is None:
            data = gh_json(f"users/{org}/repos?per_page=100&sort=updated&type=public")
        if not isinstance(data, list):
            continue
        for it in data:
            if it.get("fork"):
                continue
            name = it["full_name"]
            desc = it.get("description") or ""
            stars = it.get("stargazers_count") or 0
            if stars < 2 and not desc:
                continue
            if not relevant(track, name, desc, it.get("topics") or []):
                # keep high-star org repos even if description is thin
                if stars < 20:
                    continue
            add({
                "track": track, "category": "repo", "name": it["name"],
                "url": it["html_url"], "author": org,
                "license": ((it.get("license") or {}) or {}).get("spdx_id") or "",
                "stars": stars,
                "description": (desc or name) + f". From {org}. Useful for {track}.",
                "github_id": name, "source": f"github-org:{org}",
            })
        time.sleep(0.15)
    print("after orgs cands", len(CANDS), flush=True)


def mine_hf():
    SOURCES.append("Hugging Face model and dataset search")
    model_queries = [
        ("energy", "track-2"), ("load forecasting", "open-models"), ("electricity", "open-models"),
        ("power grid", "open-models"), ("solar", "open-models"), ("wind", "open-models"),
        ("time series", "open-models"), ("chronos", "open-models"), ("timesfm", "open-models"),
        ("moirai", "open-models"), ("opf", "open-models"), ("grid", "open-models"),
        ("quantized", "track-2"), ("gguf", "track-2"), ("awq", "track-2"),
        ("small language model", "track-2"), ("efficient", "track-2"),
    ]
    for q, track in model_queries:
        url = "https://huggingface.co/api/models?search=" + urllib.parse.quote(q) + "&limit=40&sort=downloads&direction=-1"
        try:
            items = http_json(url)
        except Exception as e:
            print("hf models fail", q, e)
            continue
        for it in items:
            mid = it.get("id") or it.get("modelId")
            if not mid or "/" not in mid:
                continue
            tags = it.get("tags") or []
            lic = ""
            for t in tags:
                if str(t).startswith("license:"):
                    lic = t.split(":", 1)[1]
            add({
                "track": track, "category": "model", "name": mid,
                "url": f"https://huggingface.co/{mid}",
                "author": it.get("author") or mid.split("/")[0],
                "license": lic, "stars": it.get("likes"),
                "description": f"Hugging Face model {mid}. Useful for {track}.",
                "source": f"hf-model:{q}",
            })
        time.sleep(0.2)
    ds_queries = [
        ("electricity load", "track-3"), ("energy", "track-3"), ("power grid", "open-models"),
        ("opf", "open-models"), ("solar", "track-3"), ("wind", "track-3"),
        ("smart meter", "track-3"), ("building energy", "track-3"),
        ("gpu power", "track-2"), ("mlperf", "track-2"), ("carbon", "track-2"),
        ("time series", "open-models"), ("demand", "track-3"),
    ]
    for q, track in ds_queries:
        url = "https://huggingface.co/api/datasets?search=" + urllib.parse.quote(q) + "&limit=30&sort=downloads&direction=-1"
        try:
            items = http_json(url)
        except Exception as e:
            print("hf ds fail", q, e)
            continue
        for it in items:
            did = it.get("id")
            if not did:
                continue
            tags = it.get("tags") or []
            lic = ""
            for t in tags:
                if str(t).startswith("license:"):
                    lic = t.split(":", 1)[1]
            add({
                "track": track, "category": "dataset", "name": did,
                "url": f"https://huggingface.co/datasets/{did}",
                "author": it.get("author") or did.split("/")[0],
                "license": lic, "stars": it.get("likes"),
                "description": f"Hugging Face dataset {did}. Useful for {track}.",
                "source": f"hf-dataset:{q}",
            })
        time.sleep(0.2)
    print("after hf cands", len(CANDS), flush=True)


def mine_arxiv():
    SOURCES.append("arXiv API: eess.SY and cs.LG power/grid/energy 2023-2026")
    queries = [
        ("cat:eess.SY AND (abs:learning OR abs:neural OR abs:reinforcement)", "track-1"),
        ("cat:eess.SY AND (abs:optimal power flow OR abs:unit commitment)", "track-1"),
        ("cat:eess.SY AND (abs:reinforcement learning OR abs:demand response)", "track-3"),
        ("cat:cs.LG AND (abs:power grid OR abs:optimal power flow OR abs:smart grid)", "track-1"),
        ("cat:cs.LG AND (abs:load forecasting OR abs:electricity)", "track-3"),
        ("cat:cs.LG AND (abs:energy consumption OR abs:quantization) AND abs:language model", "track-2"),
        ("abs:foundation model AND (abs:power grid OR abs:time series)", "open-models"),
        ("abs:intelligence per watt OR abs:LLM inference energy", "track-2"),
        ("cat:eess.SY AND abs:hosting capacity", "track-1"),
        ("cat:eess.SY AND abs:state estimation", "track-1"),
    ]
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for q, track in queries:
        for start in (0, 50, 100):
            url = (
                "http://export.arxiv.org/api/query?search_query="
                + urllib.parse.quote(q)
                + f"&start={start}&max_results=50&sortBy=submittedDate&sortOrder=descending"
            )
            try:
                xml = http_text(url, timeout=60)
            except Exception as e:
                print("arxiv fail", q, e)
                break
            root = ET.fromstring(xml)
            entries = root.findall("a:entry", ns)
            if not entries:
                break
            for e in entries:
                aid = e.find("a:id", ns).text.split("/abs/")[-1]
                aid_base = aid.split("v")[0]
                title = " ".join((e.find("a:title", ns).text or "").split())
                authors = [a.find("a:name", ns).text for a in e.findall("a:author", ns)]
                year = (e.find("a:published", ns).text or "")[:4]
                if year and year < "2020":
                    continue
                summary = " ".join((e.find("a:summary", ns).text or "").split())[:220]
                add({
                    "track": track, "category": "paper", "name": title,
                    "url": f"https://arxiv.org/abs/{aid_base}",
                    "author": ", ".join(authors[:8]) + (" et al." if len(authors) > 8 else ""),
                    "license": "arXiv", "stars": None, "year": int(year) if year.isdigit() else None,
                    "description": f"{year}. {summary}",
                    "source": f"arxiv:{q[:40]}",
                })
            time.sleep(3.1)
    print("after arxiv cands", len(CANDS), flush=True)


def mine_semantic_scholar():
    SOURCES.append("Semantic Scholar Graph API")
    queries = [
        ("optimal power flow machine learning", "track-1"),
        ("unit commitment deep learning", "track-1"),
        ("power grid reinforcement learning", "track-3"),
        ("electricity load forecasting foundation model", "open-models"),
        ("large language model inference energy", "track-2"),
        ("carbon aware computing", "track-2"),
        ("demand response reinforcement learning", "track-3"),
        ("power system foundation model", "open-models"),
    ]
    for q, track in queries:
        url = (
            "https://api.semanticscholar.org/graph/v1/paper/search?query="
            + urllib.parse.quote(q)
            + "&limit=40&fields=title,year,authors,url,externalIds,abstract,venue"
        )
        try:
            data = http_json(url, timeout=40)
        except Exception as e:
            print("s2 fail", q, e)
            time.sleep(3)
            continue
        for p in data.get("data") or []:
            title = p.get("title") or ""
            year = p.get("year")
            if year and year < 2019:
                continue
            authors = ", ".join(a.get("name") for a in (p.get("authors") or [])[:8])
            ext = p.get("externalIds") or {}
            if ext.get("ArXiv"):
                link = f"https://arxiv.org/abs/{ext['ArXiv']}"
            elif p.get("url"):
                link = p["url"]
            else:
                continue
            abstract = (p.get("abstract") or "")[:220]
            add({
                "track": track, "category": "paper", "name": title,
                "url": link, "author": authors or "Unknown",
                "license": "", "stars": None, "year": year,
                "description": f"{year or ''}. {abstract or title}",
                "source": f"semantic-scholar:{q}",
            })
        time.sleep(3.2)
    print("after s2 cands", len(CANDS), flush=True)


def mine_paperswithcode():
    SOURCES.append("Papers with Code search pages and paper API")
    queries = [
        ("optimal power flow", "track-1"),
        ("unit commitment", "track-1"),
        ("power grid reinforcement", "track-3"),
        ("load forecasting", "track-3"),
        ("time series forecasting", "open-models"),
        ("quantization", "track-2"),
        ("energy efficient inference", "track-2"),
    ]
    for q, track in queries:
        # HTML search
        try:
            html = http_text("https://paperswithcode.com/search?q_meta=&q_type=&q=" + urllib.parse.quote(q))
        except Exception as e:
            print("pwc html fail", q, e)
            html = ""
        for m in re.finditer(r'href="(/paper/[^"]+)"', html):
            path = m.group(1)
            add({
                "track": track, "category": "paper",
                "name": path.split("/")[-1].replace("-", " "),
                "url": "https://paperswithcode.com" + path,
                "author": "Papers with Code listing",
                "license": "", "stars": None,
                "description": f"Papers with Code entry related to {q}.",
                "source": f"paperswithcode:{q}",
            })
        # API
        try:
            data = http_json("https://paperswithcode.com/api/v1/papers/?q=" + urllib.parse.quote(q) + "&items_per_page=30")
            for p in data.get("results") or []:
                title = p.get("title") or ""
                url = p.get("url_abs") or p.get("paper_url") or ""
                if p.get("arxiv_id"):
                    url = f"https://arxiv.org/abs/{p['arxiv_id']}"
                if not url:
                    continue
                authors = p.get("authors") or []
                if isinstance(authors, list):
                    authors = ", ".join(authors[:8])
                add({
                    "track": track, "category": "paper", "name": title,
                    "url": url, "author": authors or "Papers with Code",
                    "license": "", "stars": None,
                    "description": (p.get("abstract") or title)[:220],
                    "source": f"paperswithcode-api:{q}",
                })
                # code repos
                # skip nested fetch to save time
        except Exception as e:
            print("pwc api fail", q, e)
        time.sleep(0.5)
    print("after pwc cands", len(CANDS), flush=True)


def mine_zenodo_openei():
    SOURCES.append("Zenodo API and OpenEI / data.openei.org")
    for q, track in [
        ("optimal power flow", "track-1"),
        ("unit commitment", "track-1"),
        ("smart grid", "track-3"),
        ("electricity load", "track-3"),
        ("power grid dataset", "open-models"),
        ("GPU power LLM", "track-2"),
    ]:
        url = "https://zenodo.org/api/records?q=" + urllib.parse.quote(q) + "&size=20&sort=mostviewed"
        try:
            data = http_json(url)
        except Exception as e:
            print("zenodo fail", q, e)
            continue
        for hit in (data.get("hits") or {}).get("hits") or []:
            meta = hit.get("metadata") or {}
            title = meta.get("title") or ""
            creators = ", ".join(c.get("name") for c in (meta.get("creators") or [])[:6])
            link = (hit.get("links") or {}).get("self_html") or hit.get("links", {}).get("html")
            if not link:
                recid = hit.get("id")
                link = f"https://zenodo.org/records/{recid}" if recid else ""
            if not link:
                continue
            add({
                "track": track, "category": "dataset", "name": title[:120],
                "url": link, "author": creators or "Zenodo",
                "license": ((meta.get("license") or {}) or {}).get("id") or "",
                "stars": None,
                "description": (meta.get("description") or title)[:220].replace("<p>", "").replace("</p>", " "),
                "source": f"zenodo:{q}",
            })
        time.sleep(0.4)
    # OpenEI search pages
    for q, track in [("power flow", "track-1"), ("load", "track-3"), ("solar", "track-3"), ("wind", "track-3")]:
        try:
            html = http_text("https://data.openei.org/search?q=" + urllib.parse.quote(q))
        except Exception as e:
            print("openei fail", q, e)
            continue
        for m in re.finditer(r'href="(/submissions/\d+)"', html):
            path = m.group(1)
            add({
                "track": track, "category": "dataset",
                "name": f"OpenEI {path}",
                "url": "https://data.openei.org" + path,
                "author": "OpenEI / NREL",
                "license": "", "stars": None,
                "description": f"OpenEI dataset submission related to {q}.",
                "source": f"openei:{q}",
            })
        time.sleep(0.4)
    print("after zenodo/openei cands", len(CANDS), flush=True)


def mine_awesome_and_registries():
    SOURCES.append("Transitive awesome lists and open-data registries")
    lists = [
        "https://raw.githubusercontent.com/sindresorhus/awesome/main/readme.md",
        "https://raw.githubusercontent.com/Hannibal046/Awesome-LLM/main/README.md",
        "https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/main/README.md",
        "https://raw.githubusercontent.com/RUCAIBox/LLMSurvey/main/README.md",
        "https://raw.githubusercontent.com/Hannibal046/Awesome-LLM-Compression/main/README.md",
        "https://raw.githubusercontent.com/horseee/Awesome-Efficient-LLM/main/README.md",
        "https://raw.githubusercontent.com/pprp/Awesome-LLM-Compression/main/README.md",
        "https://raw.githubusercontent.com/Eclipsess/Awesome-Efficient-Arch/main/README.md",
        "https://raw.githubusercontent.com/AIoT-MLSys-Lab/Efficient-LLMs-Survey/main/README.md",
        "https://raw.githubusercontent.com/mgramin/awesome-db-tools/master/README.md",
        "https://raw.githubusercontent.com/protontypes/open-sustainable-technology/main/README.md",
        "https://raw.githubusercontent.com/huggingface/awesome-huggingface/main/README.md",
        "https://raw.githubusercontent.com/Hannibal046/Awesome-LLM-Inference/main/README.md",
        "https://raw.githubusercontent.com/DefTruth/Awesome-LLM-Inference/main/README.md",
        "https://raw.githubusercontent.com/xlite-dev/Awesome-LLM-Inference/main/README.md",
        "https://raw.githubusercontent.com/ggerganov/whisper.cpp/master/README.md",
        "https://raw.githubusercontent.com/Hannibal046/Awesome-LLM-Quantization/main/README.md",
        "https://raw.githubusercontent.com/HuangOwen/Awesome-LLM-Compression/main/README.md",
        "https://raw.githubusercontent.com/pprp/Awesome-Quantization-Papers/main/README.md",
        "https://raw.githubusercontent.com/mikeroyal/Green-Software-Foundation-Guide/main/README.md",
        "https://raw.githubusercontent.com/Green-Software-Foundation/awesome-green-software/main/README.md",
        "https://raw.githubusercontent.com/protontypes/open-sustainable-technology/main/README.md",
        "https://raw.githubusercontent.com/academic/awesome-datascience/master/README.md",
        "https://raw.githubusercontent.com/jbhuang0604/awesome-computer-vision/master/README.md",
        "https://raw.githubusercontent.com/terryum/awesome-deep-learning-papers/master/README.md",
        "https://raw.githubusercontent.com/ChristosChristofidis/awesome-deep-learning/master/README.md",
        "https://raw.githubusercontent.com/josephmisiti/awesome-machine-learning/master/README.md",
        "https://raw.githubusercontent.com/ujjwalkarn/Machine-Learning-Tutorials/master/README.md",
        "https://raw.githubusercontent.com/awesomedata/awesome-public-datasets/master/README.rst",
        "https://raw.githubusercontent.com/caesar0301/awesome-public-datasets/master/README.rst",
        "https://raw.githubusercontent.com/energy-modelling-toolkit/energy-modelling-toolkit.github.io/master/README.md",
        "https://raw.githubusercontent.com/PyPSA/pypsa/master/README.md",
        "https://raw.githubusercontent.com/openmod/openmod-wiki/master/README.md",
        "https://raw.githubusercontent.com/Grid2op/grid2op/master/README.md",
        "https://raw.githubusercontent.com/DHI/tsod/master/README.md",
        "https://raw.githubusercontent.com/MaxBenChrist/awesome_time_series_in_python/master/README.md",
        "https://raw.githubusercontent.com/bifeng/awesome-time-series-papers/master/README.md",
        "https://raw.githubusercontent.com/qingsongedu/time-series-transformers-review/main/README.md",
        "https://raw.githubusercontent.com/thuml/Time-Series-Library/main/README.md",
        "https://raw.githubusercontent.com/decisionintelligence/TFB/main/README.md",
        "https://raw.githubusercontent.com/GestaltCogTeam/BasicTS/master/README.md",
        "https://raw.githubusercontent.com/VEWOXIC/awesome-building-energy-management/main/README.md",
        "https://raw.githubusercontent.com/yandex-research/tabm/main/README.md",
        "https://raw.githubusercontent.com/AI4Finance-Foundation/Awesome-TimeSeries-SpatioTemporal-Diffusion-Model/main/README.md",
        "https://raw.githubusercontent.com/lxxue/awesome-time-series-papers/master/README.md",
        "https://raw.githubusercontent.com/qingsongedu/Awesome-TimeSeries-SpatioTemporal-Diffusion-Model/main/README.md",
        "https://raw.githubusercontent.com/xinychen/awesome-latex-drawing/master/README.md",
        "https://raw.githubusercontent.com/faroit/awesome-python-scientific-audio/master/README.md",
        "https://raw.githubusercontent.com/ml-tooling/best-of-ml-python/main/README.md",
        "https://raw.githubusercontent.com/EthicalML/awesome-production-machine-learning/master/README.md",
        "https://raw.githubusercontent.com/visenger/awesome-mlops/master/README.md",
        "https://raw.githubusercontent.com/kelvins/awesome-mlops/master/README.md",
        "https://raw.githubusercontent.com/eugeneyan/open-llms/main/README.md",
        "https://raw.githubusercontent.com/Hannibal046/Awesome-LLM/main/README.md",
        "https://raw.githubusercontent.com/underlines/awesome-ml/master/README.md",
        "https://raw.githubusercontent.com/ujjwalkarn/DataSciencePython/master/README.md",
        "https://raw.githubusercontent.com/academic/awesome-datascience/master/README.md",
        "https://raw.githubusercontent.com/awesomedata/awesome-public-datasets/master/README.rst",
        "https://raw.githubusercontent.com/jdorfman/awesome-json-datasets/master/README.md",
        "https://raw.githubusercontent.com/public-apis/public-apis/master/README.md",
        "https://raw.githubusercontent.com/n0shake/Public-APIs/master/README.md",
        "https://raw.githubusercontent.com/toddmotto/public-apis/master/README.md",
        "https://raw.githubusercontent.com/Kaggle/kaggle-api/master/README.md",
        "https://raw.githubusercontent.com/owid/energy-data/master/README.md",
        "https://raw.githubusercontent.com/owid/co2-data/master/README.md",
        "https://raw.githubusercontent.com/owid/owid-datasets/master/README.md",
        "https://raw.githubusercontent.com/owid/energy-data/master/README.md",
        "https://raw.githubusercontent.com/owid/co2-data/master/README.md",
        "https://raw.githubusercontent.com/owid/owid-datasets/master/README.md",
        "https://raw.githubusercontent.com/owid/energy-data/master/README.md",
    ]
    # unique
    seen = set()
    gh_re = re.compile(r"https://github.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
    for url in lists:
        if url in seen:
            continue
        seen.add(url)
        try:
            text = http_text(url, timeout=30)
        except Exception:
            continue
        for m in gh_re.findall(text):
            gid = m.split("github.com/")[-1]
            if gid.lower() in SEEN_GH:
                continue
            # assign track by keywords
            blob = gid.lower()
            if any(k in blob for k in ["quant", "infer", "llm", "vllm", "llama", "carbon", "energy-effic", "green"]):
                track = "track-2"
            elif any(k in blob for k in ["forecast", "time-series", "chronos", "timesfm", "moirai"]):
                track = "open-models"
            elif any(k in blob for k in ["grid2op", "demand", "microgrid", "ev", "flex", "citylearn"]):
                track = "track-3"
            elif any(k in blob for k in ["power", "opf", "pypsa", "pandapower", "optim", "grid"]):
                track = "track-1"
            else:
                continue
            add({
                "track": track, "category": "repo", "name": gid.split("/")[-1],
                "url": m.rstrip("/"), "author": gid.split("/")[0],
                "license": "", "stars": None,
                "description": f"Repository linked from a public awesome list. Useful for {track}.",
                "github_id": gid, "source": "awesome-transitive",
            })
        time.sleep(0.15)
    # registries
    registries = [
        ("https://registry.opendata.aws/", "track-3", "AWS Open Data Registry"),
        ("https://cloud.google.com/datasets", "track-3", "Google Cloud Public Datasets"),
        ("https://github.com/awslabs/open-data-registry", "track-3", "AWS Open Data Registry repo"),
        ("https://registry.opendata.aws/nrel-pds-nsrdb/", "track-3", "NREL NSRDB"),
        ("https://registry.opendata.aws/nrel-pds-wtk/", "track-3", "NREL WTK"),
        ("https://registry.opendata.aws/nrel-pds-dsgrid/", "track-3", "NREL dsgrid"),
        ("https://www.kaggle.com/datasets?search=electricity+load", "track-3", "Kaggle electricity load search"),
        ("https://www.kaggle.com/datasets?search=smart+grid", "track-3", "Kaggle smart grid search"),
        ("https://www.kaggle.com/competitions?search=energy", "track-3", "Kaggle energy competitions"),
        ("https://www.kaggle.com/datasets?search=gpu+power", "track-2", "Kaggle GPU power search"),
        ("https://mlcommons.org/benchmarks/inference-datacenter/", "track-2", "MLPerf Inference"),
        ("https://mlcommons.org/benchmarks/power/", "track-2", "MLPerf Power"),
        ("https://ml.energy/leaderboard/", "track-2", "ML.ENERGY leaderboard"),
        ("https://huggingface.co/spaces/AIEnergyScore/Leaderboard", "track-2", "AI Energy Score leaderboard"),
        ("https://github.com/mlcommons/inference_results_v4.1", "track-2", "MLPerf inference results"),
        ("https://github.com/mlcommons/inference_results_v5.0", "track-2", "MLPerf inference results v5"),
        ("https://github.com/mlcommons/power", "track-2", "MLPerf power"),
        ("https://zenodo.org/search?q=optimal%20power%20flow", "track-1", "Zenodo OPF search"),
        ("https://gpst.energy/", "track-1", "G-PST Consortium"),
        ("https://www.esig.energy/", "track-1", "Energy Systems Integration Group"),
        ("https://www.climatechange.ai/papers", "track-3", "Climate Change AI papers"),
        ("https://www.climatechange.ai/events", "track-3", "Climate Change AI events"),
        ("https://neurips.cc/virtual/2024/workshop/84720", "track-3", "NeurIPS climate workshop pointer"),
        ("https://www.lfenergy.org/projects/", "track-3", "LF Energy projects"),
        ("https://wiki.openmod-initiative.org/wiki/Open_Models", "track-1", "openmod models"),
        ("https://openmod-initiative.org/", "track-1", "openmod"),
        ("https://data.openei.org/", "track-3", "OpenEI data"),
        ("https://data.nrel.gov/", "track-3", "NREL data catalog"),
        ("https://www.osti.gov/", "track-1", "DOE OSTI"),
        ("https://github.com/NREL", "track-1", "NREL GitHub"),
        ("https://github.com/NatLabRockies", "track-1", "NatLabRockies GitHub"),
        ("https://github.com/pnnl", "track-3", "PNNL GitHub"),
        ("https://github.com/LBNL-ETA", "track-3", "LBNL ETA GitHub"),
        ("https://github.com/ORNL", "track-1", "ORNL GitHub"),
        ("https://github.com/sandialabs", "track-1", "Sandia GitHub"),
        ("https://github.com/idaholab", "track-1", "INL GitHub"),
        ("https://github.com/ANL-CEEESA", "track-1", "ANL CEEESA GitHub"),
        ("https://github.com/lanl-ansi", "track-1", "LANL ANSI GitHub"),
    ]
    for url, track, name in registries:
        cat = "community" if any(x in url for x in ["github.com/NREL", "github.com/pnnl", "github.com/ORNL", "github.com/sandia", "github.com/idaho", "github.com/ANL", "github.com/lanl", "github.com/NatLab", "github.com/LBNL", "lfenergy", "openmod", "gpst", "esig", "climatechange", "neurips"]) else "dataset"
        if "kaggle.com" in url or "mlcommons" in url or "ml.energy" in url or "Leaderboard" in url:
            cat = "community" if "search" in url or "competitions" in url else "dataset"
        add({
            "track": track, "category": cat, "name": name, "url": url,
            "author": name, "license": "", "stars": None,
            "description": f"Public registry or catalog: {name}.",
            "source": "registry",
        })
    print("after awesome/registries cands", len(CANDS), flush=True)


def main():
    mine_github_search()
    mine_orgs()
    mine_hf()
    mine_arxiv()
    mine_semantic_scholar()
    mine_paperswithcode()
    mine_zenodo_openei()
    mine_awesome_and_registries()
    (OUT / "candidates.json").write_text(json.dumps(CANDS, indent=1, ensure_ascii=False))
    (OUT / "sources.json").write_text(json.dumps(SOURCES, indent=1))
    from collections import Counter
    print("TOTAL CANDS", len(CANDS))
    print(Counter(c["category"] for c in CANDS))
    print(Counter(c["track"] for c in CANDS))


if __name__ == "__main__":
    main()
