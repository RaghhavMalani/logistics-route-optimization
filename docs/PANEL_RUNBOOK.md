# Panel runbook

The review starts at 13:30 IST on November 4, 2026. Verification only from 12:15 to 12:30 IST. Code freezes at 12:30 IST.

## How Raghhav starts it

Open PowerShell and run:

```powershell
cd 'D:/LogisticOptimization-_Capstone_168/work/panel-review-integration'
powershell -NoProfile -ExecutionPolicy Bypass -File .\start-panel.ps1
```

Wait for **READY · open http://127.0.0.1:4264/login · SHA** followed by the commit ID. Open [local login](http://127.0.0.1:4264/login). The services keep running when you close PowerShell. The local demo uses the retained replay snapshot.

To stop both services, run this from the same folder:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\stop-panel.ps1
```

The [isolated hosted preview](https://india-portwatch-n8q7gpovb-flash2404s-projects.vercel.app/login) is the fallback. Chrome may prompt you to sign in to Vercel.

## Verified release

Both local services and the isolated hosted preview serve **33f27ecf3be54c2054b7e035fea5b054266980a3** on review/portwatch-weather-paradip. Vercel deployment dpl_DefWo3ji6vP3J31khWNEmXT7Wwoj. Railway deployment a8d52cb1-ca47-4e53-a9d6-5f2843edc734. [Hosted SHA receipt](../../panel/final/hosted-binding.json) · [Local SHA receipt](../../panel/final/local-binding.json).

The visible S10 journey passed at 1366×768 and 1280×720. The three local runs and the hosted run recorded zero browser console errors and failed API calls. [Screenshots](../../panel/final/settled/) · [Local 1](../../panel/final/final-smoke-1.log) · [Local 2](../../panel/final/final-smoke-2.log) · [Local 3](../../panel/final/final-smoke-3.log) · [Hosted smoke](../../panel/final/hosted-smoke.log).

The cache-only rehearsal passed at both projector sizes and real Chromium 125% zoom. The full offline S10 journey also passed at 1280×720 and 125%. [Offline replay](../../panel/final/offline-matrix.log) · [S10 at 125%](../../panel/final/s10-zoom-125.log).

The review branch was read back from GitHub. The main ref and both production deployment IDs matched the pre-release baseline. The final local login returned HTTP 200 at 09:43:51 IST. [Production readback](../../panel/final/preservation-after.json).

## Demo click path

1. Open **Company demo**. In Fleet Command, open **Scenarios**, select **S10 · Slow steaming to the same approach window**, tick the fictional-input checkbox, and choose **Calculate selected demonstration**. This saves the comparison for the fresh visitor.
2. In the same tab, open **Fleet intelligence → Fleet review queue → PW Meridian → Open saved comparison**. Select the **10 kn** alternative, then **Continue to Decide → Mark reviewed → Approve**. If you return to Fleet Command to show **Waiting on Port**, choose **Close fleet review** before switching roles.
3. Use **Switch role** to switch to **Port Authority**. Open **Needs your action → Review proposal**, then **Review Company weather proposal → Continue to Decide → Mark reviewed → Approve → Hand into advisory boundary**. In **Needs action**, open the PW Meridian advisory and choose **Open for review → Approve and issue**. The card stays open between the two actions.
4. Switch to **Vessel Bridge**. Choose **Needs your action → Open advisory → Acknowledge receipt → Accept**.
5. Switch to **Port Authority**. From **Needs your action**, open **Review accepted proposal**. Show the **Decide** tab and choose **Run frozen demo outcome**.
6. Switch to **Fleet Command** and show **Outcome completed**. **Open advisory** goes to the exact record.
7. Switch to **National Command**, then open [Research](http://127.0.0.1:4264/research) and show the **Decision policy benchmark**.

S10 is a fictional comparison. Both options reach the same modeled approach window, and the illustrative anchorage wait differs by 4.00 h. The local clock is pinned to the retained replay snapshot. The hosted fixture uses a time-relative window and may show different absolute waits.

## Offline backup

Use Left or Right to move one slide and Home or End to jump. The 11-slide backup passed keyboard checks offline at both projector sizes. [Open slides.html](../../panel/backup/slides.html) · [Backup film](../../panel/backup/portwatch-golden-path.mp4) · [Slide checks](../../panel/final/slides-check.log).

## Rehearsal checks

Run from the review checkout after starting the panel:

```powershell
$env:PORTWATCH_PANEL_ORIGIN = 'http://127.0.0.1:4264'
$env:PORTWATCH_PANEL_API = 'http://127.0.0.1:9299/api'
Set-Location india-portwatch-terminal
node qa/panel-smoke.mjs --panel --headed
node qa/panel-smoke.mjs --replay
```

At 12:30 IST, check projector size, browser zoom, the REPLAY badge and offline slides.
