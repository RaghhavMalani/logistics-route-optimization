# Complete Railway exit: preparation only

Prepared 3 December 2026. The user clarified: **prepare complete Railway exit; make no production changes yet**. This document does not authorise a deployment, restart, resource/billing change, integration removal, credential revocation, volume deletion or data purge. Feature/documentation pushes remain authorised; no PR or merge is part of this work.

## Current boundary

- GitHub main: `a4316995376658deff4342d3ce7fdb4dc509b48d`, recorded before the branch pushes.
- Vercel production: `dpl_5w6JMpAvptww7SUS4h4vDciSxoBp`, source `3aa285903d795d785b562d44502b6f72d5bf6f8d`. Automatic production domain assignment is held. Do not promote the held weather release.
- Railway project `india-portwatch-api`: `983b8896-688f-47ea-a693-6985e84ab03b`; production environment `7a940de4-9c13-411e-ad59-eb30ee42a9d4`; service `api`, `128a61e8-a333-4c93-aa77-550d4e923495`; volume `api-volume`, `e8138731-4d1a-408f-b453-7343c2adbe57`.
- Railway project `portwatch-weather-preview`: `b75c6e67-ea63-45d3-9d48-2d1efa5042c6`, currently no service. The remaining non-production environments are empty.
- Both projects report `prDeploys=false`, `botPrEnvironments=false`, and no environment deployment triggers. No push-triggered Railway deployment is configured.
- The production service's current control-plane `latestDeployment` is `8e2b2695-20d6-476b-8662-8d1cd15f046e`, `FAILED`, dated 16 September in the response. This predates these pushes and conflicts with the prior November successful-deployment receipt. Do not treat it as a verified usable rollback. Reconcile active/retained deployment history and service reachability before any migration execution.
- The prior known-good Railway rollback receipt is `18d755a3-c18b-4d94-8d03-878eaaf6f197`. Confirm it remains available before relying on it; do not restart it as part of this plan.

Private read-only receipts are local under `work/push-safety-20261203/`. No secrets, state databases or raw backup manifests belong in GitHub.

## Exit acceptance criteria

The exit is complete only when the replacement API and its single scheduler own all production functions, every critical record has a verified recoverable copy, Vercel no longer routes any active environment to Railway, all relevant Railway integrations/credentials are removed, and Railway services/volumes/projects and any recurring paid subscription have been explicitly retired. Merely disabling Git pushes or logging out of the CLI does not stop runtime/storage charges.

## 1. Prepare the destination, separately approved

Use the [single-VM plan](../VM_MIGRATION_PLAN.md) as the technical baseline. Its pricing and memory observations are dated November; refresh measurements and obtain approval for the chosen host and budget before provisioning anything. No VM or new service is created by this preparation.

For the unchanged build, the measured historical burst exceeded 5 GB. Do not assume a 2-GB or 4-GB VM can safely run it. Qualify a suitable Mumbai instance and 30–50-GB durable disk using the existing workload and explicit headroom. Keep application changes, optional ML work and the held weather release out of the migration.

Run the backend plus Caddy in Docker Compose, one Uvicorn worker and exactly one scheduler owner. Keep API traffic private behind HTTPS, permit long-lived SSE without buffering, set automatic restart and bounded logs, and monitor database/write health, disk reserve, memory and the process. Keep the existing honesty labels and source freshness policy.

Use an owned API subdomain. Secrets live in an owner-readable environment file or an approved secret store, never the image, repo, screenshots or logs. Copy values through a private channel; inventory variable names only in evidence. Verify authentication/signing keys, source credentials, state paths, release identity, allowed origins and scheduler/source flags. Keep the weather-relay flag at its existing setting. A Vercel relay is a separate network dependency and must not be deleted merely because the backend is moving.

## 2. Establish a fresh recoverable state

The November full local export is useful historical evidence, not a current migration backup. On execution approval:

1. Reconcile current volume contents with [DATA_RETENTION](../DATA_RETENTION.md). Preserve every unclassified path as critical. Include identity/session, handoff/advisory/audit, outcomes, ledgers, declarations, research evidence, forecast ledgers and referenced originals. SQLite WAL/SHM/journals belong to the parent store; never unlink them.
2. Apply only separately approved retention actions. The existing free-space rule requires at least 1.5 times the actual selected backup size free, and at least 20% free after the backup. If the guard fails, stop; do not upgrade or delete data automatically.
3. Make a SQLite-consistent backup and a complete file/DB manifest, with names, sizes, SHA-256, expected store counts and integrity results. Any temporary SSH key must be registered, used and removed in one guarded operation, with removal verified. Do not print credentials or database rows.
4. Copy privately to the user's local backups directory, verify every checksum locally, and test restore/integrity on a separate copy. Restore a full dataset on the replacement host with the scheduler initially disabled and outbound collection suppressed. Check paths, permissions and all critical stores.
5. For the final delta, use an explicitly scheduled short read-only window: quiesce source/workflow writers and the old scheduler, take the consistent final image, transfer and verify it, then grant the replacement sole write/scheduler ownership. Never run two independent production writers against diverging copies.

