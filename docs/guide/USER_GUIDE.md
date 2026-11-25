# PortWatch X

## User guide for the panel build

**Build:** `3aa285903d795d785b562d44502b6f72d5bf6f8d`  
**Prepared:** 25 November 2026. **Screenshots:** localhost only, 1440 × 900.  
**Start here:** <http://127.0.0.1:4264/login>

This guide describes the frozen panel build. The local fallback uses retained backup data, a replay clock and fictional demonstration vessels. Its stale and unavailable labels are part of the evidence. An animated ship, moving crane or green service badge is not proof of live operations. No action in this local demo issues an operational instruction to a real vessel.

The orange numbered pins are guide annotations, not application controls. Each figure has a numbered key immediately below it. Repeated controls are defined once in the common-control reference; role chapters describe the additional controls and their consequences.

### Contents

1. What PortWatch X is
2. Getting in and reading the workspace
3. Company: Fleet Command
4. Port: Port Control
5. Vessel: Bridge
6. Admin: National Command
7. Shared screens: Global Eye, twin, Sources, Research and Data now
8. The complete S10 golden path
9. Glossary and decision rules
10. How it works underneath
11. Panel quick reference
12. Screen-by-screen control index and evidence

## 1. What PortWatch X is

PortWatch X is a maritime decision-support demonstrator for Indian ports. It brings retained weather forecasts, port-activity observations and maritime event evidence together with fictional voyage and terminal scenarios. Its purpose is to make a choice reviewable: what happens if the current plan continues, what alternatives exist, what each alternative assumes, and who must approve the next step.

The map supplies context. The decision panel supplies the comparison. The handoff and advisory records supply accountability. These are different things: selecting a route on the map does not approve it, an engine recommendation does not issue an advisory, and a Vessel acknowledgement does not accept the advice.

| Role | Main question | Responsibility |
|---|---|---|
| Company / Fleet Command | Which owned voyage needs a decision, and which option should we propose? | Inspect the comparison, choose an option and approve the Company proposal. Private fleet and cargo evidence stays within Company scope. |
| Port / Port Control | Is the proposal appropriate for the port, and what should the vessel receive? | Review the Company proposal, approve and issue the advisory; record the modelled demo outcome after acceptance. |
| Vessel / Bridge | What has been issued for this vessel, and do we accept it? | Read the issued recommendation, acknowledge receipt, then accept or decline according to the available controls. |
| Admin / National Command | Where do conditions and evidence need attention across the network? | Inspect national port priorities, data, model evidence and service state. Admin is not a shortcut around the handoff approvals. |

![Company to Port to Vessel decision flow](decision-flow.png)

**The decision loop:** Company comparison → Company approval → Port review → Port approval and issue → Vessel acknowledgement → Vessel acceptance → Port modelled outcome → Company completion. The underlying audit retains the individual transitions even where one confirmation performs several steps. The S10 outcome is `SIMULATED_DEMO_OUTCOME`; it is excluded from real-target learning.

The operational incumbent is a robust decision policy evaluated on simulated held-out cases. It can recommend acting, retaining the current plan or waiting for more information. The cargo cost rules and Monte Carlo views are research evidence, not a replacement production policy. In particular, R5 remains research-only. Forecast evaluation concerns a port-pressure proxy, not a validated conversion to vessel waiting hours. [S2, S3, S4, S5]

## 2. Getting in and reading the workspace

### 2.1 Start the local panel build

In PowerShell:

```powershell
cd D:\LogisticOptimization-_Capstone_168\work\ui-main-release
.\start-panel.ps1
```

Wait for `READY · open http://127.0.0.1:4264/login · SHA 3aa2859…`. The API uses local port `9299`; the browser uses `4264`. Both are detached processes. The launcher can take time to build the frontend and open the local state. Keep the PowerShell error if it fails; do not solve a local problem by changing production. To stop this local stack, run `.\stop-panel.ps1` in the same folder. The panel runbook contains recovery steps. [S10]

### 2.2 Login

<!-- FIGURE START:00-login -->

![00-login: /login](screenshots/00-login.png)

**Figure 00-login.** Local `/login`, 1440 × 900. Numbered callouts:

1. Follow a voyage through PortWatch. The chapter text explains this region and its actions.

<!-- FIGURE END -->

| Control or label | Meaning and action |
|---|---|
| Start the 3-minute demo | Creates a Company demo sandbox and starts Story mode. The duration is a presentation label, not a performance guarantee. Story uses the real application APIs against this local sandbox. |
| Company, Vessel, Port, Admin demo cards | Start directly in that role's workspace. Choose Company for the manual S10 path. Direct role entry is useful for exploring a screen, but use **Switch role** inside one session for the handoff demonstration. |
| Operator access | Expands the operator sign-in form. Email and password are credentials for the configured identity adapter, not a way to convert a demo into a live operating system. Do not enter production credentials into an unfamiliar local copy. |
| Sign in | Submits the displayed credentials. A successful session opens its permitted home or an allowed return address. A failed sign-in displays an error. |
| Live status / Data service | Reports **service** reachability and health. Reachable means the API service is healthy; it does not mean the weather, forecasts, traffic or activity are current. Data status is shown separately. |
| Forecast origin / horizon details | The forecast's origin, retained/current status and whether target dates still cover the present. An expired horizon is not a present forecast. |
| Research / source links | Open public evidence and source provenance. They do not run a model or refresh a provider. |
| Miniature background | An illustration of the product's maritime setting. It is not a live port feed. |

If the workspace initially shows pale bars and “Loading the fleet”, wait for the local screen request. These are skeleton loading states, not zero-valued metrics. An error state and its retry control mean the request did not supply a usable screen; do not interpret a missing card as “no risk”. [S6, S7]

### 2.3 Story mode

<!-- FIGURE START:story-start -->

![story-start: /company/overview](screenshots/story-start.png)

**Figure story-start.** Local `/company/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Fleet. The chapter text explains this region and its actions.

3. A passage decision. The chapter text explains this region and its actions.

<!-- FIGURE END -->

Story mode guides the same Company → Port → Vessel → outcome path described in chapter 8. A short coach mark explains the next action and pauses on the important values. **Next** advances when the current requirement is satisfied; **Back** revisits the preceding explanation. Back is not an undo of an issued advisory. Role changes and audited actions remain real sandbox transitions. Progress is retained for a refresh in the same browser and demo session; clearing browser storage or starting another demo creates a different context. Use the Story exit control to continue freely in the workspace. [S7]

### 2.4 Common workspace chrome

<!-- FIGURE START:command-palette -->

![command-palette: /company/overview](screenshots/command-palette.png)

**Figure command-palette.** Local `/company/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Fleet. The chapter text explains this region and its actions.

3. Command palette. The chapter text explains this region and its actions.

<!-- FIGURE END -->

| Item | What it shows; what a click does |
|---|---|
| PortWatch X / role title | Identifies the application and active workspace. Company, Port, Vessel and Admin have different scope and menus. |
| Switch role | Changes role within the same demo sandbox. This preserves the comparison, handoff and advisory so the next role sees the record just created. It is a demo convenience, not an impersonation entitlement in operator mode. |
| Account menu | Shows the current user/context and sign-out controls. Sign out returns to login. Starting a new demo is different from switching role and can leave you looking at another sandbox. |
| Left navigation icons | Open the named route for the active role. Hover or expand the rail to read labels. The selected icon marks the active screen. Collapsing the rail changes available screen area, not permissions. |
| ⌘K / Ctrl+K | Opens the command palette. Search navigation, registered ports, hulls and scenarios; choose a result to navigate or select that object. The palette uses permitted retained records. Escape closes it. A scenario command is still a fictional demonstration. |
| Sources strip under the header | One source name, dot and age per source; horizontally scroll it when there are more sources than fit. A click opens Sources. The word “Live” in the component's name does not make an unavailable source live. |
| Bottom status line | Mode, traffic basis, replay timestamp/rate, activity and weather status, world-clock mode and UTC wall clock. Read all of them together. A current wall clock at the right does not date the retained data at the left. |
| Sources evidence | Opens the provenance explanation. It does not refresh a provider or change the date of a snapshot. |
| Skip to workspace | Keyboard link that moves focus past repeated navigation. |

### 2.5 Common map controls

<!-- FIGURE START:company-layers -->

![company-layers: /company/overview](screenshots/company-layers.png)

**Figure company-layers.** Local `/company/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Fleet. The chapter text explains this region and its actions.

<!-- FIGURE END -->

| Control | Data, units and effect |
|---|---|
| Search ports/vessels | Searches known chart objects. Selecting a result glides the camera to it and opens the appropriate inspector. The camera includes workspace padding; selecting does not create a decision. |
| + / −; drag; rotate | Zoom and move the map. The miniature perspective is schematic; the Natural Earth basemap is **non-navigational**. Use the named reset control to return to the default view. |
| Layers and filters | Expands chart basis, vessel type/status filters and drawing layers. A toggle controls visibility, not source availability or underlying data. |
| Scenario · simulated ships | Displays fictional demo fleet/generated traffic. Their movement is replayed, not an AIS observation. |
| Provider · transponder observations | Displays retained permitted public observations when available. If unavailable, the app says so; generated ships are not substituted as observations. |
| Colour vessels by class | Uses the muted ship-type palette and silhouettes. Selected/owned hull emphasis remains orange. Legend types include container, tanker, bulk, LNG and the other registered classes. Clicking a type **isolates** that type; All/reset restores the group. |
| Navigation status filters | Show or hide the named statuses such as underway, anchored or moored. These are statuses in the active traffic basis; they do not turn simulated records into observations. |
| Vessel traffic / velocity leaders | Ship positions and short course/speed leaders. Speed is knots, course/bearing degrees. Glyph rotation follows course over ground where provided. |
| Selected route / past track / predicted positions | Planned geometry, retained movement and projected positions. Their provenance differs; a projected ghost is not a measured future position. |
| Weather composite / storm cells | Retained weather fields and model-derived cells. Legend values use the selected field's unit. “Origin unknown”, stale or unavailable wins over the visual impression of an active coloured map. |
| Shipping corridors / port approach / ports / chokepoints / graticule | Context layers for lanes, schematic approaches, registered facilities, geographic bottlenecks and latitude/longitude. They are not certified navigational boundaries. |
| Environment legend / weather fields | Explains rainfall in mm, wind in kn and severe-weather/impact indices as labelled. A field selector changes the field and legend; values from different scales are not interchangeable. Wind-flow direction is labelled modelled. |
| Selected hull / port; close inspector | Opens details and source-linked metrics; close returns space to the map. A port miniature is schematic geometry, not a measured survey. |

**Two clocks:** Traffic play/pause, reset and the rate buttons move the replay. Weather play and its range/start/+lead controls move a cursor within the retained forecast. The operational **world clock** is separate and labelled at the bottom. Resetting the visual clocks does not fetch current weather. `NOW` is only appropriate for a source within policy; the offline guide captures show retained dates. [S7, S8]

### 2.6 How to read a number

| Kind | Unit, scale and interpretation |
|---|---|
| Port pressure | 0–100 **index points**, with 50 equal to that port's own historical baseline of calls. Below 40 Quiet; 40–60 Normal; above 60–75 Busy; above 75 Severe. It is neither percent capacity nor vessel wait hours. [S1] |
| Exposure | 0–1 **index**: Low below 0.30; Medium from 0.30 to below 0.55; High from 0.55. It combines severity, confidence, decay and route/port context. It is not a calibrated probability of loss. [S1] |
| Seven-day sparkline | Available observations in the seven calendar days through the latest retained observation, requiring at least two points. Its end date may be old. No line means no suitable history, not a flat trend. [S1] |
| Forecast band | Lower/upper endpoints of a retained predictive interval, in pressure points. A band is uncertainty under the model, not a guarantee or a tide-height envelope. The origin and target dates remain essential. |
| Hours / ETA / Z | Duration in hours, or an absolute timestamp in UTC (`Z`). An ETA is an estimate under the chosen model/basis. The Bridge countdown is explicitly modelled. |
| kn / nm / m / ° | Knots, nautical miles, metres and degrees. Metres can be wave height or vessel dimensions: use the row label. |
| Ratios and percentages | Read the denominator: utilisation, interval coverage, success rate and probability are different quantities. A crane utilisation percentage is not port pressure. |
| Money / fuel | Currency and fuel unit printed by the engine. An unavailable cost must remain unavailable. Assumed rates, FX, insured values and undeclared insurance terms are not observed invoices or quotes. |
| Count | Vessels, calls, boxes, warnings, events, moves or missed departures as labelled. A list's filtered visible count can differ from its total. |
| Difference / delta / regret | A change against the named baseline. Regret is realised loss minus the best feasible choice under the evaluation truth, in the objective's unit. Hours regret and dollar regret measure different objectives. |
| Unknown / — / unavailable | Missing or unestablished evidence. Never substitute zero. Zero-value risk rows may be hidden to reduce clutter; a compact empty-contact line still names its radius. |

The source and evaluation references used throughout this guide are listed in chapter 12. Every quoted scale or benchmark is tied to those committed files; transient values should be read directly from the corresponding figure.

## 3. Company: Fleet Command

### 3.1 The home screen

<!-- FIGURE START:08a-company-outcome -->

![08a-company-outcome: /company/overview](screenshots/08a-company-outcome.png)

**Figure 08a-company-outcome.** Local `/company/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Fleet. The chapter text explains this region and its actions.

<!-- FIGURE END -->

Fleet Command combines the owned-voyage picture with a prioritised right panel. The map can show muted background traffic for context; only the authenticated Company's scope is actionable. A map contact outside the fleet does not become a private cargo record. The orange emphasis identifies owned/selected geometry, not an alert severity.

| Panel, tab or card | What it shows; freshness and producer | Action and next state |
|---|---|---|
| Now | Fleet handoffs, the review queue and Data now. Queue categories are workflow/assessment states, not probabilities. Read the retained plan and projected-at timestamp. | Open the handoff record or review queue. Looking does not approve a plan. |
| Fleet | Owned vessel roster and exposure summaries. The selected hull's origin/destination, identity, speed, course and particulars use their displayed units and traffic basis. Exposure is the 0–1 index in §2.6. | Select a hull to focus the camera and particulars. The option to display only owned ships changes chart scope, not the underlying Company's ownership. |
| Scenarios | The demonstration catalogue, input acknowledgement and calculated result. These are declared fictional cases with scenario-specific readiness/missing-input status. | Choose a case, acknowledge illustrative inputs, then Calculate. This creates/retains a comparison. It does not issue a port instruction. |
| Fleet handoffs | Current Company → Port → Vessel progress, the responsible next role and links to the corresponding comparison/advisory. A moving parcel is a state-change animation. | Open Company comparison or advisory. The card progresses Waiting on Port → Issued to Vessel → Accepted by Vessel → Outcome completed. These are recorded states, not predicted future events. |
| Fleet review queue | One row per owned voyage with current plan, reason/timing, next role and evidence status. Categories distinguish unassessed, reassessment, action and waiting. | Filter rows, inspect a voyage and open its saved comparison. “Refresh retained state” rereads the server's retained state; it is not a provider fetch. |
| Action-required voyage row | One plain-language sentence leads, followed by exposure, time/deadline and trade-off measures. The reason may instead say a current assessment is missing or the operational clock needs attention. | Open the decision that the row names. Do not interpret an unknown deadline as unlimited time. |
| Already committed | Vessels already inside a commitment/risk window, separated from still-actionable options. | Inspect the basis. A row here is not a claim that rerouting remains feasible. |
| Data now | Weather, activity, traffic and congestion origins/statuses with Source health. | Open recent checks or Sources. It does not promote stale context to current evidence. |
| Selected vessel / Particulars / Exposure | Identity, class, route, speed/course and associated exposure. The inspector's unit and provenance travel with the value. | Close the inspector or open the relevant record. Selection changes presentation only. |
| Run specialist checks | A collapsed console for rule-routed analysis and its tool trace. | Run a supported question, then inspect tools, evidence and warnings. It cannot execute or approve an advisory. |

