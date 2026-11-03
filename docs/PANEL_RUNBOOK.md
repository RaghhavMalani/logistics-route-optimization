# Panel runbook

## Handoff rehearsal

Use the isolated panel checkout and a fresh visitor session. The S10 comparison
is illustrative. Keep the DEMO, SIMULATED and ASSUMPTION labels in view.

1. Enter the Company demo and open Global Eye → Scenarios.
2. Run S10, **Slow steaming to the same approach window**, and review the
   PW Meridian 10 kn option. Check the frozen comparison and approve it.
3. Start on **Fleet Command**. In **Handoffs**, show PW Meridian waiting with
   Port. Switch to Port and start on **Port overview**. Open **Review
   proposal** from the card, then review and approve the frozen option.
4. Start from the proposal review opened from **Port overview**. Send the
   advisory to the register, then review and issue it. Switch to **Vessel
   Bridge** and open the exact advisory from **Needs your action**.
5. Acknowledge, then accept. Start on **Port overview** again and show
   **Accepted**. Open **Record outcome** from the handoff card.
6. Record the simulated outcome and return to the role home. Open **Done**
   to show the last change and SIMULATED label. Show the same state on the
   Company and Vessel homes.

The browser smoke is `node qa/panel-smoke.mjs` from the terminal package.
Set `PORTWATCH_PANEL_ORIGIN` and `PORTWATCH_PANEL_API` if the loopback
frontend and backend use different ports from the smoke defaults.

A visitor token carries one active role on the server. The two-context smoke
uses the same visitor and returns its role to Port before the observation.
Independent visitor tokens represent different worlds and must see no handoffs
from one another.
