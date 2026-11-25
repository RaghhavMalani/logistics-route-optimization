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

## 7. Shared screens

### 7.1 Global Eye: follow the consequence, then inspect the evidence

<!-- FIGURE:company-company-global-eye -->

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

<!-- FIGURE:port-port-twin -->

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

<!-- FIGURE:twin-split-kpis -->

**Split-pane KPIs:** Mean wait and mean turnaround are hours; missed departures is a count. They tick as the shared simulation hour advances. The “24-hour result” winner names the policy that wins the **modelled objective**, or states a tie. It is the full-run result, not a claim of real saved hours. FCFS means first come, first served; constrained lookahead checks upcoming feasibility/commitments. Berth Q-learning was evaluated in simulation and rejected; its implementation is not the recommended winner. [S6, S9]

### 7.3 Research: what has evidence, and what does not

<!-- FIGURE:admin-research -->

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

<!-- FIGURE:admin-sources -->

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

<!-- FIGURE:00a-scenario -->

If **Show on map** is disabled, this comparison has no mapped alternative route. That is expected for this case. Do not invent a route by enabling a layer. **Propose to port** is not offered while the comparison is still pending in this flow.

### Step 2 — Company: open the owned-voyage review

Choose **Now** → **Fleet review queue · 3 voyages** → **Inspect review for PW Meridian**. Read the plan, reason, next role and source-coverage section. The queue may label replay/reassessment limits explicitly; the saved S10 comparison remains an illustrative demo review, not a new current-world assessment.

<!-- FIGURE:00b-fleet-review -->

### Step 3 — Company: inspect the 10 kn alternative

Choose **Open saved comparison**. In **Options**, select **Propose 10 kn on the declared passage**. Read the modelled speed, approach window, anchorage wait, fuel and assumptions. The captured wait reduction is four hours **within the declared scenario**. It is not a measured operational saving or an evaluated wait forecast.

<!-- FIGURE:00c-alternative -->

### Step 4 — Company: approve the chosen option

Choose **Continue to Decide**, then the orange **Approve Propose 10 kn…** confirmation. The audit records REVIEWED and APPROVED. Selecting a row alone would not have recorded either transition.

<!-- FIGURE:00d-company-decide -->

### Step 5 — Company: confirm the handoff is waiting on Port

Return to Fleet Command and close the fleet review dialog if it covers the map. The handoff card says **Waiting on Port** and links to the saved comparison. Do not start a second demo to become Port.

<!-- FIGURE:01a-waiting-on-port -->

### Step 6 — Switch role to Port

Use **Switch role → Port Authority**. The Port home shows **Needs your action** for PW Meridian. Choose **Review proposal**.

<!-- FIGURE:02-port-home -->

### Step 7 — Port: review the Company's frozen comparison

The proposal shows the Company-approved **12 → 10 kn** change and **7.00 → 3.00 h assumed anchorage wait**. Read the same frozen inputs and assumed arrival limits. Choose **Review Company weather proposal**.

<!-- FIGURE:03-frozen-comparison -->

### Step 8 — Port: approve and issue

In **Decide**, choose **Approve and issue to vessel**. This confirmation performs the existing review, approval, draft handoff, under-review and issue transitions and retains them in the audit. A separate hand-in/open/issue click chain is not required for this proposal.

<!-- FIGURE:03a-port-decide -->

### Step 9 — Port: check issue, and leave outcome alone

The proposal/advisory now records issue to Vessel. **Run frozen demo outcome** is disabled until Vessel acceptance. Do not try to bypass that gate.

<!-- FIGURE:04-port-issued -->

### Step 10 — Switch role to Vessel and open the advisory

Use **Switch role → Vessel Bridge**. The Bridge's **Needs your action** card has **Open advisory** for the issued record. Open it and inspect the recommendation, vessel, port, validity and audit.

<!-- FIGURE:05-bridge -->

<!-- FIGURE:05a-vessel-open-advisory -->

### Step 11 — Vessel: acknowledge receipt

Choose **Acknowledge receipt**. The audit gains an acknowledged entry. The app offers acceptance only after this receipt is recorded. Acknowledgement itself does not accept the recommendation.

<!-- FIGURE:06-vessel-acknowledged -->

### Step 12 — Vessel: accept

Choose **Accept**. The audit gains acceptance, and Company and Port receive **Accepted by Vessel**. The accepted recommendation can now supply the Bridge speed dial.

<!-- FIGURE:07-vessel-accepted -->

### Step 13 — Port: record the frozen demo outcome

Switch to **Port Authority** → **Review accepted proposal** → **Decide**. **Run frozen demo outcome** is now enabled. Use it once. The result is explicitly **Simulated demo outcome**, with `eligibleForRealTarget=false`. It must not enter real-target scoring.

<!-- FIGURE:07b-port-ready-for-outcome -->

<!-- FIGURE:08-port-outcome -->

### Step 14 — Company: confirm completion

Switch to **Fleet Command**. The handoff says **Outcome completed**. Its advisory link opens the same record and audit. Completion closes this modelled workflow; it is not a report of a real completed voyage.

<!-- FIGURE:08a-company-outcome -->

### Step 15 — Show Admin and Research evidence

Switch to **National Command** to show network scope. Open **Research** to show the decision benchmark, the current-plan baseline and the model-status panel. Keep the simulated benchmark's scope and the paper-under-review label in the explanation. The held-out comparison is separate from the single S10 demo.

<!-- FIGURE:09-admin -->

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
| MAE / RMSE | Mean absolute error / root mean squared error. Here forecast errors use pressure-index points. |
| Q10 / Q50 / Q90 | 10th / 50th / 90th predictive quantiles. Q10–Q90 forms the displayed central 80% interval. |
| MC / PRNG / Sobol | Monte Carlo / pseudorandom number generator / low-discrepancy sampling sequence. Sampling is not an observation. |
| R1–R5 / CVaR / VaR | Research decision rules / conditional value at risk / value at risk; defined above. |
| USD / INR / FX / ECB | US dollars / Indian rupees / foreign exchange / European Central Bank. FX source dates matter. |
| CIF / deductible / premium | Cost, insurance and freight valuation / retained insured loss / insurance charge. Declared assumptions do not establish an actual policy's coverage. |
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