### 3.2 Fleet review dialog

<!-- FIGURE START:00b-fleet-review -->

![00b-fleet-review: /company/overview](screenshots/00b-fleet-review.png)

**Figure 00b-fleet-review.** Local `/company/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Fleet. The chapter text explains this region and its actions.

3. Fleet decision review. The chapter text explains this region and its actions.

<!-- FIGURE END -->

**All current voyages**, **Current conditional failure**, **Reassessment needed**, **Company action**, **Waiting on another role**, **Incomplete assessment** and **Monitored within assessed scope** filter the same owned fleet. The category count is not the number of independent events. A voyage appears once in the queue's classification. Previous/next page and the page counter affect the list window. **Expand review** enlarges the dialog; **Close fleet review** returns to the map.

Select **Inspect review for PW Meridian** for the demo hull. The detail gives the retained baseline/approved status, destination context, journey stage and reason. **Reasons and retained plan basis** expands that evidence. **Open saved comparison** opens the specific engine-produced options; it does not silently recompute them. Read the selected comparison's frozen basis and dates even if the queue has just refreshed.

**Coverage, policy and separate source leads** deliberately separates contextual notices from decision evidence. Only current qualifying regional warnings should appear; an empty warning list means none qualified in the retained sources, not that navigation is clear. “Show more” expands a capped list. **Inspect all discovered events and voyage relations** opens the broader intelligence context. A discovered lead is not a verified causal disruption, and missing source coverage is not a clear route. [S7, S8]

### 3.3 Comparison and Decide panel

<!-- FIGURE START:00c-alternative -->

![00c-alternative: /company/global-eye](screenshots/00c-alternative.png)

**Figure 00c-alternative.** Local `/company/global-eye`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Decision comparison. The chapter text explains this region and its actions.

3. Options2 / Robust. The chapter text explains this region and its actions.

4. World lens. The chapter text explains this region and its actions.

<!-- FIGURE END -->

| Tab or control | Read it this way | Click consequence |
|---|---|---|
| Options | Current plan, feasible alternatives, unavailable/infeasible alternatives and reasons. The selected alternative is a proposal, not an accepted plan. | Select an option; map geometry and comparison measures follow that option. |
| ETA / Risk / Weather / Fuel / Cost columns | Engine `Measure` values with units, availability and assumptions. Hours can be a delta; a risk index is not an insured-loss probability. Fuel/cost indices cannot be read as tonnes/dollars without their printed units. | Inspect the measure/basis. Missing values remain unavailable. |
| Robust / stress view | Recommendation ACT, KEEP CURRENT PLAN or WAIT, stress cases, regret/rationale and guard conditions. Produced by the evaluated robust incumbent for its documented scope. | Inspect why a choice survives or fails stress. It does not bypass human approval. |
| Frontier | Pareto trade-offs across the engine's available measures. An option is dominated only relative to the shown objectives. | Select a plotted option to inspect it. Moving along a frontier is not an optimisation policy change. |
| Timeline | Modelled sequence and relevant times for the selected option. | Inspect timing; it does not move the operational clock or confirm an arrival. |
| Money / financial evidence / business review | Declared rates, currency, provenance, missing terms and commercial constraints. | Expand sources and cost drivers. It is not a live insurance quote or financial guarantee. |
| Cargo risk | Company-private Monte Carlo **shadow/research** report: arrival fan, cost distribution, per-consignment cards, rule comparison and reproducibility. | Calculate/read the report and filter at-risk consignments. It does not switch the active robust policy to R1–R5. |
| Why | Drivers, Critic checks, frozen weather/intelligence inputs and evidence references. PASS, PASS WITH WARNINGS and REJECT are deterministic review verdicts, not independent safety certification. | Expand evidence and assumptions before confirmation. |
| Decide | Human choice, approval control, workflow rail and audit history. | Confirm the chosen option. The Company confirmation records REVIEWED then APPROVED. The handoff becomes visible to Port. |
| Continue to Decide | Takes the selected option into its confirmation view. | Review the final choice; no approval is recorded until the confirmation is used. |
| Approve ‹option› | Orange primary confirmation. | Records the audited Company review/approval. It does not itself issue the Vessel advisory. |
| Decline / secondary actions | The alternative explicit human response where available. | Use the named action only after reading its consequence. It is not the same as closing the panel. |
| Numbered workflow rail | Computed → Reviewed → Approved → Proposed → Issued → Accepted → Observed. The highlighted step is the recorded stage. | Clicking a step scrolls to its section; it does not set that state. |

In the cargo shadow view, **arrival fans** show sampled arrival uncertainty; **cost distributions** show costs under those same declared futures; **At risk only** filters cards. Per-cargo deadline/slack is in hours, money in the printed currency, and probabilities in the shown scale. **Cost drivers and sources** exposes penalty, demurrage, detention, reefer, war-risk and insurance assumptions. **Unknown** terms stay unknown. **Sources and reproducibility** exposes seed, sample count/input hash and provenance. A deterministic seed makes a run reproducible; it does not make its synthetic truth real. [S4, S5]

### 3.4 Company navigation pages

| Page | Panels, charts and controls | Interpretation and action |
|---|---|---|
| Fleet | Owned-vessel table, vessel identity/class, origin/destination, exposure and detail links. | Select/open a hull for particulars and its available decisions. Sort/filter only changes presentation. Source basis remains demo/replay unless explicitly observed. |
| Routes | Fleet lane exposure and route geometry. | Select a lane/hull and inspect its evidence. A coloured lane does not establish a closure or a sailing prohibition. |
| Cargo | Consignments/connections, arrival/cut-off, slack, dwell, handling and assignment evidence. | Inspect a connection and calculate the existing cargo decision where offered. Dates and hours are model inputs/results, not confirmed terminal events. |
| Risk | Ranked exposure and intervention windows. | Inspect the affected voyage and decision. The exposure index is separate from cargo dollar-loss risk. |
| Missions | Retained incident missions, replay and score/outcome evidence. | Open/run the named mission. A replay score is simulation evidence, not prospective real-world performance. |
| Advisories | Advisory register, status filters, expanded recommendation and audit. | Company can inspect its scoped records. Port owns issue; Vessel owns acknowledgement/acceptance. |
| Global Eye | Company-scoped events, attention, cascade geometry and evidence. | Inspect relevance to the owned fleet; see §7.1. |

## 4. Port: Port Control

<!-- FIGURE START:02-port-home -->

![02-port-home: /port/overview](screenshots/02-port-home.png)

**Figure 02-port-home.** Local `/port/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Arrivals. The chapter text explains this region and its actions.

<!-- FIGURE END -->

The Port workspace is scoped to the selected facility. The port switcher changes the facility context. A Company proposal for Paradip should be reviewed in the corresponding demo context; a different port selected in another sandbox is not the same record.

| Panel, tab or card | What it shows and producer | What the operator can do |
|---|---|---|
| Now | Needs your action / handoffs, port state and Data now. Handoff priority comes from recorded workflow state. | Open Review proposal, or Review accepted proposal after Vessel acceptance. |
| Arrivals | Incoming sequence and port traffic. ETA, bearing, range, wait and slot timestamps come from the active retained/demo model. | Select an arrival to inspect its hull. No slot becomes real by selecting it. |
| Twin | Entry into the schematic port twin. | Open the 3D scene and compare simulated policies. |
| Port state | Observed pressure, day-1 forecast, 80% band, predicted berth wait and 24-hour transition risk when available. | Read the source/date and expand methodology. Pressure/band are points; wait is hours; transition risk is the labelled diagnostic/model quantity. The pressure-to-wait mapping is modelled, not an evaluated observed wait forecast. |
| Traffic now | Counts split by local traffic state and the active source. | Inspect approaches/anchorage/berths. Simulated positions and queues are labelled as such. |
| Next arrivals | Arrival order, expected time/wait and schematic berth timing. | Select a row for its inspector; review an applicable decision. |
| Port weather | Retained time rows for rain, wind and impact, plus freshness. | Read or move the forecast cursor. Rain is mm, wind kn, impact the labelled index. This is a provider forecast/model view, not a harbour sensor. |
| Traffic board | Sortable contact table under the map, with an expand/collapse control. | Select contacts or hide the board to recover map space. Closing it does not remove ships. |
| Needs your action | The proposal/advisory requiring this role's next transition. | Review Company proposal, then approve/issue; later open the accepted proposal to record the modelled outcome. |
| Data now / source checks | Same provenance/status model as §7.4. | Inspect evidence; no provider request is made by a source-status click. |

### 4.1 Review and issue

<!-- FIGURE START:03-frozen-comparison -->

![03-frozen-comparison: /port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f](screenshots/03-frozen-comparison.png)

**Figure 03-frozen-comparison.** Local `/port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

2. Passage schedule comparison, scroll horizontally for all measures. The chapter text explains this region and its actions.

<!-- FIGURE END -->

The advisories page separates the **Company proposal** from the **Port-issued advisory**. The proposal comparison retains the original input snapshot. The “Assumed anchorage wait” row is an assumption of S10's illustrative call; it is not a measured waiting-time saving.

1. **Review Company weather proposal** opens the Port comparison/Decide view for that proposal.
2. Read the selected speed, approach window, fuel comparison and all assumptions.
3. **Approve and issue to vessel** confirms the Port action. Underneath, the app records Port REVIEWED and APPROVED, creates the draft handoff, opens it for review and issues it. The audit trail retains these steps. The UI no longer requires a separate hand-in/open/issue sequence for this flow.

**Needs action**, other register filters and the proposal header reflect the handoff state. A completed outcome is not an open decision window. **Open for review** remains relevant on generic draft advisory cards outside the shortened proposal flow: expand/open the card, review it, then use the available issue control. Closing an expanded card does not reject it.

An advisory card includes its ID, port/vessel, kind, state, validity, recommendation, frozen basis and audit history. **Issued recommendation** is the text/data the Vessel receives. **Audit trail** shows who recorded which transition and when. The Port cannot record Vessel acceptance on the Vessel's behalf. **Run frozen demo outcome** stays disabled until acceptance; it records only a modelled demo outcome. [S7, S9]

### 4.2 Port navigation pages

| Page | What its panels/numbers mean | Main action |
|---|---|---|
| Traffic / Arrivals | Active-basis contacts, approach/anchorage/berth states, ETA/order/wait. | Inspect and sort; compare against source status. |
| Operations | Queue, throughput, turnaround and resource figures under the available port state. | Inspect the retained operating picture; do not read synthetic moves as telemetry. |
| Forecast | Observed pressure plus forward pressure/uncertainty by target date. The GBM + conformal output is evaluated for the pressure proxy. | Change a supported horizon/view and inspect source/intervals. Expired targets remain historical. |
| Weather | Rain/wind/marine and forward impact where stored. | Inspect valid time, source and age. Missing marine values are not zero wave height. |
| Global Eye | Events with measured/modelled relevance to this port. | Open evidence/cascade and a decision where supported. |
| 3D Twin | Modelled berths, quay, yard, cranes, hulls, gate and rail. | Simulate, compare, scrub and inspect; see §7.2. |
| Cargo | Connection and assignment model in port scope. | Inspect clocks/constraints and supported decisions. Private Company cargo scope is not broadened. |
| Decisions | Action/decision queue with problem state and evidence. | Open a comparison and follow its audited controls. |
| Advisories | Proposed and issued records with status filters and audit. | Review and issue within Port authority; record the accepted demo outcome. |

## 5. Vessel: Bridge

<!-- FIGURE START:05-bridge -->

![05-bridge: /vessel/overview](screenshots/05-bridge.png)

**Figure 05-bridge.** Local `/vessel/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Traffic. The chapter text explains this region and its actions.

3. Passage · PW Meridian. The chapter text explains this region and its actions.

<!-- FIGURE END -->

| Panel, tab or card | Meaning, units, source | Available action |
|---|---|---|
| Now | Passage-at-a-glance, issued handoff/action and data status. | Open the advisory that belongs to this vessel. |
| Own fleet / vessel list | Vessels available in the authenticated/demo operator scope. | Select the own ship; the map and passage card update. |
| Traffic / contacts | Nearby contacts, range in nm, bearing/course in degrees and speed in kn, with status/class. | Select a contact. “No contact inside … nm” is a compact empty result for that basis and radius, not an assurance of safe water. |
| Route / passage view | Selected ship's route and alternative plus forecast exposure. | Inspect geometry and valid-time weather; it does not steer the ship. |
| Modelled ETA countdown | Time remaining to the modelled ETA relative to the displayed traffic state; rounded display in days/hours. ETA passed and Unavailable are distinct. | Read its absolute UTC ETA as well. It is not an observed arrival. |
| Accepted-advisory speed dial | Recommended speed in kn from an **accepted** advisory. The printed 0–maximum scale is a display scale, not an engine/safety envelope. | Read the accepted instruction. Before acceptance it explicitly says there is no accepted-advisory speed. |
| Route weather · forecast | Horizontally scrollable segments with +lead hours, band and wind in kn when available; latest retained date if stale. | Scroll/focus the strip and compare against source age. Peak means the maximum modelled exposure along this passage. |
| Needs your action / handoff rail | Issued recommendation and current Company→Port→Vessel stage. | Open advisory, acknowledge, then accept. Clicking a rail step only scrolls. |
| Data now | Active source/basis dates for weather, traffic and destination context. | Open source checks; never infer freshness from animated traffic. |

### 5.1 Read, acknowledge, then accept

<!-- FIGURE START:05a-vessel-open-advisory -->

![05a-vessel-open-advisory: /vessel/advisories?advisory=ADV-INPRT-8A77731C7A](screenshots/05a-vessel-open-advisory.png)

**Figure 05a-vessel-open-advisory.** Local `/vessel/advisories?advisory=ADV-INPRT-8A77731C7A`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

<!-- FIGURE END -->

**Open advisory** opens the exact issued record. Check vessel identity, issuing port, validity, proposed speed/plan, comparison and assumptions. **Acknowledge receipt** records that the advisory was received; it does not agree to it. The acceptance control becomes available only after acknowledgement. **Accept** records agreement and returns “Accepted by Vessel” to Port and Company. A decline/rejection control, where present, is an explicit alternative response; closing the card is neither acknowledgement nor decline.