Keep two verified critical sets and one verified full set under the approved policy. Encrypted off-volume copies remain a separate approval; do not configure R2 or other paid storage now.

## 3. Qualify before changing routing

- Pin source SHA and image digest. Any code or platform-binding changes require green CI on the exact approved SHA. No new main merge is authorised by this document.
- Replace Railway-specific release verification with equally strict destination identity/digest/SHA checks in a reviewed branch. Do not skip identity assertions or weaken smoke tests to accommodate a VM.
- Confirm service health: DB opens/integrity, sufficient free bytes/reserve, one advancing scheduler, no failed writers. Record upstream freshness separately; publication lag is not a service failure.
- Rehearse the complete demo on the replacement: both projector sizes, S10 → Company → Port → Vessel → outcome → Company completed, Story, Research, command palette and split twin; verify zero golden-path console/API errors and working SSE.
- Exercise expensive scheduled jobs and request paths before choosing the memory limit. Repeat surface/marine TLS diagnosis from the destination network without changing provider terms or trial permissions. Retain the relay if its necessity is uncertain.
- Record fresh Vercel routing/deployment and Railway data/deployment rollback targets and exact restore steps. A failed/stale metadata record is not a rollback guarantee.

## 4. Cut over, only after explicit approval

Change the production Vercel `/api` rewrite to the verified replacement HTTPS API. Remove retired Railway preview destinations from active preview configuration; previews should use local or separately authorised short-lived environments. Keep main/production untouched until the separately approved release/cutover.

After routing changes, smoke the public frontend through its same-origin `/api`, both viewport sizes and all the golden-path checks. Verify the API reports the intended SHA and destination identity and that writes land only in the replacement state. If any service/golden-path check fails, restore routing first and perform the documented state reconciliation before restarting the old writer. Never silently discard writes made after cutover.

Keep Railway stopped, with its volume and rollback evidence preserved for seven days, if the user approves that rollback window. Stopped compute can still incur storage/subscription charges; choose a shorter window only by explicit decision after a verified independent restore path exists. Do not leave a live duplicate scheduler running for rollback.

## 5. Remove the remaining Railway ties after the rollback window

This is the final, separately approved destructive stage:

| Tie | Retirement action and proof |
|---|---|
| Vercel API rewrites and environment values | Point active production/preview routes and API base URLs at the replacement; verify no active `*.up.railway.app` destination remains. Preserve historical source references as history. |
| GitHub Railway App/repository access | Remove the repository from the Railway GitHub App installation or uninstall that installation if it serves no other repository. Verify no Railway webhook, deployment trigger or environment integration remains. Do not revoke an organisation-wide app used by unrelated projects. |
| GitHub Actions and deploy hooks | Remove active Railway upload/deploy jobs, service/project variables and deploy hooks in a reviewed branch. Remove associated GitHub secrets through their settings without exposing values. Do not rewrite existing commits. |
| Railway services and volumes | After verified current off-platform backup/restore and explicit deletion approval, delete the stopped API service and its production volume; retire both empty projects/environments. Retain private deletion and backup receipts. |
| Credentials and temporary keys | Revoke Railway project/workspace tokens and deploy credentials, remove temporary SSH registrations, and remove local CLI links/credentials. Rotate any application credential previously exposed/shared when warranted; preserve the destination's required identity/signing continuity. |
| DNS and network allowlists | Remove Railway-specific domains, redirects, CORS/allowlist entries and callbacks after the owned destination works. Keep Vercel-to-API SSE/keep-alive behaviour verified. |
| Local scripts, monitors and docs | Point active runbooks/health monitors at the replacement, retire expired Railway monitoring, and retain the independent offline start path. Archive legacy Railway receipts; do not erase provenance or backup evidence. |
| Billing/subscription | Inspect the workspace's remaining resources and recurring plan fee, then cancel paid Railway subscriptions only with the user's explicit billing approval. Confirm the next charge/retention consequences before account closure. Do not alter the USD 100 cap in this planning task. |

## Execution record

Nothing in stages 1–5 has been executed. No production setting, connection, resource, volume, deployment or billing limit changed. The only associated remote mutation authorised now is pushing clean feature/documentation branches to GitHub, without PRs or merges.
