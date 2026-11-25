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