The recommendation, audit and freshness labels remain visible after response. An acknowledgement timestamp is an audit fact. The speed/ETA/wait numbers are still modelled unless the record explicitly cites an observation. [S7, S9]

### 5.2 Vessel navigation pages

| Page | Contents and interpretation | Main action |
|---|---|---|
| Bridge | Own passage, nearby traffic, advice and source status. | Follow the issued handoff without losing vessel context. |
| Route | Current/alternative passage geometry, arrival and exposure measures. | Inspect the retained plan and alternatives; no automatic execution. |
| Destination | Arrival-port pressure, band and modelled wait context. | Inspect date/basis and the destination port. Pressure and hours remain separate quantities. |
| Advisories | Scoped register with recommendation, states and audit. | Acknowledge, then accept/decline with the named control. |
| Alerts | Retained events touching this passage, with confidence/time/evidence. | Open the underlying event; an alert score is not a calibrated incident probability. |

## 6. Admin: National Command

<!-- FIGURE START:09-admin -->

![09-admin: /admin/radar](screenshots/09-admin.png)

**Figure 09-admin.** Local `/admin/radar`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Ports. The chapter text explains this region and its actions.

<!-- FIGURE END -->

National Command reads the network-wide retained picture. It does not remove Company privacy boundaries or make planned models operational.

| Panel or control | Meaning and units | Action |
|---|---|---|
| Now | Priority action/handoff summaries and Data now. | Open a relevant record; inspect responsible role. |
| Ports / national picture | Registered ports ranked by available pressure/day-1 forecast; counts of traffic and port states. Pressure uses the port-relative 0–100 scale. | Select a port to glide and open its state/forecast inspector. |
| Scenarios | Modelled shocks and their consequences where implemented. | Select/run the supported scenario and inspect assumptions. It is not an event confirmation. |
| Selected port / Open the twin | Port-specific evidence plus 3D entry. | Open that facility's schematic twin, not a live remote survey. |
| Action queue / Handoffs | Recorded needs/action states across permitted context. | Open source record rather than treating a priority as an order. |
| Traffic | Active traffic-basis counts and navigation states. | Inspect traffic and feed-adapter status. |
| Data now | Per-source health, dates and provenance. | Open checks/Sources; freshness and service status remain separate. |

### 6.1 Admin navigation pages

| Page | What each surface is for | How to read/use it |
|---|---|---|
| National Radar | Map, priorities, selected-port inspector and action queue. | Start from the highest relevant retained evidence, not map colour alone. |
| Global Eye | National events, cascades, lenses, attention and evidence. | Select a cause, then inspect the actual edges and sources. |
| Ports | Registered facilities and pressure/forecast ranking. | Sort/select a facility; compare dates before comparing scores. |
| Vessels | Traffic and adapter/feed status. | Distinguish generated replay from permitted observed AIS. |
| Companies | Carrier accounts and fleet scope. | Inspect permitted records; this is not a source of public cargo manifests. |
| Port Twins | Facility list/entry into schematics. | Open a modelled port scene and simulation. |
| Scenarios | Shock assumptions and propagation. | Run the explicit model and read its evidence; no scenario is silently published as news. |
| Missions | Retained/replayed incidents and scoring. | Inspect modelled outcomes and their eligibility/status. |
| Model Intelligence | Pipeline, benchmark/calibration and model evidence. | Read target definition, holdout scope and evaluation status. |
| Learning | Outcomes, reliability and policy evidence. | Separate real eligible targets from simulated/ineligible demo outcomes. |
| Specialists | Orchestration, tools, access ceiling and Critic trace. | Inspect rule routing and tool output; this is not an LLM conversation. |
| Data Sources | Provider catalogue, provenance, availability and retained products. | Follow source evidence/licence links and current/stale states. |
| System | Service, artefacts, releases and health. | Read exact build/source and service errors. A healthy service does not repair an expired upstream product. |

The screen-specific control index in chapter 12 records the labels, selectors and links actually present in the local captures. An error or unavailable state in a supporting page is documented as such; it is not replaced with an invented successful result.

## 7. Shared screens

### 7.1 Global Eye: follow the consequence, then inspect the evidence

<!-- FIGURE START:company-company-global-eye -->

![company-company-global-eye: /company/global-eye](screenshots/company-company-global-eye.png)

**Figure company-company-global-eye.** Local `/company/global-eye`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. World lens. The chapter text explains this region and its actions.

<!-- FIGURE END -->

Global Eye is available in Company, Port and Admin scopes. It combines the retained event register, the temporal relationship graph and engine-produced cascades. The scope changes which subjects/actions are relevant; it does not change what a source actually reported. Map pulses illustrate a causal-model path, not a sensor measurement travelling across the sea.

| Card, control or chart | What it shows, units and source | Click/action |
|---|---|---|
| Event register / event selection | Retained event identity, type, source/confidence, severity, valid time and status. Confidence and severity are labelled indices/categories, not a universally calibrated probability. | Select an event to reveal its affected chokepoints, lanes, hulls and ports. No selection means no claim that nothing is happening globally. |
| Projection time | Current graph view or a supported +hour projection. The temporal graph decides which relationships remain active. | Move the projection to re-query the same model at that instant. A future view is not a forecast observation. |
| Lens controls | Different views of the same retained world, including security/trade exposure when supported. | Change the displayed relationship layer/report. No new data is collected by changing a lens. |
| Action rail | Ranked attention items with ACT NOW, ACT SOON, WATCH, MONITOR or NO ACTION, intervention window, baseline/do-nothing result and recommended action when available. | Select to focus/reveal the subject; inspect evidence; use “What should we do?” where an engine decision is supported. |
| Cascade lanes and port rings | Server-produced affected entities and magnitudes. Read the legend/quantity units: hours, vessels, ratios or money are not interchangeable ring sizes. | Select the affected entity and follow the trace. The client draws the server's model; animation is explanatory only. |
| Evidence drawer | Step inputs/outputs, named conversion rule, catalogue edge, operational and financial effect, sources and declined computations. | Expand/read the trace; close evidence returns map area. An unavailable effect retains its reason instead of becoming zero. |
| Current-input / intelligence controls | Retained provider context versus explicitly declared scenario assumptions. | Inspect or create a supported frozen comparison. Input selection is not permission to overwrite real observations. |
| Command / specialist surface | Rule-routed tool invocation and trace. | Use a supported question/action. No LLM generates these consequence numbers. |
| Decision panel | The common options, robust view, Why and audited Decide workflow. | Follow §3.3. A model recommendation alone cannot issue the Port advisory. |

The event/cascade and exposure model is implemented deterministic/rule-based logic. Its presence on a map does not establish an independent prospective causal-validation result. Use Research's documented evidence rather than transferring the GBM forecast evaluation to the entire event pipeline. [S2, S6, S8]

### 7.2 Port twin: a simulation, not a surveyed terminal

<!-- FIGURE START:port-port-twin -->

![port-port-twin: /port/twin](screenshots/port-port-twin.png)

**Figure port-port-twin.** Local `/port/twin`, 1440 × 900. Numbered callouts:

1. JNPA / Nhava Sheva — Digital Twin. The chapter text explains this region and its actions.

<!-- FIGURE END -->

The twin uses miniature quay, crane, yard, vessel, truck and rail geometry. **SCHEMATIC** opens a tooltip explaining that it is not a surveyed port plan. Hull/crane motion is driven by modelled simulation steps; yard stacks/trucks illustrate modelled throughput. An animation is not evidence that those physical assets are operating now.

| Control/panel | Meaning and scale | Effect |
|---|---|---|
| Port name/code; berth/crane/block counts | The selected model's facility and number of configured objects. Counts describe model entities. | Change facility through the owning screen's context; do not infer current asset availability from count alone. |
| NOW / +h horizon buttons | NOW selects the twin's initial state; later buttons select modelled hours from that state. Here NOW does **not** certify current real-world terminal telemetry. | Sample the named simulation state. |
| Play / Pause | Shared simulation transport. It advances modelled hours, not provider time. | Start/stop playback. Hidden-tab/reduced-motion handling avoids unnecessary visual motion. |
| ×1 / ×10 / ×60 | Playback speed multiplier. ×60 is the theatre default. | Change playback speed, not the policy or outcome. Reduced motion suppresses automatic start; use Play explicitly. |
| Timeline scrubber | Position within the modelled run, in hours. | Seek to a state; both comparison panes sample the same hour. |
| Compare policies / Single twin | FCFS and constrained lookahead from the same initial snapshot. | Open/close the split comparison; it does not apply the winner to the real terminal. |
| Divider | Relative pane width. | Drag, or focus and use left/right arrow keys. It resizes presentation, not simulation. |
| Colour by / Utilisation | Berth occupancy and yard fill. | Tint ground pads with the non-orange single-hue ramp. Read each object's actual value in the inspector. |
| Dwell | Cargo residence in blocks, in hours as shown. | Change ground-pad colouring; it does not move cargo. |
| Crane workload | Accrued crane working hours in the model. | Compare workload pads/inspectors. |
| Queue | Waiting hours at anchorage positions. | Inspect where modelled waiting accumulates. |
| Storage pressure | Yard/shed capacity headroom/fill under the declared model. | Inspect capacity and occupied values. Do not read the ramp as the 0–100 national pressure index. |
| Selected-object orange outline | The currently selected berth, yard, shed, crane, hull, gate, vehicle, rail or quay. | Click an object to open its existing inspector with values and sources. Close clears selection. |
| Policy / optimiser table | Available simulated scheduling policies and ranked modelled results. | Select/run a policy and inspect its option. A result is a comparison under the same assumptions, not a guarantee. |
| Decision option badge | The scene is displaying an explicitly selected berth-plan option rather than generic playback. | Return to the comparison to review/approve through its audited boundary. |
| Weather status | Stored port weather and whether effects are allowed. | Read its date/status. Stale or unavailable weather has no miniature effects. Rain, flags and lighting are visualisations, not sensors. |

<!-- FIGURE START:twin-split-kpis -->

![twin-split-kpis: /port/twin](screenshots/twin-split-kpis.png)

**Figure twin-split-kpis.** Local `/port/twin`, 1440 × 900. Numbered callouts:

1. JNPA / Nhava Sheva — Digital Twin. The chapter text explains this region and its actions.

<!-- FIGURE END -->

**Split-pane KPIs:** Mean wait and mean turnaround are hours; missed departures is a count. They tick as the shared simulation hour advances. A dash before a completed call supplies no mean yet; it is not zero wait. The “24-hour result” winner names the policy that wins the **modelled objective**, or states a tie. It is the full-run result, not a claim of real saved hours. FCFS means first come, first served; constrained lookahead checks upcoming feasibility/commitments. Berth Q-learning was evaluated in simulation and rejected; its implementation is not the recommended winner. The timeline's base rate is accelerated: ×1 advances one modelled minute per second; ×60 advances one modelled hour per second while foreground rendering runs. [S6, S9]

### 7.3 Research: what has evidence, and what does not

<!-- FIGURE START:admin-research -->

![admin-research: /research](screenshots/admin-research.png)

**Figure admin-research.** Local `/research`, 1440 × 900. Numbered callouts:

1. RESEARCH, OPEN TO INSPECTION /. The chapter text explains this region and its actions.

2. Show the forecast. / Measure the error.. The chapter text explains this region and its actions.

3. Decision policy benchmark. The chapter text explains this region and its actions.

4. What the study found. The chapter text explains this region and its actions.

<!-- FIGURE END -->

Research is public evidence for the retained release. Its dates are result publication/benchmark dates, not a promise of current provider data. Downloads refer to that release's artefacts. **Paper under review** replaces the hidden-by-default paper PDF link; do not infer permission to publish a preprint from the presence of table extracts.

| Section / control | What the values mean | User action |
|---|---|---|
| Decision policy benchmark | Vessel mean regret **12.14 → 1.05 h** and p90 regret **42.1 → 0.0 h**, from **200** held-out cases, **190** scored by both compared policies. These are simulated hidden-truth results. Keeping the current plan also achieved **1.05 h** mean regret in this corpus; the headline alone does not demonstrate superiority to keep. [S3] | Open the benchmark source and read baselines/coverage. |
| Models against simple baselines | MAE, RMSE and signed bias in congestion-index points, 80% interval coverage as a percentage, interval width in points and rows as a count. Signed bias is observed minus predicted: positive means underprediction. | Compare models and download metrics for the same reporting rows. |
| Forecast horizons | Error by lead day. Model and naive-persistence lines use the same unit. | Change Compare model; read the per-horizon table/line. |
| Predicted versus observed | Date series for the selected model and lead, averaged across ports for display. Row-level errors are computed before this averaging. | Choose Reporting horizon and toggle bounds. Bands are predictive intervals, not confidence intervals on the mean chart line. |
| Calibration | Nominal versus empirical interval coverage and widths. | Inspect whether coverage and sharpness trade off; broad intervals can cover well without useful precision. |
| Feature ablations | Model variants on the documented chronological reporting block. | Compare the named variant with its baseline, not an unseen prospective trial. The page explicitly says this reporting holdout has previously been examined. |
| Cargo/paper findings | Synthetic cost-vs-time evidence, paired support, CIs, ablations and stress tests from the cited paper source SHA. | Expand methodology/limitations and use the exported tables. R5 is research-only; mean cost gains do not imply hours gains. |
| Public port cases | Source-linked public arrival/berth evidence where available, with timestamps and eligibility. | Open the archived source/record. One public example does not validate every waiting-time prediction. |
| Model status | Exact status/basis table reproduced below. | Check the producer before quoting a model result. |
| Download metrics / result links | Retained CSV/JSON/document artefacts for the selected release. | Download evidence; it does not retrain or refresh anything. |

| Research component | Exact evaluation status | Basis |
|---|---|---|
| GBM + conformal | Evaluated | Chronological port-pressure forecasts |
| HMM regimes | Evaluated · no gain | Forecast feature comparison |
| Temporal Fusion Transformer (TFT) | Implemented · unevaluated here | Optional forecast training path |
| Cargo cost model and decision rules | Evaluated | Synthetic cases |
| Berth Q-learning | Evaluated in simulation · rejected | Compared with constrained lookahead |
| Satellite scene detection | Planned | No deployed detection claim |
| HMM-driven Monte Carlo | Planned | No deployed coupling claim |
| Voyage reinforcement learning | Planned | No validated operational policy claim |

Source: the frozen build's `model-status.json` [S6]. “Evaluated” always inherits the stated target, dataset and assumptions. It is not shorthand for field validation.

### 7.4 Sources, Data now and the live pulse

<!-- FIGURE START:admin-sources -->

![admin-sources: /sources](screenshots/admin-sources.png)

**Figure admin-sources.** Local `/sources`, 1440 × 900. Numbered callouts:

1. Sources. The chapter text explains this region and its actions.

2. Model status. The chapter text explains this region and its actions.

3. AISStream websocket. The chapter text explains this region and its actions.

4. GDELT partitioned GKG discovery. The chapter text explains this region and its actions.

