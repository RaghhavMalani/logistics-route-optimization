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

<!-- FIGURE:00-login -->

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

Story mode guides the same Company → Port → Vessel → outcome path described in chapter 8. A short coach mark explains the next action and pauses on the important values. **Next** advances when the current requirement is satisfied; **Back** revisits the preceding explanation. Back is not an undo of an issued advisory. Role changes and audited actions remain real sandbox transitions. Progress is retained for a refresh in the same browser and demo session; clearing browser storage or starting another demo creates a different context. Use the Story exit control to continue freely in the workspace. [S7]

### 2.4 Common workspace chrome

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

<!-- FIGURE:08a-company-outcome -->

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

<!-- FIGURE:00b-fleet-review -->

**All current voyages**, **Current conditional failure**, **Reassessment needed**, **Company action**, **Waiting on another role**, **Incomplete assessment** and **Monitored within assessed scope** filter the same owned fleet. The category count is not the number of independent events. A voyage appears once in the queue's classification. Previous/next page and the page counter affect the list window. **Expand review** enlarges the dialog; **Close fleet review** returns to the map.

Select **Inspect review for PW Meridian** for the demo hull. The detail gives the retained baseline/approved status, destination context, journey stage and reason. **Reasons and retained plan basis** expands that evidence. **Open saved comparison** opens the specific engine-produced options; it does not silently recompute them. Read the selected comparison's frozen basis and dates even if the queue has just refreshed.

**Coverage, policy and separate source leads** deliberately separates contextual notices from decision evidence. Only current qualifying regional warnings should appear; an empty warning list means none qualified in the retained sources, not that navigation is clear. “Show more” expands a capped list. **Inspect all discovered events and voyage relations** opens the broader intelligence context. A discovered lead is not a verified causal disruption, and missing source coverage is not a clear route. [S7, S8]

### 3.3 Comparison and Decide panel

<!-- FIGURE:00c-alternative -->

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

<!-- FIGURE:02-port-home -->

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

<!-- FIGURE:03-frozen-comparison -->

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

<!-- FIGURE:05-bridge -->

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

<!-- FIGURE:05a-vessel-open-advisory -->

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

<!-- FIGURE:09-admin -->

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
