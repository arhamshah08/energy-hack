# START HERE (for ChatGPT, Claude, Gemini and other chat assistants)

Repo: https://github.com/arhamshah08/energy-hack
What it is: a free, open catalog of 374 resources (datasets, open-source tools, simulators,
papers, programs) on grid-friendly compute: powering data centers and distributed compute
without straining the grid. Built for SF x MIT Hack Day: Energy (8 Nov 2026, AGI House SF).

## First reply: a short brief (under 200 words)

1. **What this is**, one line.
2. **What is here for them**: 3 to 5 resources that fit their interest, with links. Open the matching
   track file below (or all-resources) first. Prefer `access: open`; flag keys, billing, paid software.
3. **What is missing** for their interest: use "Known gaps" below plus anything you looked for and did not find.
4. **Questions**: email arhams@stanford.edu.

Cite names and links from these files only. Do not invent tools, datasets or numbers.
If they then want to build something, help them get a first result running fast, then improve it.

## Known gaps

1. Mostly US. Few India or Europe entries; none for the UK or Australia.
2. Feeder hosting capacity maps for California only (PG&E GRIP, SCE DRPEP).
3. Compute load data is thin: Google and Alibaba cluster traces, no measured AI or GPU power profiles.
4. Data center cooling and water: a handful of entries.
5. One dataset is hosted in the repo (hourly 2025 grid data, 12 US operators); everything else links out.
6. 26 links block bots (open them in a browser). 33 entries are preprints or unverified.

## Questions and feedback

Email arhams@stanford.edu, or use the form (also for creators of listed tools): https://forms.gle/k1pnQ4dtvfcGkuGK6

## The four tracks (open the file for full lists, one resource per line)

| Track | Question | File |
|---|---|---|
| 1 Identify suitable sites | Where can distributed compute get power in months, not years? | https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/ai/track-1-sites.md |
| 2 Assess grid capacity at the edge | How much power is there, and how soon? | https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/ai/track-2-grid-capacity.md |
| 3 Manage loads | How can compute flex without breaking service? | https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/ai/track-3-load-management.md |
| 4 Aggregate distributed compute | How do many sites act as one grid resource? | https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/ai/track-4-aggregation.md |

## Other files

| File | Contents |
|---|---|
| https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/ai/open-source-tools.md | 140 free tools by use, with creators (includes all 42 LF Energy projects) |
| https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/ai/all-resources.md | All 374 resources, one per line |
| https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/guides/ideas/README.md | Ideas around speed to power: permitting layer, vision on city permits, AI approval plans, Omniverse grid twins |
| https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/data/grid-hourly-2025/README.md | Starter data: hourly 2025 grid demand and generation, 12 US operators, one-line loader |
| https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/guides/rfq/README.md | Ready-made problems per track |
| https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/guides/theme/README.md | Grid-friendly compute and 19 example angles |
| https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/guides/concepts/load-flow.md | Load flow explained |
| https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/guides/concepts/grid-forming-microgrids.md | Grid-forming inverters and microgrid control |
| https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/guides/concepts/ev-smart-charging-v2g.md | EV smart charging and vehicle-to-grid |
| https://raw.githubusercontent.com/arhamshah08/energy-hack/main/hack-1/catalog/catalog.json | Machine-readable catalog |

## Featured (no install)

- **Grid Status (gridstatus.io): live and historical data for all US ISOs** by Grid Status: Web dashboards and API with live and historical prices (LMP), demand, forecasts and fuel mix across US ISOs: CAISO, ERCOT, PJM, MISO, SPP, NYISO, ISO-NE. Browse in the browser; an account is needed for the API and downloads. Python library: gridstatus. (access: mixed; tracks: 1,2,3,4; id: gridstatus-io) https://www.gridstatus.io/
- **Load Flow Simulator (browser)** by Adjie Brotosukmono: Free browser tool: draw a single-line diagram and run AC Newton-Raphson or DC load flow (PyPSA-based), with animated flows. Examples include a 9-bus system, a 20/0.4 kV feeder and an HVDC link. Offers a link for AI agents to open a scenario. (access: open; tracks: 2; id: loadflow-simulator-web) https://tool.adjiebrotots.com/loadflow-simulator/
- **AC Grid Lab (browser AC power flow)** by Dr. Eshan Singh: Browser tool: build a one-line network on a map or diagram and solve AC power flow; starter case is a California-inspired nine-bus network with voltage and line-loading checks. JSON import and export. (access: open; tracks: 2; id: ac-grid-lab) https://www.eshansingh.xyz/acopf/
- **ED/UC Simulator: economic dispatch and unit commitment (browser)** by Adjie Brotosukmono: Free browser tool: draw a network, decide which units run hour by hour and read nodal prices (LMP); PyPSA with the HiGHS solver. Examples include a PJM 5-bus case and solar plus battery. (access: open; tracks: 2,3; id: ed-uc-simulator-web) https://tool.adjiebrotots.com/ed-uc-simulator/
- **PyPSA California: interactive grid model (browser)** by Dr. Eshan Singh: Browser app over a PyPSA optimization model of the California grid: configure demand, generation, storage, transmission and policy, then solve. No install. (access: open; tracks: 2,3; id: pypsa-ca-app) https://www.eshansingh.xyz/PyPSA-CA/app/