<!-- FIGURE END -->

| Field/control | Meaning and unit | Interpretation/action |
|---|---|---|
| Source name, provider/licence | The catalogue identity and its provenance/terms. | Follow source/terms links. A configured collector does not establish permission to republish its data. |
| Current | Retained data within that source's declared freshness policy. | Still distinguish observation from provider forecast. |
| Within expected lag | A daily product lies within an inferred publication lag. Amber-neutral communicates expected delay, not a service outage. | Read observation date, collection count and provisional estimate. No collection history means the estimate is not established. |
| Stale | Data outside policy. | Read Latest available and its age; do not relabel as present. |
| Unavailable / private trial | No usable/publishable workspace snapshot. | Read the reason. An API key alone does not grant retention/display rights. Replay remains primary where required. |
| Observed / available / checked / last success | Observation valid date, publication/availability and our collection success are different clocks. | Compare both data age and check age. A successful check of an unchanged daily product does not create a new observation. |
| Last error | Most recent recorded source failure/reason. | Diagnose a source failure separately from service health. An old error can coexist with a later success. |
| Data age / median lag | Elapsed time since the relevant source date; median collection/publication lag where measured. | Units are seconds formatted as minutes/hours/days. Missing history remains Unmeasured/Unavailable. |
| 7-day success rate / attempts | Successful source attempts divided by recorded attempts in the stated window. | A percentage without its attempt count is incomplete; it is not port coverage or a guarantee of current weather. |
| Port coverage | Current/total registered ports where supplied. | All-port delivery differs from per-attempt success. Never infer coverage from one successful port. |
| View modelled readings / View ECB reference rates | Retained provider values with validAt, value, unit and detail. | Expand to read snapshots. The handler reads the store; it does not call the external provider. |
| Recent source checks | Compact details under Data now: source status, last success, seven-day success and median lag. | Expand/collapse. Open Sources for the full catalogue. |
| Pulse dots and age counters | Green current; amber expected lag/stale with its word label; grey unavailable. | Hover for detail; click Sources. Colour alone must not be used to infer a source state. |
| Login Data service / service health | API/DB/disk/scheduler/write health, independent of upstream publication lag. | A healthy service can honestly display stale data. A failed service requires operational attention even if a cached map still draws. |

**Providers represented by the catalogue:** IMF PortWatch activity; Open-Meteo surface, marine and ensemble forecasts; AISStream trial; GDELT API/partitioned discovery; Copernicus Marine; INCOIS; IMD cyclone products; NHO NAVAREA VIII; Frankfurter/ECB FX; official PIB/port links; regional hazard feeds. The Sources card, licence evidence and actual status decide what is available. The catalogue is not a list of simultaneously live integrations. In the offline fallback, network calls are blocked and several cards correctly remain unavailable. [S2, S6, S8]

**Miniature weather in this release:** effects require a current stored hourly value for that port and a successful in-policy surface snapshot. The frozen build has its existing one-hour check-age gate. When stale/unavailable, rain/wind effects are suppressed and the label says so. The held weather branch changes issue-time semantics; it is not included in this guide's build. [S8]

## 8. The complete S10 golden path

Use **one browser tab and one Company demo session**. Switch roles inside that session. The following captures are from one connected local run of the existing panel acceptance path, with no provider calls. The run passed Company, Port, Vessel, outcome, Admin and Research checks with an empty console/API error list. The modelled wait values here are **7.00 → 3.00 h**; they are this captured fixture's values, not a promise that every run or real arrival has those waits.

### Step 1 — Company: calculate S10

From login, choose **Company demo**. In Fleet Command choose **Scenarios**, select **S10**, read and tick the acknowledgement for illustrative/fictional inputs, then **Calculate selected demonstration**. S10 compares a declared approach speed of **12 kn** with **10 kn**. The calculated comparison is a retained sandbox record. It is not observed terminal operations.

<!-- FIGURE START:00a-scenario -->

![00a-scenario: /company/overview](screenshots/00a-scenario.png)

**Figure 00a-scenario.** Local `/company/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Fleet. The chapter text explains this region and its actions.

<!-- FIGURE END -->

If **Show on map** is disabled, this comparison has no mapped alternative route. That is expected for this case. Do not invent a route by enabling a layer. **Propose to port** is not offered while the comparison is still pending in this flow.

### Step 2 — Company: open the owned-voyage review

Choose **Now** → **Fleet review queue · 3 voyages** → **Inspect review for PW Meridian**. Read the plan, reason, next role and source-coverage section. The queue may label replay/reassessment limits explicitly; the saved S10 comparison remains an illustrative demo review, not a new current-world assessment.

<!-- FIGURE START:00b-fleet-review -->

![00b-fleet-review: /company/overview](screenshots/00b-fleet-review.png)

**Figure 00b-fleet-review.** Local `/company/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Fleet. The chapter text explains this region and its actions.

3. Fleet decision review. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 3 — Company: inspect the 10 kn alternative

Choose **Open saved comparison**. In **Options**, select **Propose 10 kn on the declared passage**. Read the modelled speed, approach window, anchorage wait, fuel and assumptions. The captured wait reduction is four hours **within the declared scenario**. It is not a measured operational saving or an evaluated wait forecast.

<!-- FIGURE START:00c-alternative -->

![00c-alternative: /company/global-eye](screenshots/00c-alternative.png)

**Figure 00c-alternative.** Local `/company/global-eye`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Decision comparison. The chapter text explains this region and its actions.

3. Options2 / Robust. The chapter text explains this region and its actions.

4. World lens. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 4 — Company: approve the chosen option

Choose **Continue to Decide**, then the orange **Approve Propose 10 kn…** confirmation. The audit records REVIEWED and APPROVED. Selecting a row alone would not have recorded either transition.

<!-- FIGURE START:00d-company-decide -->

![00d-company-decide: /company/global-eye](screenshots/00d-company-decide.png)

**Figure 00d-company-decide.** Local `/company/global-eye`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Decision comparison. The chapter text explains this region and its actions.

3. Options2 / Robust. The chapter text explains this region and its actions.

4. World lens. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 5 — Company: confirm the handoff is waiting on Port

Return to Fleet Command and close the fleet review dialog if it covers the map. The handoff card says **Waiting on Port** and links to the saved comparison. Do not start a second demo to become Port.

<!-- FIGURE START:01a-waiting-on-port -->

![01a-waiting-on-port: /company/overview](screenshots/01a-waiting-on-port.png)

**Figure 01a-waiting-on-port.** Local `/company/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Fleet. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 6 — Switch role to Port

Use **Switch role → Port Authority**. The Port home shows **Needs your action** for PW Meridian. Choose **Review proposal**.

<!-- FIGURE START:02-port-home -->

![02-port-home: /port/overview](screenshots/02-port-home.png)

**Figure 02-port-home.** Local `/port/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Arrivals. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 7 — Port: review the Company's frozen comparison

The proposal shows the Company-approved **12 → 10 kn** change and **7.00 → 3.00 h assumed anchorage wait**. Read the same frozen inputs and assumed arrival limits. Choose **Review Company weather proposal**.

<!-- FIGURE START:03-frozen-comparison -->

![03-frozen-comparison: /port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f](screenshots/03-frozen-comparison.png)

**Figure 03-frozen-comparison.** Local `/port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

2. Passage schedule comparison, scroll horizontally for all measures. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 8 — Port: approve and issue

In **Decide**, choose **Approve and issue to vessel**. This confirmation performs the existing review, approval, draft handoff, under-review and issue transitions and retains them in the audit. A separate hand-in/open/issue click chain is not required for this proposal.

<!-- FIGURE START:03a-port-decide -->

![03a-port-decide: /port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f](screenshots/03a-port-decide.png)

**Figure 03a-port-decide.** Local `/port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

2. Decision comparison. The chapter text explains this region and its actions.

3. Options2 / Robust. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 9 — Port: check issue, and leave outcome alone

The proposal/advisory now records issue to Vessel. **Run frozen demo outcome** is disabled until Vessel acceptance. Do not try to bypass that gate.

<!-- FIGURE START:04-port-issued -->

![04-port-issued: /port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f](screenshots/04-port-issued.png)

**Figure 04-port-issued.** Local `/port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

2. Decision comparison. The chapter text explains this region and its actions.

3. Options2 / Robust. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 10 — Switch role to Vessel and open the advisory

Use **Switch role → Vessel Bridge**. The Bridge's **Needs your action** card has **Open advisory** for the issued record. Open it and inspect the recommendation, vessel, port, validity and audit.

<!-- FIGURE START:05-bridge -->

![05-bridge: /vessel/overview](screenshots/05-bridge.png)

**Figure 05-bridge.** Local `/vessel/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Traffic. The chapter text explains this region and its actions.

3. Passage · PW Meridian. The chapter text explains this region and its actions.

<!-- FIGURE END -->

<!-- FIGURE START:05a-vessel-open-advisory -->

![05a-vessel-open-advisory: /vessel/advisories?advisory=ADV-INPRT-8A77731C7A](screenshots/05a-vessel-open-advisory.png)

**Figure 05a-vessel-open-advisory.** Local `/vessel/advisories?advisory=ADV-INPRT-8A77731C7A`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 11 — Vessel: acknowledge receipt

Choose **Acknowledge receipt**. The audit gains an acknowledged entry. The app offers acceptance only after this receipt is recorded. Acknowledgement itself does not accept the recommendation.

<!-- FIGURE START:06-vessel-acknowledged -->

![06-vessel-acknowledged: /vessel/advisories?advisory=ADV-INPRT-8A77731C7A](screenshots/06-vessel-acknowledged.png)

**Figure 06-vessel-acknowledged.** Local `/vessel/advisories?advisory=ADV-INPRT-8A77731C7A`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 12 — Vessel: accept

Choose **Accept**. The audit gains acceptance, and Company and Port receive **Accepted by Vessel**. The accepted recommendation can now supply the Bridge speed dial.

<!-- FIGURE START:07-vessel-accepted -->

![07-vessel-accepted: /vessel/advisories?advisory=ADV-INPRT-8A77731C7A](screenshots/07-vessel-accepted.png)

**Figure 07-vessel-accepted.** Local `/vessel/advisories?advisory=ADV-INPRT-8A77731C7A`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 13 — Port: record the frozen demo outcome

Switch to **Port Authority** → **Review accepted proposal** → **Decide**. **Run frozen demo outcome** is now enabled. Use it once. The result is explicitly **Simulated demo outcome**, with `eligibleForRealTarget=false`. It must not enter real-target scoring.

<!-- FIGURE START:07b-port-ready-for-outcome -->

![07b-port-ready-for-outcome: /port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f](screenshots/07b-port-ready-for-outcome.png)

**Figure 07b-port-ready-for-outcome.** Local `/port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

2. Decision comparison. The chapter text explains this region and its actions.

3. Options2 / Robust. The chapter text explains this region and its actions.

<!-- FIGURE END -->

<!-- FIGURE START:08-port-outcome -->

![08-port-outcome: /port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f](screenshots/08-port-outcome.png)

**Figure 08-port-outcome.** Local `/port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 14 — Company: confirm completion

Switch to **Fleet Command**. The handoff says **Outcome completed**. Its advisory link opens the same record and audit. Completion closes this modelled workflow; it is not a report of a real completed voyage.

<!-- FIGURE START:08a-company-outcome -->

![08a-company-outcome: /company/overview](screenshots/08a-company-outcome.png)

**Figure 08a-company-outcome.** Local `/company/overview`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Fleet. The chapter text explains this region and its actions.

<!-- FIGURE END -->

### Step 15 — Show Admin and Research evidence

Switch to **National Command** to show network scope. Open **Research** to show the decision benchmark, the current-plan baseline and the model-status panel. Keep the simulated benchmark's scope and the paper-under-review label in the explanation. The held-out comparison is separate from the single S10 demo.

<!-- FIGURE START:09-admin -->

![09-admin: /admin/radar](screenshots/09-admin.png)

**Figure 09-admin.** Local `/admin/radar`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Now / Ports. The chapter text explains this region and its actions.

<!-- FIGURE END -->

For a guided version, sign out and use **Start the 3-minute demo** from login. Story mode performs the same audited sandbox actions, with coach marks and Back/Next. Do not describe the guided path as a prerecorded film.

## 9. Glossary and decision rules

### 9.1 Honesty and evidence labels

| Label | Plain-language meaning |
|---|---|
| DEMO | An isolated demonstration session with declared demo entities and actions. It is not operator authority over a real port or ship. |
| SIMULATED / MODELLED / modeled | Computed from a model and its assumptions. A simulation can be reproducible without being an observation. |
| SIMULATED REPLAY | Generated traffic shown on a replay timeline. It is not live AIS, even when the symbols move smoothly. |
| REPLAY | A retained/frozen or accelerated timeline. Read its timestamp and rate. The world clock and traffic clock are distinct. |
| LIVE | Only the specific source or clock within its policy. “World clock: LIVE” means the operational clock follows wall time; it does not certify all source data. |
| CURRENT / within policy | Meets that source's declared freshness rule. A current provider forecast is still a forecast. |
| CACHED LIVE | A cached product within the displayed policy; no claim of a fresh network request per screen. |
| STALE | Retained data beyond policy. Read the last available date and age. |
| Latest available | Most recent retained usable snapshot, potentially old. It must not be read as “now”. |
| Within expected lag | The observation date lies within an estimated publication lag for a daily source. The estimate can be provisional and based on a small number of collections. |
| IMF publication lag | Delay between the IMF observation date and what the provider has published/what has been collected. An old date is not automatically a broken importer. The stored publication/check evidence is needed to distinguish them. |
| Checked … · issued ~… | **Held/unreleased wording, absent from frozen 3aa2859.** “Checked” means our fetch/check time; “issued” means a forecast issue/model time or an explicitly estimated surrogate. `~` means estimated from when forecast values last changed because the provider does not publish the model run time. Do not tell the panel that this release already has that display. |
| EXPIRED / expired targets | The retained forecast's target dates no longer cover the present. Its historical values are not present predictions. |
| REFRESH PENDING / retained map data | A newer usable product has not replaced the retained one. A drawing can remain available without fresh data. |
| ASSUMPTION / ILLUSTRATIVE INPUTS | Declared inputs supplied to make a scenario calculable. They are not measured conditions or source-verified events. |
| ORIGIN UNKNOWN | The map lacks an established origin for the displayed field. Do not invent a current issuance time. |
| unknown / Unknown | A required term or fact has not been established. For example, missing coverage/exclusions cannot safely be priced as no risk. |
| unavailable / Unmeasured / — | No usable value/history is supplied. The reason matters; these labels are not zeros. |
| SCHEMATIC | Geometry illustrates topology/operations. It is not a surveyed or navigation-grade port plan. |
| NON-NAVIGATIONAL | The basemap/geometry must not be used for safe navigation. |
| SHADOW / COMPANY_PRIVATE | Analysis is a scoped research/shadow report. Its values do not automatically replace the active operational recommendation. |
| RESEARCH_ONLY / R5 research-only | Not promoted to the operational policy, regardless of an interesting synthetic result. |
| Evaluated | Tested on the stated target/corpus. Read whether the evidence is chronological, synthetic or simulated. |
| Implemented · unevaluated here | Code exists, but this release's Research evidence does not establish its performance. |
| Evaluated · no gain | Tested, without demonstrated gain in the stated comparison. |
| Evaluated in simulation · rejected | Tested in a simulator and not adopted as the policy. |
| Planned / proposed | A concept or future component, not an implemented validated output. |
| PASS / PASS WITH WARNINGS / REJECT | Deterministic Critic/constraint checks on a decision. They are not an independent regulator's approval. |
| ACT / KEEP CURRENT PLAN / WAIT FOR MORE INFORMATION | The incumbent's recommendation kind. Human review and state transitions still apply. |
| SIMULATED_DEMO_OUTCOME / ineligible for real target | A demo-generated outcome. It is explicitly excluded from real-world outcome learning/scoring. |
| Paper under review | Table extracts can be shown, but the public paper-PDF link is disabled by default pending publication permission. |

