#!/usr/bin/env python3
"""Filter pass-2 candidates, merge parallel-search resources, enrich, link-check."""
from __future__ import annotations

import concurrent.futures as cf
import csv
import json
import re
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path("/workspace")
CAT_PATH = ROOT / "hack-2" / "catalog.json"
CANDS = json.loads(Path("/tmp/hack2-pass2/candidates.json").read_text())
EXISTING = json.loads(CAT_PATH.read_text())
UA = "Mozilla/5.0 (compatible; energy-hack-catalog/2.0; research)"

TRACK_MAP = {
    "Track 1: Grid algorithms": "track-1",
    "Track 2: Intelligence per Joule": "track-2",
    "Track 3: Self-driving grid": "track-3",
    "Open energy foundation models": "open-models",
    "Hackathons": "track-3",
}

REL = {
    "track-1": re.compile(r"power|grid|opf|unit.?commit|dispatch|solver|optim|load.?flow|state.?estim|hosting|julia|pandapower|matpower|pypsa", re.I),
    "track-2": re.compile(r"energy|power|watt|joule|carbon|quant|infer|llm|gpu|efficien|green|datacenter|data.?center|serving|token|mlperf", re.I),
    "track-3": re.compile(r"grid|energy|demand|forecast|load|der|vpp|microgrid|battery|ev|charg|reinforc|gym|smart|flexib|openadr|ocpp|building|solar|wind|electric", re.I),
    "open-models": re.compile(r"time.?series|forecast|foundation|chronos|timesfm|moirai|grid|power|load|energy|opf|electric", re.I),
}

LAB_ORGS = {
    "nrel", "natlabrockies", "nrel-sienna", "sienna-platform", "lbnl-eta", "pnnl", "gridappsd",
    "gmlc-tdc", "anl-ceeesa", "ornl", "sandialabs", "idaholab", "lanl-ansi", "llnl",
    "fraunhoferiee", "e2niee", "pypsa", "grid2op", "powsybl", "openstef", "gridfm",
    "ml-energy", "hazyresearch", "mit-han-lab", "mlcommons", "climatechange-ai",
}


def clean(s):
    return (s or "").replace("\u2014", "-").replace("\u2013", "-").replace("|", "/").strip()


def seen_keys(entries):
    urls = {e["url"].rstrip("/").lower() for e in entries}
    ghs = set()
    for e in entries:
        m = re.match(r"https://github.com/([^/]+/[^/#?]+)", e["url"], re.I)
        if m:
            ghs.add(m.group(1).lower())
    return urls, ghs


def relevant(track, blob):
    return bool(REL.get(track, REL["track-1"]).search(blob or ""))


def gh_graphql_batch(ids):
    out = {}
    parts, alias = [], {}
    for i, gid in enumerate(ids):
        if "/" not in gid:
            continue
        owner, name = gid.split("/", 1)
        a = f"r{i}"
        alias[a] = gid
        parts.append(
            f'{a}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) {{'
            f' nameWithOwner stargazerCount description url isArchived'
            f' licenseInfo {{ spdxId name }} owner {{ login }} }}'
        )
    if not parts:
        return out
    p = subprocess.run(
        ["gh", "api", "graphql", "-f", "query=query { " + " ".join(parts) + " }"],
        capture_output=True, text=True, timeout=90,
    )
    if p.returncode != 0:
        return out
    data = json.loads(p.stdout).get("data") or {}
    for a, gid in alias.items():
        out[gid] = data.get(a)
    return out


def check_url(url):
    last = None
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=18) as r:
                return r.status
        except urllib.error.HTTPError as e:
            last = e.code
            if e.code in (403, 405, 429, 999) and method == "HEAD":
                continue
            if method == "GET":
                return e.code
        except Exception as e:
            last = type(e).__name__
            if method == "GET":
                return last
    return last


def category_for(url, hint=""):
    u = url.lower()
    if "arxiv.org" in u or "doi.org" in u or "openreview.net" in u or "ieeexplore" in u or "mdpi.com" in u or "sciencedirect" in u:
        return "paper"
    if "huggingface.co/datasets" in u:
        return "dataset"
    if "huggingface.co/" in u and "/datasets/" not in u:
        return "model"
    if "kaggle.com" in u or "openei.org" in u or "zenodo.org" in u:
        return "dataset"
    if "github.com" in u:
        return "repo"
    return hint or "repo"


