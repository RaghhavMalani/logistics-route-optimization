# Panel runbook — 26 November, 12:00 IST

Production and the local fallback run **3aa285903d795d785b562d44502b6f72d5bf6f8d**.
No merge, weather release, redeployment, production resource change or new
Railway service is part of this rehearsal. Leave the local fallback running.

## Open now

- Primary: <https://india-portwatch.vercel.app/login>.
- Offline fallback: <http://127.0.0.1:4264/login>.
- Local health: <http://127.0.0.1:9299/api/health>.

The old hosted preview URLs are not fallbacks: their Railway services were
deliberately removed for cost control. Do not promote the held weather build.

## How Raghhav starts the offline fallback

If the local URL already opens, use it without restarting. Otherwise open
PowerShell and run these exact commands:

```powershell
cd 'D:\LogisticOptimization-_Capstone_168\work\ui-main-release'
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\start-panel.ps1
```

Wait for:

```text
READY · open http://127.0.0.1:4264/login · SHA 3aa285903d795d785b562d44502b6f72d5bf6f8d
```

Then open <http://127.0.0.1:4264/login>. The launcher builds the local frontend,
so a stopped stack takes longer than opening the already running one. Both
services are detached. Closing the launcher was tested: the same backend and
frontend processes remained healthy afterward.

To stop, from that same folder:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\stop-panel.ps1
```

Use this pinned checkout, not the repository root's experimental branch.
Keep G: connected. C: and D: lacked the application's required disk reserve,
so the private working copy is at
`G:\PortWatchPanelFallback\20261126-3aa2859\state`. Local junctions connect
the launcher's `work/panel/run/state`, `data/cache` and `outputs` paths to that
copy. It has more than 35% free disk; the health guard was not weakened.

The original verified archive remains untouched at
`D:\LogisticOptimization-_Capstone_168\backups\2026-11-23-full\volume.tar.gz`.
The working restore contains 22,649 runtime files and all 177 runtime
databases, verified against the archive and checked for SQLite integrity.
Old release-backup sets are not needed in the working copy; shared-memory
files were regenerated only in the new local copy. No production data was
modified by this restore.

The fallback is an honest **retained replay**, not live data. Its global cache
anchor is **13 Nov 2026, 00:00 UTC**, as recorded in the copied provenance.
Fictional S10 results remain labelled illustrative/modelled. No live collector
runs. The backend's existing `panel_runtime` blocks non-loopback sockets; the
rehearsal also blocked all non-loopback browser requests. Do not use external
publisher links during the offline presentation. The local workflow itself
does not need Railway, Vercel or provider access.

## Golden path in one tab

1. Choose **Company demo**. Open **Scenarios**, select **S10 · Slow steaming
   to the same approach window**, check **Use these fictional inputs in my
   isolated demo**, then **Calculate selected demonstration**.
2. Return to **Now**. Open **Fleet review queue · 3 voyages**. PW Meridian is
   selected; choose **Open saved comparison**. Select **Propose 10 kn on the
   declared passage**, then **Continue to Decide → Approve Propose 10 kn on
   the declared passage**. Company review and approval are audited together.
3. Use **Switch role → Port Authority**. In **Needs your action**, choose
   **Review proposal → Review Company weather proposal → Approve and issue
   to vessel**. The same audited review/approval/issue transitions run.
4. Switch to **Vessel Bridge**. Choose **Open advisory → Acknowledge receipt
   → Accept**. Acceptance is unavailable until acknowledgement completes.
5. Switch to **Port Authority**. Choose **Review accepted proposal → Run
   frozen demo outcome**. It must say **Outcome completed**. This is a frozen
   simulation, not measured vessel execution or real savings.
6. Switch to **Fleet Command** to show **Outcome completed** on the handoff.
   Open **Research** to show the **Decision policy benchmark**: mean regret
   **12.14 → 1.05 h**, p90 **42.1 → 0.0 h**, 200 held-out cases / 190 paired.
   The paper PDF stays hidden behind **Paper under review**.

Use Switch role within the same tab; starting separate role demos creates
different sandboxes and loses the shared handoff. Do not use the obsolete
Mark reviewed → Hand in → Open for review sequence from the November 4 notes.

## Story mode

On a fresh login choose **Start the 3-minute demo**. If an existing session
redirects to a workspace, use the account menu's **Sign out** first.
Follow the coach-mark buttons: Calculate S10 → Approve 10 kn → Review proposal
→ Approve and issue to vessel → Acknowledge receipt → Accept advisory → Run
simulated outcome → Open Research benchmark → Finish story.
All nine steps passed on production, including the final summary.

## Evidence and service status

Evidence folder:
`D:\LogisticOptimization-_Capstone_168\work\panel\review-readiness-20261125\`.

- `hosted-smoke.log`: exactly one complete run at 1366×768 and one at
  1280×720, both passed. An earlier health-only preflight timed out before a
  browser workflow started. Screenshots and per-width reports are in `hosted/`.
- `manual/`: Company approval, Port issue, Vessel acceptance, Port completion,
  Research and Story summary screenshots; manual flow and Story receipts.
- `offline-smoke.log`, `offline/`: one complete 1366×768 offline run, passed
  Company → Port → Vessel → outcome → Admin → Research with no browser/API errors.
- `OFFLINE_DETACHED_READY.json`: launcher closed, both local services still up,
  frontend 200, backend service `ok`, exact SHA and real G: disk reserve.
- `LOG_REVIEW.json`: last 48-hour log search found no OOM/crash/disk-full or
  failed-writer messages. Existing source failures remain: provider timeouts,
  GDELT 429s and seven weather-reconciliation failures with JSON decoding
  errors. The reconciliation failures began before cleanup; they retained
  existing evidence. No frozen-build fix was deployed.

## Spending and monitoring through the review

Verified workspace hard limit: **USD 100**. Custom email threshold: **USD 80**.
Railway has one custom compute email threshold and also sends its standard
75%, 90% and hard-limit reminders; a separate 50% threshold is not configured.
See [Railway's limit rules](https://docs.railway.com/pricing/cost-control).
The already accrued USD 93.55 belongs to the current cycle. Reset is
**2 Dec, 16:44 IST**. The measured-rate estimate at **26 Nov 12:00 IST** is
approximately **USD 98.6**, below the accepted cap. The cap may stop production
around 27 Nov, as explicitly accepted. Do not change billing during the review.

The local **Panel production health** automation runs every **30 minutes**
through **26 Nov, 14:00 IST**. It performs one read-only same-origin health
request and logs to `health-monitor.jsonl` in the evidence folder. Failures
alert this chat; data freshness alone is not failure. **Keep this PC and Codex
awake**: local monitoring cannot run while either is asleep/closed.
It does not restart, deploy, change resources or call providers.

Production disk had about 1.69 GB / 36% free after rehearsal. The observed
net growth was about 174 MB/day; the 48-hour projection retained about
1.34 GB / 28.7% free, above the unchanged 20% reserve. No further deletion was
performed. RAM remains at the authorized 6 GB cap, above the previously
measured 5.17 GB burst; no resource changes were made for this review.

Vercel remains `dpl_5w6JMpAvptww7SUS4h4vDciSxoBp`. Railway remains
`18d755a3-c18b-4d94-8d03-878eaaf6f197`. Both serve `3aa2859`.