### 9.2 Decision rules

These rules operate on the same declared feasible options and modelled futures in their documented research comparison. They optimise different objectives. The word “best” is incomplete without naming the objective and support. [S4, S5]

| Rule | Plain words | Limitation |
|---|---|---|
| Robust incumbent | Evaluate vessel interventions across FIZZLE, SHORT, BASE and LONG disruption horizons. Recommend intervention only when its robustness/guard checks justify it; otherwise retain the current plan or wait. | It is not a calibrated probability distribution over closure durations. PORT and CARGO retain their documented incumbent logic where that duration model does not apply. |
| R1: expected cost | Choose the feasible option with the lowest modelled mean cargo/commercial loss. | Cheap on average can still be unpleasant in the tail. It is cost-first, not delay-first. |
| R2: chance-constrained | Minimise expected cost among options meeting the declared upper bound on priority-cargo deadline-miss probability. | If none meets the declared constraint, abstain. Coverage and what happens after abstention must be reported; comparing only its accepted pairs can bias interpretation. |
| R3: CVaR95 | Choose the option with the lowest average cost in the worst 5% of modelled outcomes. | A lower extreme-tail average can cost more in typical cases or time. CVaR estimation has sampling error. |
| R4: robust on cost | Minimise worst regret against the best option across the common sampled futures, on the cost objective. | Worst-case preference is objective- and scenario-dependent; it is not the same rule as the operational vessel incumbent. |
| R5: hybrid gate | Consider an intervention only if its probability of beating keep passes the declared gate, its tail cost is no worse and the chance limit holds; then minimise expected cost. Otherwise keep. | Research-only. The study's identical choices for R1 and R5 mean a gain cannot automatically be credited to the hybrid gate. |

**Regret** is realised chosen loss minus realised best-feasible loss under the evaluation truth. **Expected regret** is under the decision-time model. **Realised regret** is under the hidden evaluation truth/outcome. **Cost regret** is money; **time regret** is hours. **VaR95** is the 95th-percentile loss threshold. **CVaR95** is the average upper-tail loss, with fractional treatment at a probability atom. **p90** is the 90th percentile. **CI** is a confidence interval on an estimated result; it differs from a predictive interval for a future outcome. A Pareto frontier identifies trade-offs rather than one universal winner.

### 9.3 Abbreviations and displayed terms

| Term | Meaning |
|---|---|
| AIS / LIVE AIS | Automatic Identification System transponder observations; only call the layer live when permitted, available and within policy. |
| MMSI / IMO | Maritime Mobile Service Identity / International Maritime Organization vessel identification number. |
| COG / SOG / HDG | Course over ground / speed over ground / heading. Course and heading need not be identical. |
| ETA / ETD / ATA | Estimated arrival / estimated departure / actual arrival where explicitly observed. |
| UTC / Z / IST | Coordinated Universal Time / its Z suffix / India Standard Time. Application evidence times commonly use UTC. |
| kn / nm / h / d / mm / m / ° | Knots / nautical miles / hours / days / millimetres / metres / degrees. |
| TEU / FEU | Twenty-foot / forty-foot equivalent container unit. Counts and capacity require the printed unit. |
| mv / moves | Container handling moves in the terminal model, not vessel count. |
| FCFS | First come, first served scheduling baseline. |
| RTG | Rubber-tyred gantry crane in the schematic yard. |
| LNG | Liquefied natural gas; ship class can be depicted with dome-shaped tanks. |
| JNPA / JNP / INNSA | Jawaharlal Nehru Port Authority / its short chart label / the registered port code used here. |
| KDL / PRT / MAA | Short chart labels for Kandla, Paradip and Chennai; use the port inspector for the unambiguous registered name/code. |
| GBM / TFT / HMM | Gradient boosting machine / Temporal Fusion Transformer / hidden Markov model. Their evaluation statuses differ; see §7.3. |
| HSMM | Hidden semi-Markov model: a regime model with an explicit state-duration/dwell representation. A diagnostic state is not a validated causal forecast driver. |
| ML / RL | Machine learning / reinforcement learning. Their presence in a component name does not imply promotion or field validation. |
| MAE / RMSE | Mean absolute error / root mean squared error. Here forecast errors use pressure-index points. |
| Q10 / Q50 / Q90 | 10th / 50th / 90th predictive quantiles. Q10–Q90 forms the displayed central 80% interval. |
| MC / PRNG / Sobol | Monte Carlo / pseudorandom number generator / low-discrepancy sampling sequence. Sampling is not an observation. |
| SE / CRN | Standard error / common random numbers. They quantify Monte Carlo precision and paired simulation efficiency, not real-world model accuracy. |
| R1–R5 / CVaR / VaR | Research decision rules / conditional value at risk / value at risk; defined above. |
| USD / INR / FX / ECB | US dollars / Indian rupees / foreign exchange / European Central Bank. FX source dates matter. |
| CIF / deductible / premium | Cost, insurance and freight valuation / retained insured loss / insurance charge. Declared assumptions do not establish an actual policy's coverage. |
| OOG / DRY | Out-of-gauge cargo / ordinary dry cargo, as declared in the consignment fixture. |
| LOA / beam / draught | Length overall / vessel width / depth below the waterline, in the printed length unit. |
| GT / GRT | Gross tonnage / gross register tonnage. These are ship-size/tonnage bases, not cargo weight; retain the tariff source's exact basis. |
| CPA | Closest point of approach under the stated constant-course/speed assumption. It is not a navigation safety guarantee. |
| LR / flag codes | `LR` is Liberia in the displayed vessel flag field. Country/flag identifiers are separate from class and navigation status. |
| CC BY 4.0 | Creative Commons Attribution 4.0 licence. Attribution and the provider's applicable terms still matter. |
| ERA5 / reanalysis | A historical atmospheric reanalysis product; not a direct port-station ground-truth observation. |
| ICON / GFS | Numerical weather model families used in the cited provider blend; the Global Forecast System is GFS. Read the retained provider/source rather than assuming a particular run time. |
| RBI / TAMP | Reserve Bank of India / Tariff Authority for Major Ports, named in archived rate/FX provenance. An archived tariff is not automatically today's applicable rate. |
| LOCODE | UN location code identifying a trade/transport location. Registered codes such as INNSA are used as unambiguous keys. |
| NNE / NW / compass letters | North-northeast / northwest; compass labels accompany a bearing in degrees. |
| D1 / D3 / D10 / T0 | Forecast lead-day labels / the model's declared initial instant. They are offsets, not publication dates. |
| SQ | The published berth identifier in the MV. GLAD YOUNG public case; retained as written, without inventing an expansion. |
| PDF / CSV / JSON / KB | Portable Document Format / comma-separated values / structured JSON data / kilobytes as labelled for an artefact. |
| Reefer / demurrage / detention | Refrigerated container / terminal dwell charge / equipment-outside-terminal charge, under the declared cost model's clocks. |
| GA / war risk | General average / war-related insured risk. Missing declarations or exclusions remain explicit unknowns. |
| IMF PortWatch | International Monetary Fund's lagged port-activity product, not an instantaneous harbour counter. |
| NHO / NAVAREA VIII / IX | National Hydrographic Office / relevant maritime navigational-warning regions. Validity and voyage region matter. |
| NAVCEN / USCG | US Navigation Center / US Coast Guard. US notices must not be presented as Indian-lane notices. |
| IMD / RSMC | India Meteorological Department / Regional Specialized Meteorological Centre for cyclone products. |
| INCOIS | Indian National Centre for Ocean Information Services. A catalogue entry does not establish machine-readable reuse permission. |
| GDELT / GKG | Global Database of Events, Language and Tone / Global Knowledge Graph discovery data. A news lead is not a verified operational fact. |
| GDACS / PIB / RSS | Global Disaster Alert and Coordination System / Press Information Bureau / web feed format. |
| API / SSE / DB | Application programming interface / Server-Sent Events / database. SSE updates retained state; it is not a provider feed by itself. |
| SHA / hash / seed | Version identifier / content fingerprint / reproducible random initialisation. None is a freshness date or a validation score. |
| DEMO-ID / advisory ID / decision ID | Identifiers linking sandbox and audit records. A new sandbox will have different IDs. |
| LLM / specialist / Critic | Language model / rule-routed tool module / deterministic decision-check module. PortWatch's specialists are not an LLM. |

Port names, country/currency codes and source IDs are identifiers rather than numerical measures. Use their inspector/catalogue label rather than guessing an expansion from a short map label.

## 10. How it works underneath

### 10.1 Page one: from a provider to a reviewable forecast

**Collection and storage.** A source collector fetches according to its source configuration, permission and cadence. Collection success/error and dated snapshots are retained. Request handlers read that store instead of calling providers when a user opens a page. This makes the screen reproducible and prevents a busy panel session from multiplying external requests. Retries, backoff and circuit state belong to collection, not to a hidden browser refresh. The offline panel runtime blocks external provider access altogether. [S2, S8]

**Dates and provenance.** Observation time, provider availability, our successful check and forecast origin are separate facts. A daily activity product can be current for its publication cadence yet have an observation date in the past. A weather forecast can have a future valid hour and an older origin. The source health layer compares the relevant date with policy; the API service-health layer separately checks its own ability to serve, open stores, schedule and write. Provenance carries the source, timestamp, method and scenario/assumption basis into a decision. Missing provenance remains missing.

**Port-pressure target.** The observed pressure proxy compares trailing vessel calls with the port's own history. Its 0–100 scale has 50 at that port's baseline. It is not a universal capacity percentage and does not directly observe berth waiting. The forecast pipeline uses the available port-day panel and bounded features. The evaluated GBM predicts pressure quantiles, with conformal calibration for empirical interval coverage. The HMM/HSMM operating-regime path supplies labelled state/transition diagnostics; its tested forecast feature addition showed no gain. TFT exists as an optional training path, but the Research status is implemented and unevaluated here. [S1, S2, S6]

**Reading evaluation.** Chronological splits respect the direction of time. MAE and RMSE measure pressure-point errors; coverage/width assess uncertainty. The Research page's reporting holdout has already been examined, and feature ablations do not make it a new untouched trial. This guide does not claim new prospective forecasting results. A model can fit the pressure proxy well and still lack validated vessel-wait prediction. Reusing a forecast in a scenario does not transfer its evaluation to every downstream cost or policy output.

**World state and relevance.** Events are deduplicated/corroborated and connected to chokepoints, lanes, vessels and ports using catalogued relationships and validity. The cascade records named transformations and units. Attention combines the affected subject, action window, no-action result and feasible recommendation. The frontend draws this returned state; it does not invent a consequence from an animation. Source links, declined computations and missing edges are part of the explanation. [S8]

### 10.2 Page two: from alternatives to an accountable handoff

**Decision engine.** Domain solvers construct explicit vessel, port or cargo problems from frozen inputs. Feasibility removes options that violate declared constraints and retains the reason. The simulator returns structured measures with values, units, availability and assumptions. A deterministic Critic checks the comparison. The robust vessel incumbent evaluates disruption horizons and guard conditions rather than pretending closure duration has a calibrated distribution. ACT, KEEP and WAIT are recommendations presented to a human. [S3, S4]

**Monte Carlo cargo research.** The shadow cost model evaluates the same available options across common sampled futures. Costs can include late delivery, demurrage/detention, reefer deterioration and declared war-risk/insurance terms. Correlation, FX and missing coverage must remain explicit. Common random numbers help compare paired options; fixed seeds, hashes and declared sampling-error checks support reproducibility. R1–R5 select by different cost/risk objectives. Hidden synthetic truths enable controlled regret comparisons but create a circularity risk: a simulator is not proof of real-world calibrated loss. R5 is not promoted. [S5]

**Specialists, without a language model.** The console routes supported questions by rules to bounded tools such as port/forecast, weather, events/exposure, routing, cargo, twin, provenance and learning. It records tool names, success/failure, elapsed time, producer and access ceiling. The orchestration ceiling is PROPOSE; there is no autonomous execution or automatic human approval. The appearance of an “agent” or “copilot” label does not imply an LLM. Unsupported/missing input produces a partial or blocked result rather than a fabricated number. [S8]

**Twin.** A discrete-event model advances arrivals, queueing, berth service, departure commitments and resource/yard effects. The miniature samples that logical state: hull locations, crane work and throughput illustrations follow the modelled hour. FCFS and constrained lookahead run from the same snapshot for a fair split view. The winner is on the declared simulated objective. Geometry remains schematic; the Q-learning candidate was rejected in the documented simulation comparison. [S6, S9]

**Audit and outcome.** The UI's shorter confirmations still record each underlying transition. Company review/approval creates a proposal for Port. Port review/approval/handoff/issue creates a Vessel advisory. The Vessel records receipt before acceptance. Port can then run the explicitly frozen demo outcome. Company completion is read from that record, not inferred from the parcel animation. Real-target eligibility is separate: the demo outcome is not eligible. IDs link the frozen problem, option, handoff, advisory and audit; the source/date/assumption trail lets the reviewer reconstruct why a number was shown. [S7, S9]

## 11. One-page panel quick reference

**Open:** <http://127.0.0.1:4264/login>. **Start:** in `D:\LogisticOptimization-_Capstone_168\work\ui-main-release`, run `.\start-panel.ps1`; wait for READY and SHA `3aa2859…`. Use one tab and one demo sandbox. Keep all fictional, simulated and stale labels visible.

**Click path:** Company demo → Scenarios → S10 → acknowledge illustrative inputs → Calculate → Now → Fleet review queue → PW Meridian → Open saved comparison → select 10 kn → Continue to Decide → Approve. Switch role Port → Needs your action → Review proposal → Review Company weather proposal → Approve and issue to vessel. Switch role Vessel → Open advisory → Acknowledge receipt → Accept. Switch role Port → Review accepted proposal → Decide → Run frozen demo outcome. Switch Company → Outcome completed. Admin → National Command. Research → benchmark and model status.