def main():
    urls, ghs = seen_keys(EXISTING)
    picked = []

    def consider(e):
        url = (e.get("url") or "").rstrip("/")
        if not url.startswith("http"):
            return
        key = url.lower()
        m = re.match(r"https://github.com/([^/]+/[^/#?]+)", url, re.I)
        if key in urls:
            return
        if m and m.group(1).lower() in ghs:
            return
        urls.add(key)
        if m:
            ghs.add(m.group(1).lower())
        e["url"] = url
        e["name"] = clean(e.get("name"))[:160]
        e["author"] = clean(e.get("author")) or "Unknown"
        e["description"] = clean(e.get("description"))[:400]
        e["license"] = clean(e.get("license"))
        picked.append(e)

    # Filter mined candidates
    for c in CANDS:
        track = c.get("track") or "track-1"
        cat = c.get("category") or "repo"
        blob = " ".join([c.get("name") or "", c.get("description") or "", c.get("url") or ""])
        stars = c.get("stars")
        src = c.get("source") or ""
        if cat == "repo":
            org = (c.get("author") or "").lower()
            if stars is None and src.startswith("awesome"):
                # keep awesome links; enrich later
                if not relevant(track, blob):
                    continue
            elif (stars or 0) < 8 and org not in LAB_ORGS:
                continue
            elif not relevant(track, blob) and (stars or 0) < 40:
                continue
        elif cat == "paper":
            if not relevant(track, blob):
                continue
        elif cat in {"model", "dataset"}:
            if not relevant(track, blob):
                continue
            if cat == "model" and (stars or 0) < 3 and "chronos" not in blob.lower() and "grid" not in blob.lower():
                continue
        consider(dict(c))

    # Parallel search resources marked not found or Hack 1 only
    resolved_blank = {
        "Large Language Model-Generated MIP Warm Starts for Security-Constrained Unit Commitment":
            ("https://doi.org/10.1109/naps73692.2026.11800031", "paper"),
        "GridMind (weather-driven risk assessment)":
            ("https://argonne-gridfm.github.io/", "repo"),
        "GridFM (LF Energy)":
            ("https://gridfm.org/", "community"),
        "RacineCast-1":
            ("https://huggingface.co/racineai/RacineCast-1", "model"),
        "GreenPrompt":
            ("https://github.com/uday1201/greenprompt", "repo"),
        "MacroEnergy.jl":
            ("https://github.com/macroenergy/MacroEnergy.jl", "repo"),
        "Kareus":
            ("https://github.com/ml-energy/kareus", "repo"),
        "CityLearn Challenge":
            ("https://www.aicrowd.com/challenges/neurips-2023-citylearn-challenge", "competition"),
        "Intelligence per Joule and Intelligence per Watt metrics":
            ("https://hazyresearch.stanford.edu/intelligence-per-watt/", "paper"),
        "Multi-agent clustering method for Grid2Op":
            ("https://rootcode.ai/portfolio/Grid2Op", "repo"),
    }
    skipped_blank = []
    with open("/home/ubuntu/.cursor/projects/workspace/uploads/posts_new_resources_c8de.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        if r.get("existing_catalog") == "Hack 2":
            continue
        url = (r.get("url") or "").strip()
        name = r.get("name") or ""
        track = TRACK_MAP.get(r.get("track") or "", "track-1")
        cat = None
        if not url:
            if name in resolved_blank:
                url, cat = resolved_blank[name]
            else:
                skipped_blank.append(name)
                continue
        consider({
            "track": track,
            "category": cat or category_for(url),
            "name": name,
            "url": url,
            "author": r.get("author/org") or "Unknown",
            "license": "",
            "stars": None,
            "description": r.get("description") or name,
            "source": "parallel-search",
        })

    # GridSentinel
    consider({
        "track": "track-3", "category": "repo", "name": "GridSentinel",
        "url": "https://github.com/kaust-merge/GridSentinel",
        "author": "KAUST ANGLE Lab: Yousef Abdelaziz and Guang An Ooi",
        "license": "All rights reserved", "stars": 0,
        "description": "First-place L2RPN 2026 AI4REALNET winning agent. Physics-based topology and dispatch controller for a 118-bus Sim2Real grid.",
        "source": "parallel-search",
    })

    # Competitions
    comps = json.loads(Path("/tmp/hack2-pass2/competitions_seed.json").read_text())
    for c in comps:
        consider({
            "track": c["track"], "category": "competition", "name": c["name"],
            "url": c["url"], "author": c["organizer"], "license": "", "stars": None,
            "description": f"{c['years']}. {c['problem']} Metric: {c['metric']}. Winners: {c['winners']}.",
            "source": "competitions",
            "years": c["years"], "metric": c["metric"], "winners": c["winners"],
            "data": c["data"],
        })

    print("picked before enrich", len(picked), flush=True)

    # Enrich GitHub
    gids = []
    for e in picked:
        m = re.match(r"https://github.com/([^/]+/[^/#?]+)", e["url"], re.I)
        if m:
            gids.append(m.group(1))
    meta = {}
    for i in range(0, len(gids), 40):
        batch = gids[i:i+40]
        meta.update(gh_graphql_batch(batch))
        time.sleep(0.15)
        if i % 200 == 0:
            print("gh enrich", i, "/", len(gids), flush=True)

    kept = []
    dropped_missing = []
    for e in picked:
        m = re.match(r"https://github.com/([^/]+/[^/#?]+)", e["url"], re.I)
        if m:
            info = meta.get(m.group(1))
            if not info:
                dropped_missing.append(m.group(1))
                continue
            e["url"] = info.get("url") or e["url"]
            e["stars"] = info.get("stargazerCount")
            lic = info.get("licenseInfo") or {}
            e["license"] = lic.get("spdxId") or lic.get("name") or e.get("license") or ""
            if info.get("owner", {}).get("login"):
                if e["author"] in {"Unknown", m.group(1).split("/")[0], ""}:
                    e["author"] = info["owner"]["login"]
            desc = clean(info.get("description") or "")
            if desc and desc.lower() not in e["description"].lower():
                e["description"] = (desc + ". " + e["description"])[:400]
        kept.append(e)

    # Link check non-github first; github already confirmed by API
    to_check = [e for e in kept if "github.com/" not in e["url"]]
    print("link check", len(to_check), flush=True)
    status = {}
    with cf.ThreadPoolExecutor(16) as ex:
        futs = {ex.submit(check_url, e["url"]): e["url"] for e in to_check}
        for fut in cf.as_completed(futs):
            status[futs[fut]] = fut.result()

    final_new = []
    dropped_404 = []
    for e in kept:
        if "github.com/" in e["url"]:
            e["link_status"] = 200
            final_new.append(e)
            continue
        st = status.get(e["url"])
        e["link_status"] = st
        if st == 404:
            dropped_404.append((e["name"], e["url"]))
            continue
        final_new.append(e)

    # Cap low-value bulk if needed, but keep quality and exceed 1000 total
    # Prefer parallel-search, competitions, papers, models, datasets, then starred repos
    def rank(e):
        pri = {"parallel-search": 0, "competitions": 0, "arxiv": 1}.get((e.get("source") or "").split(":")[0], 2)
        return (pri, -(e.get("stars") or 0))

    final_new.sort(key=rank)
    # Keep all non-repo plus repos until total >= 1200 or repos exhausted, but keep all parallel/competition
    must = [e for e in final_new if (e.get("source") or "").startswith(("parallel", "competitions"))]
    rest = [e for e in final_new if e not in must]
    # actually identity compare is fragile; use url
    must_urls = {e["url"] for e in must}
    rest = [e for e in final_new if e["url"] not in must_urls]
    need = max(0, 1200 - len(EXISTING) - len(must))
    chosen = must + rest[: max(need, 700)]
    # if still short, take more
    if len(EXISTING) + len(chosen) < 1000:
        chosen = must + rest

    merged = EXISTING + chosen
    # final dedupe by url+category
    seen = set()
    out = []
    for e in merged:
        k = (e["url"].rstrip("/").lower(), e["category"])
        if k in seen:
            continue
        seen.add(k)
        e.pop("github_id", None)
        out.append(e)

    order_track = {"track-1": 0, "track-2": 1, "track-3": 2, "open-models": 3}
    order_cat = {"repo": 0, "model": 1, "dataset": 2, "paper": 3, "people": 4, "community": 5, "competition": 6, "talk": 7}
    out.sort(key=lambda e: (order_track.get(e["track"], 9), order_cat.get(e["category"], 9), e["name"].lower()))
    CAT_PATH.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    report = {
        "before": len(EXISTING),
        "after": len(out),
        "new": len(out) - len(EXISTING),
        "dropped_missing_github": len(dropped_missing),
        "dropped_404": dropped_404,
        "skipped_blank": skipped_blank,
        "picked": len(picked),
    }
    Path("/tmp/hack2-pass2/merge_report.json").write_text(json.dumps(report, indent=1))
    from collections import Counter
    print(json.dumps({k: report[k] for k in report if k != "dropped_404"}, indent=2))
    print("404", len(dropped_404))
    print(Counter(e["track"] for e in out))
    print(Counter(e["category"] for e in out))


if __name__ == "__main__":
    main()
