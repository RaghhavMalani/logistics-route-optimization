# Panel runbook

The review starts at 13:30 IST on November 4, 2026.

## Panel links

- **Primary** [Main login](https://india-portwatch.vercel.app/login) · [Main tour](https://india-portwatch.vercel.app/tour).
- **Hosted fallback** [GitHub preview](https://india-portwatch-c81gnkakq-flash2404s-projects.vercel.app/login). Chrome may prompt for Vercel sign-in.
- **Local fallback** [Local login](http://127.0.0.1:4264/login). The detached stack is running.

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



## Demo click path

1. Open **Company demo**. In Fleet Command, open **Scenarios**, select **S10 · Slow steaming to the same approach window**, tick the fictional-input checkbox, and choose **Calculate selected demonstration**. This saves the comparison for the fresh visitor.
2. In the same tab, open **Fleet intelligence → Fleet review queue → PW Meridian → Open saved comparison**. Select the **10 kn** alternative, then **Continue to Decide → Mark reviewed → Approve**. If you return to Fleet Command to show **Waiting on Port**, choose **Close fleet review** before switching roles.
3. Use the **Demo role** menu to switch to **Port Authority**. Open **Needs your action → Review proposal**, then **Review Company weather proposal → Continue to Decide → Mark reviewed → Approve → Hand into advisory boundary**. In **Needs action**, open the PW Meridian advisory and choose **Open for review → Approve and issue**. The card stays open between the two actions.
4. Switch to **Vessel Bridge**. Choose **Needs your action → Open advisory → Acknowledge receipt → Accept**.
5. Switch to **Port Authority**. From **Needs your action**, open **Review accepted proposal**. Show the **Decide** tab and choose **Run frozen demo outcome**.
6. Switch to **Fleet Command** and show **Outcome completed**. **Open advisory** goes to the exact record.
7. Switch to **National Command**, then open [Research](http://127.0.0.1:4264/research) and show the **Decision policy benchmark**.

S10 is a fictional comparison. Both options reach the same modeled approach window, and the illustrative anchorage wait differs by 4.00 h. The local clock is pinned to the retained replay snapshot. The hosted fixture uses a time-relative window and may show different absolute waits.

## Release evidence

The main frontend serves merge commit **451492fafd6993c6c1573697465e9d202094a07b** on Vercel **dpl_7M6Jy4gZetTzM28ppd4AmbcS2s3a**. It uses isolated Railway API **33f27ecf3be54c2054b7e035fea5b054266980a3**. The Git preview frontend serves **07fe845a56092823bd3b4a06c4c690ea580a7a15** on Vercel **dpl_AmLGHaowwuZxdmK2qUXkbEqpY7gR**. The local fallback still serves **33f27ecf3be54c2054b7e035fea5b054266980a3**.

The production login reported **Data service Reachable**, the 3D tour rendered, and all four demo buttons opened their workspaces. The S10 browser journey and Research benchmark passed at 1366×768 and 1280×720 with zero console errors and failed API calls. [Production SHA receipt](../../panel/release/production-binding.json) · [1366 smoke](../../panel/release/production-smoke-1366.log) · [1280 smoke](../../panel/release/production-smoke-1280.log) · [Preview smoke](../../panel/release/preview-smoke.log) · [PR](https://github.com/RaghhavMalani/logistics-route-optimization/pull/9).

## Offline backup

Use Left or Right to move one slide and Home or End to jump. [Offline slides](../../panel/backup/slides.html) · [Backup film](../../panel/backup/portwatch-golden-path.mp4).

## Rehearsal checks

Run from the review checkout after starting the panel:

```powershell
$env:PORTWATCH_PANEL_ORIGIN = 'http://127.0.0.1:4264'
$env:PORTWATCH_PANEL_API = 'http://127.0.0.1:9299/api'
Set-Location india-portwatch-terminal
node qa/panel-smoke.mjs --panel --headed
node qa/panel-smoke.mjs --replay
```

Before the panel, check projector size, browser zoom, the REPLAY badge and offline slides.