| # | Number to remember | Meaning and evidence |
|---|---|---|
| 1 | **0–100 pressure points** | Port-relative activity proxy, not percent capacity. [S1] |
| 2 | **50 pressure points** | That port's own historical baseline. [S1] |
| 3 | **0–1 exposure index** | A composite relevance/risk index, not loss probability. [S1] |
| 4 | **80% forecast band** | Q10–Q90 pressure interval; targets and origin must still be valid. [S1, S6] |
| 5 | **12 → 10 kn** | S10's declared speed comparison, not a real navigation order. Figure 03a-port-decide. |
| 6 | **7.00 → 3.00 h** | This capture's assumed anchorage wait; four modelled hours difference. Figure 03a-port-decide. |
| 7 | **12.14 → 1.05 h** | Mean vessel regret, expected-value policy versus robust incumbent in the simulated benchmark. Keep also has 1.05 h. [S3] |
| 8 | **42.1 → 0.0 h** | p90 regret in that same comparison. Not a guarantee for a real voyage. [S3] |
| 9 | **200 cases; 190 paired** | Held-out vessel corpus size and common scoreable support. [S3] |
| 10 | **USD 9,121 less cost regret; 70.7 h more time regret** | Cost-first versus incumbent on 182 paired synthetic cargo cases. The trade-off is the point; it is not live savings. [S5, S6] |

**If questioned:** pressure forecasting is evaluated; TFT is not evaluated here; HMM feature addition showed no gain; berth Q-learning was rejected; R5 stays research-only; specialists use rules/tools, no LLM. An expired forecast is historical. A moving map/twin is not a live sensor feed. Use the Source/Why/audit links rather than guessing.

## 12. Screen-by-screen control index and evidence

### 12.1 Source register

All paths are in the same committed reference tree, `3aa2859`, unless a source SHA is explicitly given. Relative links below open the underlying source from the Markdown version; the GitHub copies preserve the same paths.

| ID | Committed source | What it supports |
|---|---|---|
| S1 | [UI_NUMBERS](../UI_NUMBERS.md) and [DATA_AUDIT](../DATA_AUDIT.md) | Pressure/exposure units, bands, history and observed target meaning. |
| S2 | [DATA_SOURCES](../DATA_SOURCES.md) and [DATA_AUDIT](../DATA_AUDIT.md) | Provider provenance, observation/model distinctions and availability limits. |
| S3 | [DECISION_BENCHMARK](../DECISION_BENCHMARK.md) | Fixed corpora, metrics, baselines, paired support and regret results. |
| S4 | [ROBUST_DECISIONS](../ROBUST_DECISIONS.md) and [DECISION_POLICY_GATE](../DECISION_POLICY_GATE.md) | Incumbent horizons, guard/promotion logic and R5 research gate. |
| S5 | [paper METHODS](../paper/METHODS.md), [RESULTS](../paper/RESULTS.md), [THREATS](../paper/THREATS.md) | Cost model, R1–R5, synthetic-truth limits and cost/time trade-offs. |
| S6 | [model-status.json](../../india-portwatch-terminal/src/data/model-status.json), [paper-findings.v1.json](../../india-portwatch-terminal/src/data/paper-findings.v1.json) | Exact visible model status and extracts from paper source `92567c527a424c57cc392bc86b175a9a7903299d`. |
| S7 | [panel-smoke](../../india-portwatch-terminal/qa/panel-smoke.mjs), [StoryCoach](../../india-portwatch-terminal/src/components/app/StoryCoach.tsx), [decision-confirmation](../../india-portwatch-terminal/src/services/decision-confirmation.ts) | Actual golden path, Story actions and audited shorter confirmations. |
| S8 | [navigation](../../india-portwatch-terminal/src/components/app/navigation.ts), [SourceHealth](../../india-portwatch-terminal/src/components/app/SourceHealth.tsx), [miniature weather](../../india-portwatch-terminal/src/components/miniature/use-port-weather.ts), [AgentConsole](../../india-portwatch-terminal/src/components/agent/AgentConsole.tsx) | Route/control meanings, freshness/miniature gate and tool ceiling. |
| S9 | [PortTwinScreen](../../india-portwatch-terminal/src/components/twin/PortTwinScreen.tsx), [TwinTransport](../../india-portwatch-terminal/src/components/twin/TwinTransport.tsx), [DecisionPanel](../../india-portwatch-terminal/src/components/decision/DecisionPanel.tsx), [handoff card](../../india-portwatch-terminal/src/components/advisory/WorkspaceHandoffCard.tsx) | Schematic model, speed/clock, measures and handoff/audit rendering. |
| S10 | [start-panel](../../start-panel.ps1) and [stop-panel](../../stop-panel.ps1) | Local ports, process startup, SHA/health readiness and stop behaviour. |

### 12.2 Capture boundary and limitations

The capture manifest records each figure's route, viewport, callout positions, visible text and controls. It contains demo records only; no credentials or raw backup/state files are included. All HTTP browser traffic was restricted to localhost; the source runtime was the frozen build. Screenshots are evidence of a retained local replay, not a current-production report.

The golden-path report has eight passing beats and no console/API errors. The wider read-only screen library also visited pages that ask for offline weather-verification products: four requests to `/api/demo/terminal/weather/verification` returned 503 across Port/Admin supporting pages. Those products are unavailable in this local backup/runtime. Their unavailable panels are documented; the S10 handoff does not depend on them. No source data, honesty label, assertion or application logic was changed to hide these responses.

Source freshness ages can advance between captures; demo/advisory IDs also differ between independently started sessions. The same screen can show a different status after a recorded transition. Refer to chapter 8 for the single connected golden-path session. The next index groups repeated row controls by their interaction pattern rather than treating every fictional hull name as a separate feature. The complete unabridged control labels remain in `screenshots/CAPTURE_INVENTORY.json`.























<!-- GENERATED INDEX START -->

### 12.3 Captured control reference

Common header, navigation, source-strip, map and clock controls are defined in chapter 2. This index lists additional named controls by route. Repeated fictional vessel/port rows share the row-selection behaviour described in the role chapter. Empty/unlabelled controls remain in the machine-readable inventory for audit; no capability is invented for them.

#### Repeated named controls

These controls recur on several routes. Their state belongs to the panel/clock named on screen.

| Control | Type / state | Meaning and effect |
|---|---|---|
| +12h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| +24h | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| +3h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| +48h | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| +6h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| +72h | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| 01 Company | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 02 Port | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 03 Vessel | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| AD Admin demonstrator | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| All types | button | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |
| Anchored | button | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |
| Ask the world ⇧⌘K | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Assumed Suez restriction · fictional demo 8 affected 2 hulls | button | Select or acknowledge a declared demonstration input; it remains fictional/modelled, never observed operations. |
| Basemap: Natural Earth · non-navigational | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Bulk carrier | button | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |
| CCU | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| CD Company demonstrator | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| COK | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Cargo | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Chokepoints | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Container | button | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |
| Decline | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Demo role: Fleet Command | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Demo role: National Command | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Demo role: Port Authority | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Demo role: Vessel Bridge | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| ENR | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Financial | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Forecast lead time in hours | input | Edit the labelled scenario, display or query field. Its parent card defines unit and range; no independent validation claim follows from entry. |
| General cargo | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Global intelligence | a | Navigate to `/explore`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Graticule | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Hide action queue | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Inbound | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Intelligence | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| JNP | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| KDL | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| LNG / LPG | button | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |
| Layers and filters | button | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |
| MAA | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| MRM | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| MUN | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Moored | button | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |
| NML | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| NOW | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Now | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Operations | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Outbound | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| PD Port demonstrator | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| PRT | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Passenger | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Past track | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Pause replay | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| Play cascade | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| Play the forecast forward | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| Port approach | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Ports | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Predicted positions | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Recent source checks | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Reset | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| Reset both clocks to their data origins | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| Reset view | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| RoRo / vehicle | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Run specialist checks | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| SIGNALS ais eve mar wea | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Scenarios | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Search vessels, ports and chokepoints | input | Edit the labelled scenario, display or query field. Its parent card defines unit and range; no independent validation claim follows from entry. |
| Security | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Selected route | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Service | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Service / tug | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Shipping corridors | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Start | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Storm cells | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| TUT | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Tanker | button | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |
| Underway | button | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |
| VD Vessel demonstrator | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| VTZ | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Velocity leaders | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Vessel traffic | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| WHY | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| Waiting | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Weather | button | Inspect/filter the retained weather field or evidence. Read its printed unit, valid time, source and stale/unavailable label. |
| Weather composite | button | Inspect/filter the retained weather field or evidence. Read its printed unit, valid time, source and stale/unavailable label. |
| What should we do? | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| Why | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Wind flow | button | Inspect/filter the retained weather field or evidence. Read its printed unit, valid time, source and stale/unavailable label. |
| Zoom in | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Zoom out | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| field | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| reset | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| ×1 | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| ×10 | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| ×240 | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| ×60 | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |

#### `/tour`

Capture evidence: `00-tour.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Skip to chapter | a | Navigate to `#tour-card`; the active role and sandbox still apply. No approval is recorded by navigation. |
| PortWatch X, back to start | a | Navigate to `#tour-start`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Research evidence | a | Navigate to `/research`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Source | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Open the role demos | a | Navigate to `/login`; the active role and sandbox still apply. No approval is recorded by navigation. |
| 0: Overview | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 1: Sense | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 2: Decide | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| 3: Berth | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 4: Cargo | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 5: Command | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |

#### `/login`

Capture evidence: `00-login.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Start the 3-minute demo | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Vessel demo | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Company demo | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Port demo | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Admin demo | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Operator access | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| name@authority.gov.in | input | Edit the labelled scenario, display or query field. Its parent card defines unit and range; no independent validation claim follows from entry. |
| •••••••• | input | Edit the labelled scenario, display or query field. Its parent card defines unit and range; no independent validation claim follows from entry. |
| Take the tour → | a | Navigate to `/tour`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Live status Data service Reachable Degraded · latest available data ▾ | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |

#### `/company/overview`

Capture evidence: `company-home.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Fleet | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Fleet review queue · 3 voyages ↗ | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| PortWatch Demo Shipping | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 24h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 48h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 72h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 168h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Fleet data and scope | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Pages, ports, hulls, scenarios | combobox | Select or acknowledge a declared demonstration input; it remains fictional/modelled, never observed operations. |
| Close | button | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |
| Ships | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Port exposure | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| PW Konkan clear PWD-003 Persian Gulf ↔ India ITGOA → INNSA ETA 16 Nov 12:00Z | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Shipping demonstration scenario | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| Calculate selected demonstration | button · disabled in capture | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| Show on map | button · disabled in capture | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| See full comparison | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Export inputs and result | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Expand review | button | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |
| Close fleet review | button | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |
| Search fleet review | input | Edit the labelled scenario, display or query field. Its parent card defines unit and range; no independent validation claim follows from entry. |
| Fleet review category | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| Refresh retained state | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Inspect review for PW Meridian | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Inspect review for PW Coromandel | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Inspect review for PW Konkan | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Paradip destination context · LATEST_AVAILABLE | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Open saved comparison | a | Navigate to `/company/global-eye#fleet-review?vesselId=PWD-001&decisionId=dec-arrival-ef7d1fd298e3d7282d7f&optionId=passage-keep_plan-7e14237a58f13367518d&episodeId=call-2ae1d8a4fed337f779c11c116f7567b2`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Reasons and retained plan basis | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Previous page | button · disabled in capture | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |
| Next page | button · disabled in capture | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |
| Coverage, policy and separate source leads | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Inspect all discovered events and voyage relations | a | Navigate to `/company/global-eye#intelligence-review`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Open Company comparison | a | Navigate to `/company/global-eye#fleet-review?vesselId=PWD-001&decisionId=dec-arrival-ef7d1fd298e3d7282d7f&optionId=passage-slow_steam-7e14237a58f13367518d`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Open advisory | a | Navigate to `/company/advisories?advisory=ADV-INPRT-8A77731C7A`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Fleet review queue · unavailable ↗ | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Exit story | button | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |
| Back | button · disabled in capture | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |
| Calculate S10 | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| Named data rows / long evidence summaries | Record selection / disclosure | Select a vessel, port, consignment, event, policy or evidence record to inspect that record. The row schema and units are defined in the role chapter; the complete instance labels are in the capture inventory. Selection is not approval. |

#### `/company/global-eye`

Capture evidence: `00c-alternative.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Action queue · 1 | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Close panel | button | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |
| Return to fleet review queue | a | Navigate to `/company/overview#fleet-queue`; the active role and sandbox still apply. No approval is recorded by navigation. |
| 01 Computed | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| 02 Reviewed | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| 03 Approved | button | Confirm the named human option through the audited workflow. Company approval passes the proposal to Port. |
| 04 Proposed | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| 05 Issued | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| 06 Accepted | button | Record the explicit Vessel response after acknowledgement; Port/Company see acceptance. |
| 07 Observed | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| Edit inputs / saved comparisons | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Options2 | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Robust | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Frontier | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Timeline | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Money | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Business | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Cargo risk | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Decide | tab | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| Compare on map | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| Select current plan | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| Select Propose 10 kn on the declared passage | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Full passage schedule and evidence | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Other action availability | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Continue to Decide | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| Compare cost-first and tail-cost rules | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| Approve Propose 10 kn on the declared passage | button | Confirm the named human option through the audited workflow. Company approval passes the proposal to Port. |
| Current weather decision | button | Inspect/filter the retained weather field or evidence. Read its printed unit, valid time, source and stale/unavailable label. |
| WHAT SHOULD WE DO? | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| Named data rows / long evidence summaries | Record selection / disclosure | Select a vessel, port, consignment, event, policy or evidence record to inspect that record. The row schema and units are defined in the role chapter; the complete instance labels are in the capture inventory. Selection is not approval. |

#### `/port/overview`

Capture evidence: `02-port-home.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Arrivals | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Twin | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Review proposal | a | Navigate to `/port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f`; the active role and sandbox still apply. No approval is recorded by navigation. |
| 06:14 Mahanadi Sextant 7.7h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 06:35 Mahanadi Kestrel 8.3h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 07:26 Vaigai Sentinel 8.7h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 07:40 Nicobar Trident 9.1h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 08:34 Godavari Frigate 8.4h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 08:50 Laccadive Jetstream 9.4h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Port weather | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| EXPAND | button | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |
| VESSEL | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| TYPE | button · disabled in capture | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| STATUS | button · disabled in capture | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| SOG | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| COG | button · disabled in capture | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| FROM | button · disabled in capture | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| TO | button · disabled in capture | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| ETA ↑ | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| DIST | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| WAIT | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| RISK | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| ACTION | button · disabled in capture | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 00:25 Andaman Vega 1.2h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 00:27 Kachchh Endeavour 1.5h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 00:28 Palar Bowline 3.5h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 00:30 Coromandel Monsoon 5.4h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 00:34 Mahanadi Spinnaker 7.3h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 00:37 Zuari Lyra 9.2h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Named data rows / long evidence summaries | Record selection / disclosure | Select a vessel, port, consignment, event, policy or evidence record to inspect that record. The row schema and units are defined in the role chapter; the complete instance labels are in the capture inventory. Selection is not approval. |

#### `/port/advisories`

Capture evidence: `03-frozen-comparison.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Draft from the engine | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Needs action 1 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Issued 0 | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| Closed 0 | button | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |
| Review Company weather proposal | button | Inspect/filter the retained weather field or evidence. Read its printed unit, valid time, source and stale/unavailable label. |
| Frozen assumptions and source evidence | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Review Company proposal | a | Navigate to `/port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f`; the active role and sandbox still apply. No approval is recorded by navigation. |
| 01 Computed | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| 02 Reviewed | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| 03 Approved | button | Confirm the named human option through the audited workflow. Company approval passes the proposal to Port. |
| 04 Proposed | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| 05 Issued | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| 06 Accepted | button | Record the explicit Vessel response after acknowledgement; Port/Company see acceptance. |
| 07 Observed | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| Options2 | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Robust | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Frontier | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Timeline | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Money | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Decide | tab | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| Approve and issue to vessel | button | Confirm Port review, approval, handoff and issue with every underlying transition audited; Vessel sees the issued advisory. |
| Run frozen demo outcome | button · disabled in capture | Run/reveal the explicitly modelled outcome for this sandbox or mission; it is not a real eligible operational target. |
| Needs action 0 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Issued 1 | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| Record accepted outcome | a | Navigate to `/port/advisories?proposal=dec-arrival-ef7d1fd298e3d7282d7f`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Closed 1 | button | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |

#### `/vessel/overview`

Capture evidence: `05-bridge.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Traffic | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Open advisory | a | Navigate to `/vessel/advisories?advisory=ADV-INPRT-8A77731C7A`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Close panel | button | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |
| Following | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Isolate | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Laccadive Endeavour 31.2nm 220° 14.0nm | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Zuari Astrolabe 35.5nm 018° 10.4nm | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Sharavathi Astrolabe 37.9nm 211° 36.4nm | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Godavari Rigel 42.8nm 020° 1.3nm | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |

#### `/vessel/advisories`

Capture evidence: `05a-vessel-open-advisory.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| PW Meridian · Recommended arrival ISSUED | button | Workflow/navigation control: read the highlighted recorded state; a rail click scrolls, rather than setting state. |
| Reasoning and operating limits | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Acknowledge receipt | button | Record receipt of the advisory. Acceptance is a separate later transition. |
| Request review | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| PW Meridian · Recommended arrival ACKNOWLEDGED | button | Record receipt of the advisory. Acceptance is a separate later transition. |
| Accept | button | Record the explicit Vessel response after acknowledgement; Port/Company see acceptance. |
| PW Meridian · Recommended arrival ACCEPTED | button | Record the explicit Vessel response after acknowledgement; Port/Company see acceptance. |

#### `/admin/radar`

Capture evidence: `09-admin.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Retained state / common workspace controls | Read-only context | Use the role and source chapters; no additional action was exposed in this captured state. |

#### `/research`

Capture evidence: `10-research.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Skip to content | a | Navigate to `#public-content`; the active role and sandbox still apply. No approval is recorded by navigation. |
| PortWatch X Shipping intelligence | a | Navigate to `/explore`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Take the tour | a | Navigate to `/tour`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Explore | a | Navigate to `/explore`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Research results | a | Navigate to `/research`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Operator sign-in ↗ | a | Navigate to `/login`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Explore the shipping scenarios ↗ | a | Navigate to `/explore`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Source · docs/DECISION_BENCHMARK.md | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Public call port | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| Back to exploration → | a | Navigate to `/explore`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Case clock display | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| Inspect published eta | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Inspect reported arrival | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Inspect reported berth | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Open archived published eta PDF ↗ | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Publisher report (may change) ↗ | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Hash and parser provenance | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Download public case audit ↓ | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Link to this case ↗ | a | Navigate to `/research#case-9ee7f41bdb419cbe0fc5a697a84365464ac94d91e707f0ac8175e8059c29fd2d`; the active role and sandbox still apply. No approval is recorded by navigation. |
| INMAA: date and layout exclusions | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Download metrics ↓ | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Compare model | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| Reporting horizon | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| Download individual predictions and observations ↓ | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Dataset, code and model versions | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Inspect distance, speed and cost assumptions → | a | Navigate to `/explore`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Named data rows / long evidence summaries | Record selection / disclosure | Select a vessel, port, consignment, event, policy or evidence record to inspect that record. The row schema and units are defined in the role chapter; the complete instance labels are in the capture inventory. Selection is not approval. |

#### `/company/fleet`

Capture evidence: `company-company-fleet.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Retained state / common workspace controls | Read-only context | Use the role and source chapters; no additional action was exposed in this captured state. |

#### `/company/routes`

Capture evidence: `company-company-routes.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Retained state / common workspace controls | Read-only context | Use the role and source chapters; no additional action was exposed in this captured state. |

#### `/company/cargo`

Capture evidence: `company-company-cargo.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Select the port to look for connections at | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| Assignment plan | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| Opportunities | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |

#### `/company/risk`

Capture evidence: `company-company-risk.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| 24h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 48h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 72h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 168h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Named data rows / long evidence summaries | Record selection / disclosure | Select a vessel, port, consignment, event, policy or evidence record to inspect that record. The row schema and units are defined in the role chapter; the complete instance labels are in the capture inventory. Selection is not approval. |

#### `/company/missions`

Capture evidence: `company-company-missions.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Ever Given aground; Suez Canal blockedSUEZ · as reported at the clock | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| MV Konkan (illustrative)36 h to SUEZ · modelled | button | Select or acknowledge a declared demonstration input; it remains fictional/modelled, never observed operations. |
| MV Malabar (illustrative)96 h to SUEZ · modelled | button | Select or acknowledge a declared demonstration input; it remains fictional/modelled, never observed operations. |
| MV Kutch (illustrative)18 h to BAB_EL_MANDEB · modelled | button | Select or acknowledge a declared demonstration input; it remains fictional/modelled, never observed operations. |
| Ever Given canal restriction · strait · 2021-03-23 | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Biparjoy cyclone · ports · 2023-06-13 | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| +0h | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| +96h | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| restart | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| Wikipedia: 2021 Suez Canal obstruction | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| DECIDE | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| REVEAL OUTCOME | button · disabled in capture | Run/reveal the explicitly modelled outcome for this sandbox or mission; it is not a real eligible operational target. |
| Compare missions One table · both incidents | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |

#### `/company/advisories`

Capture evidence: `company-company-advisories.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Awaiting response 0 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Answered 0 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Closed 0 | button | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |

#### `/port/traffic`

Capture evidence: `port-port-traffic.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Retained state / common workspace controls | Read-only context | Use the role and source chapters; no additional action was exposed in this captured state. |

#### `/port/vessels`

Capture evidence: `port-port-vessels.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| PW Konkan | a | Navigate to `/vessel/PWD-003`; the active role and sandbox still apply. No approval is recorded by navigation. |
| PW Coromandel | a | Navigate to `/vessel/PWD-002`; the active role and sandbox still apply. No approval is recorded by navigation. |
| PW Meridian | a | Navigate to `/vessel/PWD-001`; the active role and sandbox still apply. No approval is recorded by navigation. |

#### `/port/operations`

Capture evidence: `port-port-operations.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Camera evidence | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |

#### `/port/forecast`

Capture evidence: `port-port-forecast.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Retained state / common workspace controls | Read-only context | Use the role and source chapters; no additional action was exposed in this captured state. |

#### `/port/weather`

Capture evidence: `port-port-weather.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Weather feedback variable | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| News, economics and operational feedback · COLLECTING | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Feedback claim category | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| Feedback as-of UTC | input | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |

#### `/port/global-eye`

Capture evidence: `port-port-global-eye.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Retained state / common workspace controls | Read-only context | Use the role and source chapters; no additional action was exposed in this captured state. |
| Named data rows / long evidence summaries | Record selection / disclosure | Select a vessel, port, consignment, event, policy or evidence record to inspect that record. The row schema and units are defined in the role chapter; the complete instance labels are in the capture inventory. Selection is not approval. |

#### `/port/twin`

Capture evidence: `port-port-twin.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| SCHEMATIC | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Compare policies | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| +2h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Utilisation | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Dwell | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Crane workload | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Queue | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Storage pressure | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Play simulation | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| Random feasible -227 +41.1% wait 1.50 h done 1 missed 0 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Contextual bandit rule selection -234 +39.5% wait 0.75 h done 2 missed 0 LEARNED | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Greedy shortest-work -365 +5.5% wait 0.00 h done 2 missed 0 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Greedy with arrival lookahead -365 +5.5% wait 0.00 h done 2 missed 0 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| First come, first served -386 0.0% wait 0.75 h done 2 missed 0 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Single twin | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |

#### `/port/cargo`

Capture evidence: `port-port-cargo.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Assignment plan | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| Opportunities | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |

#### `/port/decisions`

Capture evidence: `port-port-decisions.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| 02 HIGH Add shift ADD_SHIFT day 2 · 2026-11-15 priority 0.63 SCHEDULE | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 03 HIGH Add shift ADD_SHIFT day 3 · 2026-11-16 priority 0.63 SCHEDULE | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 04 HIGH Hold arrival HOLD_ARRIVAL day 4 · 2026-11-17 priority 0.63 SCHEDULE | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 05 HIGH Hold arrival HOLD_ARRIVAL day 5 · 2026-11-18 priority 0.63 SCHEDULE | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 06 HIGH Hold arrival HOLD_ARRIVAL day 6 · 2026-11-19 priority 0.63 SCHEDULE | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 07 HIGH Add shift ADD_SHIFT day 7 · 2026-11-20 priority 0.63 SCHEDULE | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 08 HIGH Add shift ADD_SHIFT day 8 · 2026-11-21 priority 0.63 SCHEDULE | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 09 HIGH Add shift ADD_SHIFT day 9 · 2026-11-22 priority 0.63 SCHEDULE | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| 10 HIGH Add shift ADD_SHIFT day 10 · 2026-11-23 priority 0.63 SCHEDULE | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| PW Meridian | a | Navigate to `/vessel/PWD-001`; the active role and sandbox still apply. No approval is recorded by navigation. |
| PW Coromandel | a | Navigate to `/vessel/PWD-002`; the active role and sandbox still apply. No approval is recorded by navigation. |
| PW Konkan | a | Navigate to `/vessel/PWD-003`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Named data rows / long evidence summaries | Record selection / disclosure | Select a vessel, port, consignment, event, policy or evidence record to inspect that record. The row schema and units are defined in the role chapter; the complete instance labels are in the capture inventory. Selection is not approval. |

#### `/vessel/routes`

Capture evidence: `vessel-vessel-routes.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| PW Meridian KEEP INNSA → INNSA | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Open the full vessel view → | a | Navigate to `/vessel/PWD-001`; the active role and sandbox still apply. No approval is recorded by navigation. |

#### `/vessel/ports`

Capture evidence: `vessel-vessel-ports.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Fleet lanes | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| All ports | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Filter ports | input | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |

#### `/vessel/alerts`

Capture evidence: `vessel-vessel-alerts.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Our lanes | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Whole feed | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Filter events | input | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |
| UAE and Oman Intensify Search for Missing Jordanian Sailor After Hormuz Tanker Attack | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Two oil tankers explode after hitting naval mines in Strait of Hormuz | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Iran says 2 supertankers struck naval mines near Strait of Hormuz | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Iranian attacks in the Strait of Hormuz are at the highest levels since the conflict began | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Iran claims it shot down US drone near Strait of Hormuz | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Bahrain says Iran struck industrial site as tankers hit in Hormuz | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Iranian FM says Tehran ready for talks with U . S . on plan to reopen Strait of Hormuz | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| As war engulfs the Strait of Hormuz , one swimmer is fighting to protect its wildlife | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Yemen Houthis claim strikes on Saudi oil refinery , radar facility | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Qatar , Germany call on Iran to end support for Houthis and increase nuclear transparency | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Houthi attacks complicate Trump push for Saudi nuclear deal | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Saudi jets strike Houthi strongholds after fresh attacks on kingdom | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| TAUKTAE-21 | a | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| NISARGA-20 | a | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Central India-2019 | a | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| PW Meridian 18 EXPOSED INNSA | a | Navigate to `/vessel/PWD-001`; the active role and sandbox still apply. No approval is recorded by navigation. |
| Named data rows / long evidence summaries | Record selection / disclosure | Select a vessel, port, consignment, event, policy or evidence record to inspect that record. The row schema and units are defined in the role chapter; the complete instance labels are in the capture inventory. Selection is not approval. |

#### `/admin/global-eye`

Capture evidence: `admin-admin-global-eye.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| WHAT SHOULD WE DO? | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| Named data rows / long evidence summaries | Record selection / disclosure | Select a vessel, port, consignment, event, policy or evidence record to inspect that record. The row schema and units are defined in the role chapter; the complete instance labels are in the capture inventory. Selection is not approval. |

#### `/admin/ports`

Capture evidence: `admin-admin-ports.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Filter ports | input | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |

#### `/admin/vessels`

Capture evidence: `admin-admin-vessels.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Retained state / common workspace controls | Read-only context | Use the role and source chapters; no additional action was exposed in this captured state. |

#### `/admin/companies`

Capture evidence: `admin-admin-companies.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Retained state / common workspace controls | Read-only context | Use the role and source chapters; no additional action was exposed in this captured state. |

#### `/admin/twins`

Capture evidence: `admin-admin-twins.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Select the port to inspect | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| SCHEMATIC | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Compare policies | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| +2h | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Utilisation | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Dwell | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Crane workload | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Queue | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Storage pressure | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| Play simulation | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| Contextual bandit rule selection 4 0.0% wait 0.00 h done 2 missed 0 LEARNED | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| First come, first served 4 0.0% wait 0.00 h done 2 missed 0 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Greedy shortest-work 4 0.0% wait 0.00 h done 2 missed 0 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Greedy with arrival lookahead 4 0.0% wait 0.00 h done 2 missed 0 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Random feasible -8 -287.0% wait 0.00 h done 2 missed 0 | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |

#### `/admin/scenarios`

Capture evidence: `admin-admin-scenarios.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Hormuz closure CHOKEPOINT_CLOSURE · CHOKEPOINT | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Suez Canal blockage CHOKEPOINT_CLOSURE · CHOKEPOINT | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Red Sea disruption CHOKEPOINT_CLOSURE · CHOKEPOINT | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Malacca Strait disruption CHOKEPOINT_CLOSURE · CHOKEPOINT | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Cyclone, east coast WEATHER_EXTREME · COAST | button | Inspect/filter the retained weather field or evidence. Read its printed unit, valid time, source and stale/unavailable label. |
| Storm, west coast WEATHER_EXTREME · COAST | button | Inspect/filter the retained weather field or evidence. Read its printed unit, valid time, source and stale/unavailable label. |
| Port capacity drop STRIKE · COAST | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Labour action STRIKE · NATIONAL | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Demand surge CONFLICT · NATIONAL | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Fuel price shock SANCTIONS · NATIONAL | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| Scenario intensity | input | Select or acknowledge a declared demonstration input; it remains fictional/modelled, never observed operations. |
| Re-run propagation | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |

#### `/admin/missions`

Capture evidence: `admin-admin-missions.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Ever Given aground; Suez Canal blockedSUEZ · as reported at the clock | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| MV Konkan (illustrative)36 h to SUEZ · modelled | button | Select or acknowledge a declared demonstration input; it remains fictional/modelled, never observed operations. |
| MV Malabar (illustrative)96 h to SUEZ · modelled | button | Select or acknowledge a declared demonstration input; it remains fictional/modelled, never observed operations. |
| MV Kutch (illustrative)18 h to BAB_EL_MANDEB · modelled | button | Select or acknowledge a declared demonstration input; it remains fictional/modelled, never observed operations. |
| Ever Given canal restriction · strait · 2021-03-23 | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| Biparjoy cyclone · ports · 2023-06-13 | tab | Switch to this named panel view of the retained record; this does not advance its workflow. |
| +0h | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| +96h | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| restart | button | Change the labelled replay, projection or simulation cursor/rate. Read the owning clock; no provider data becomes newer. |
| Wikipedia: 2021 Suez Canal obstruction | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| DECIDE | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| REVEAL OUTCOME | button · disabled in capture | Run/reveal the explicitly modelled outcome for this sandbox or mission; it is not a real eligible operational target. |
| Compare missions One table · both incidents | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |

#### `/admin/model`

Capture evidence: `admin-admin-model.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| INPUTS Live and cached feeds entering the panel 0 none registered | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| SPECIALISTS Bounded features per port and day 10 9 of 10 available | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| REGIME HSMM operating state and expected dwell 1 all available | button | Change the named twin overlay/filter. Object quantities retain the inspector units; the orange outline denotes selection. |
| FORECAST Quantile members over the horizon 1 all available | button | Change the named chart/list visibility or type/status filter. Type clicks isolate; All/reset restores. Source basis is unchanged. |
| DECISION Bounded action with drivers and fallback 1 all available | button | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |

#### `/admin/learning`

Capture evidence: `admin-admin-learning.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Run outcome pass | button | Score eligible retained outcomes through the learning tool. Simulated/ineligible demo targets remain excluded. |
| Weather feedback variable | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| News, economics and operational feedback · COLLECTING | summary | Expand/collapse this named evidence section. Values keep the date, unit and assumptions shown in the parent card. |
| Feedback claim category | select | Choose the named display/model/input option. The available choices are recorded in the capture inventory; selection alone is not approval. |
| Feedback as-of UTC | input | Change presentation, pagination or the guided step as labelled. This does not undo an existing audited transition. |

#### `/admin/agents`

Capture evidence: `admin-admin-agents.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| ROUTE SIMULATE 1 tools Score a vessel's routing against event, weather and port exposure. | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| CARGO SIMULATE 2 tools Find and rank feasible transshipment connections at a port. | button | Invoke the existing supported model/tool in this sandbox; inspect frozen inputs, units, feasibility and evaluation status before an audited action. |
| portwatch.advisories.list Advisories visible to the authenticated identity asking. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.audit.advisory The full audit trail for one advisory. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.company.fleet The signed-in company's fleet and each vessel's current voyage. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.company.risk Which vessels in the fleet need intervention, and why. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.forecast.get The calibrated congestion forecast for one port. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.global_eye.events Deduplicated, corroborated maritime disruption events. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.learning.outcomes Scored history: calibration, error and the largest misses. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.learning.policies Learned policies and their promotion state. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.learning.reliability Learned reliability weights per contributor and context. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.port_twin.state The digital twin's logical state for one port. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.ports.get One port's observed and forecast state. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.ports.list Every port in the registry with its observed state. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.provenance.get The provenance state of every data source in this run. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.weather.get Marine weather observations and the daily impact forecast per port. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.cargo.optimize Assign transshipment cargo to onward sailings and yard zones. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.port_twin.benchmark Compare scheduling policies on held-out simulated scenarios. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.port_twin.simulate Run the port twin forward under a scheduling policy. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.routing.optimize Score a passage against weather, port and chokepoint exposure. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.scenarios.simulate Propagate a shock through the port network. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.advisories.draft Draft a port-to-vessel advisory for a controller to review. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| portwatch.advisories.respond Record a recipient's response to an issued advisory. | button | Expand the tool catalogue entry: supported input/output, producer and access ceiling. This catalogue row does not itself issue an advisory. |
| Named data rows / long evidence summaries | Record selection / disclosure | Select a vessel, port, consignment, event, policy or evidence record to inspect that record. The row schema and units are defined in the role chapter; the complete instance labels are in the capture inventory. Selection is not approval. |

#### `/admin/data`

Capture evidence: `admin-admin-data.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Download source quality report as JSON | button | Select/open the named retained row, context or view. Read its parent section in this guide for units and producer; selection alone is not an approval. |
| Inspect evidence for Port activity (IMF PortWatch) | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| Inspect evidence for AIS / vessel activity | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| Inspect evidence for IMF PortWatch daily aggregate / INNSA | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| Inspect evidence for Chennai published expected arrivals | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| Inspect evidence for Chennai published vessel position | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| Inspect evidence for Weather history (Open-Meteo ERA5 archive) | button | Inspect/filter the retained weather field or evidence. Read its printed unit, valid time, source and stale/unavailable label. |
| Inspect evidence for Marine weather (Open-Meteo) | button | Inspect/filter the retained weather field or evidence. Read its printed unit, valid time, source and stale/unavailable label. |
| Inspect evidence for Paradip published daily traffic | button | Inspect the named comparison/evidence view. Measures come from the engine; review uncertainty, assumptions and missing values. |
| https://www.jnport.gov.in/uploads/content_manager/SOR_w_e_f_01_05_2026_including_MBPA.pdf | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| https://chennaiport.gov.in/api/static/default/inner_content/Indexed%20SOR%20270625.pdf | a | Open the named source/evidence page; this does not refresh data or validate the claim. |

#### `/admin/system`

Capture evidence: `admin-admin-system.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Retained state / common workspace controls | Read-only context | Use the role and source chapters; no additional action was exposed in this captured state. |

#### `/sources`

Capture evidence: `admin-sources.png`. Values and dates in these figures belong to the local retained/demo context.

| Control | Type / state | Meaning and effect |
|---|---|---|
| Official source | a | Open the named source/evidence page; this does not refresh data or validate the claim. |
| Terms | a | Open the named source/evidence page; this does not refresh data or validate the claim. |

### 12.4 Supporting screen atlas

The following first-view figures show the supporting role pages. Continuations, alternate states and complete control/text inventories are retained in the screenshots folder.

#### /port/advisories

<!-- FIGURE START:port-port-advisories -->

![port-port-advisories: /port/advisories](screenshots/port-port-advisories.png)

**Figure port-port-advisories.** Local `/port/advisories`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /company/fleet

<!-- FIGURE START:company-company-fleet -->

![company-company-fleet: /company/fleet](screenshots/company-company-fleet.png)

**Figure company-company-fleet.** Local `/company/fleet`, 1440 × 900. Numbered callouts:

1. Fleet. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /company/routes

<!-- FIGURE START:company-company-routes -->

![company-company-routes: /company/routes](screenshots/company-company-routes.png)

**Figure company-company-routes.** Local `/company/routes`, 1440 × 900. Numbered callouts:

1. Routes. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /company/cargo

<!-- FIGURE START:company-company-cargo -->

![company-company-cargo: /company/cargo](screenshots/company-company-cargo.png)

**Figure company-company-cargo.** Local `/company/cargo`, 1440 × 900. Numbered callouts:

1. Cargo connections. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /company/risk

<!-- FIGURE START:company-company-risk -->

![company-company-risk: /company/risk](screenshots/company-company-risk.png)

**Figure company-company-risk.** Local `/company/risk`, 1440 × 900. Numbered callouts:

1. Risk. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /company/missions

<!-- FIGURE START:company-company-missions -->

![company-company-missions: /company/missions](screenshots/company-company-missions.png)

**Figure company-company-missions.** Local `/company/missions`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Mission. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /company/advisories

<!-- FIGURE START:company-company-advisories -->

![company-company-advisories: /company/advisories](screenshots/company-company-advisories.png)

**Figure company-company-advisories.** Local `/company/advisories`, 1440 × 900. Numbered callouts:

1. Advisories. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /port/traffic

<!-- FIGURE START:port-port-traffic -->

![port-port-traffic: /port/traffic](screenshots/port-port-traffic.png)

**Figure port-port-traffic.** Local `/port/traffic`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /port/vessels

<!-- FIGURE START:port-port-vessels -->

![port-port-vessels: /port/vessels](screenshots/port-port-vessels.png)

**Figure port-port-vessels.** Local `/port/vessels`, 1440 × 900. Numbered callouts:

1. Vessels. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /port/operations

<!-- FIGURE START:port-port-operations -->

![port-port-operations: /port/operations](screenshots/port-port-operations.png)

**Figure port-port-operations.** Local `/port/operations`, 1440 × 900. Numbered callouts:

1. Operations. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /port/forecast

<!-- FIGURE START:port-port-forecast -->

![port-port-forecast: /port/forecast](screenshots/port-port-forecast.png)

**Figure port-port-forecast.** Local `/port/forecast`, 1440 × 900. Numbered callouts:

1. Forecast. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /port/weather

<!-- FIGURE START:port-port-weather -->

![port-port-weather: /port/weather](screenshots/port-port-weather.png)

**Figure port-port-weather.** Local `/port/weather`, 1440 × 900. Numbered callouts:

1. Weather. The chapter text explains this region and its actions.

2. Map. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /port/global-eye

<!-- FIGURE START:port-port-global-eye -->

![port-port-global-eye: /port/global-eye](screenshots/port-port-global-eye.png)

**Figure port-port-global-eye.** Local `/port/global-eye`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. World lens. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /port/cargo

<!-- FIGURE START:port-port-cargo -->

![port-port-cargo: /port/cargo](screenshots/port-port-cargo.png)

**Figure port-port-cargo.** Local `/port/cargo`, 1440 × 900. Numbered callouts:

1. Cargo assignment. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /port/decisions

<!-- FIGURE START:port-port-decisions -->

![port-port-decisions: /port/decisions](screenshots/port-port-decisions.png)

**Figure port-port-decisions.** Local `/port/decisions`, 1440 × 900. Numbered callouts:

1. Decisions. The chapter text explains this region and its actions.

2. Add a handling shift. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /vessel/routes

<!-- FIGURE START:vessel-vessel-routes -->

![vessel-vessel-routes: /vessel/routes](screenshots/vessel-vessel-routes.png)

**Figure vessel-vessel-routes.** Local `/vessel/routes`, 1440 × 900. Numbered callouts:

1. Route Intelligence. The chapter text explains this region and its actions.

2. Map. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /vessel/ports

<!-- FIGURE START:vessel-vessel-ports -->

![vessel-vessel-ports: /vessel/ports](screenshots/vessel-vessel-ports.png)

**Figure vessel-vessel-ports.** Local `/vessel/ports`, 1440 × 900. Numbered callouts:

1. Destination Ports. The chapter text explains this region and its actions.

2. Port scope. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /vessel/alerts

<!-- FIGURE START:vessel-vessel-alerts -->

![vessel-vessel-alerts: /vessel/alerts](screenshots/vessel-vessel-alerts.png)

**Figure vessel-vessel-alerts.** Local `/vessel/alerts`, 1440 × 900. Numbered callouts:

1. Alerts. The chapter text explains this region and its actions.

2. Alert scope. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/global-eye

<!-- FIGURE START:admin-admin-global-eye -->

![admin-admin-global-eye: /admin/global-eye](screenshots/admin-admin-global-eye.png)

**Figure admin-admin-global-eye.** Local `/admin/global-eye`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. World lens. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/ports

<!-- FIGURE START:admin-admin-ports -->

![admin-admin-ports: /admin/ports](screenshots/admin-admin-ports.png)

**Figure admin-admin-ports.** Local `/admin/ports`, 1440 × 900. Numbered callouts:

1. Ports. The chapter text explains this region and its actions.

2. Maintain normal operations. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/vessels

<!-- FIGURE START:admin-admin-vessels -->

![admin-admin-vessels: /admin/vessels](screenshots/admin-admin-vessels.png)

**Figure admin-admin-vessels.** Local `/admin/vessels`, 1440 × 900. Numbered callouts:

1. Vessels. The chapter text explains this region and its actions.

2. Map. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/companies

<!-- FIGURE START:admin-admin-companies -->

![admin-admin-companies: /admin/companies](screenshots/admin-admin-companies.png)

**Figure admin-admin-companies.** Local `/admin/companies`, 1440 × 900. Numbered callouts:

1. Companies. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/twins

<!-- FIGURE START:admin-admin-twins -->

![admin-admin-twins: /admin/twins](screenshots/admin-admin-twins.png)

**Figure admin-admin-twins.** Local `/admin/twins`, 1440 × 900. Numbered callouts:

1. Chennai — Digital Twin. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/scenarios

<!-- FIGURE START:admin-admin-scenarios -->

![admin-admin-scenarios: /admin/scenarios](screenshots/admin-admin-scenarios.png)

**Figure admin-admin-scenarios.** Local `/admin/scenarios`, 1440 × 900. Numbered callouts:

1. Scenario Room. The chapter text explains this region and its actions.

2. Map. The chapter text explains this region and its actions.

3. Add a handling shift. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/missions

<!-- FIGURE START:admin-admin-missions -->

![admin-admin-missions: /admin/missions](screenshots/admin-admin-missions.png)

**Figure admin-admin-missions.** Local `/admin/missions`, 1440 × 900. Numbered callouts:

1. Map. The chapter text explains this region and its actions.

2. Mission. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/model

<!-- FIGURE START:admin-admin-model -->

![admin-admin-model: /admin/model](screenshots/admin-admin-model.png)

**Figure admin-admin-model.** Local `/admin/model`, 1440 × 900. Numbered callouts:

1. Model Intelligence. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/learning

<!-- FIGURE START:admin-admin-learning -->

![admin-admin-learning: /admin/learning](screenshots/admin-admin-learning.png)

**Figure admin-admin-learning.** Local `/admin/learning`, 1440 × 900. Numbered callouts:

1. Learning. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/agents

<!-- FIGURE START:admin-admin-agents -->

![admin-admin-agents: /admin/agents](screenshots/admin-admin-agents.png)

**Figure admin-admin-agents.** Local `/admin/agents`, 1440 × 900. Numbered callouts:

1. Specialists. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/data

<!-- FIGURE START:admin-admin-data -->

![admin-admin-data: /admin/data](screenshots/admin-admin-data.png)

**Figure admin-admin-data.** Local `/admin/data`, 1440 × 900. Numbered callouts:

1. Data Sources. The chapter text explains this region and its actions.

<!-- FIGURE END -->

#### /admin/system

<!-- FIGURE START:admin-admin-system -->

![admin-admin-system: /admin/system](screenshots/admin-admin-system.png)

**Figure admin-admin-system.** Local `/admin/system`, 1440 × 900. Numbered callouts:

<!-- FIGURE END -->
<!-- GENERATED INDEX END -->
