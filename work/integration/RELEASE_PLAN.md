# Production release procedure for the VM architecture

Updated 3 December 2026. Preparation only. This procedure supersedes the old platform-specific release instructions. The authoritative architecture is [the backend hosting plan](../../docs/VM_MIGRATION_PLAN.md). No merge, deployment or production change is authorised now; the held weather release remains held.

## Preconditions before the first cutover

- Qualify the approved VM, durable state and single scheduler owner. Implement/test the all-writers maintenance gate, consistent transfer and restore rehearsal from the hosting plan.
- Replace hard-coded old-platform release bindings in a reviewed feature branch with equally strict VM instance/image/digest/SHA identity checks. Existing verification scripts are not assumed compatible; do not skip assertions or invent deployment flags.
- Prepare the actual VM deploy/restore tooling with backup scope, free-space checks, private credentials and failure handling. This document does not claim that tooling already exists.
- Establish a verified frontend checkpoint whose same-origin API rewrite points at the new HTTPS API. An older deployment routing to a retired backend cannot be used as the future frontend rollback.
- Keep current production untouched until the user approves the migration and the relevant merge/cutover separately.

## Exact-main CI gate

Every future production release needs full CI green on the exact approved current main SHA, including backend/build and browser checks. Green PR CI alone is insufficient. Use a normal merge commit only after user authorisation. Record the full SHA, run URL and gate receipt; if main advances, qualify that new SHA before continuing.

Retain the existing exact-main gate's intent, and review any provider-specific assumptions before using it on the target architecture. Never treat queued, skipped, running, missing or failed jobs as green. Run the gate before the backup and again immediately before backend deployment and frontend promotion.

## Backup and release receipts

Before each deploy:

1. Record the current VM identity, immutable image digest, source SHA, configuration revision, disk/snapshot/backup IDs, API URL and frontend deployment/routing checkpoint.
2. Verify a recoverable critical backup plus its non-database dependencies. Apply the 1.5-times free-space guard to the actual selected uncompressed set and maintain at least 20% free after staging. Stop if a guard fails.
3. Verify SQLite integrity, every file checksum and restore compatibility. Keep secrets and data private. Do not delete live sidecars or substitute an old incomplete export.
4. Retain two verified critical sets and one full set under the approved policy; take a full weekly. Retire older sets only after replacement verification and explicit deletion approval. No VACUUM, SQL purge or new storage purchase is implicit.

The rollback source is the last verified VM image/state/configuration checkpoint, not an old hosted-service deployment. Archive prior host IDs as history rather than placing them in the active rollback table.

## Configuration checks

- **Frontend:** preserve the reviewed framework/build settings, same-origin `/api`, production authentication and hidden-by-default research PDF. Production rewrites target the approved owned API subdomain. Preview builds use an explicitly isolated local/short-lived environment; no preview points at production by accident.
- **Backend:** verify the exact approved source SHA, image digest, production release environment, provenance manifest and destination identity. Confirm one Uvicorn worker and one scheduler owner.
- **State:** verify the VM's durable mount and the application's established database/evidence paths, identity/signing continuity, permissions and schema compatibility.
- **Network:** verify HTTPS, allowed frontend origins and long-lived SSE without buffering. Do not rely on an old provider's private DNS, injected IDs or credentials.
- **Sources:** retain approved credentials, licence policies, freshness/collection flags and the current weather-relay setting. Request handlers read snapshots. Upstream freshness alone never blocks a healthy service release.

## Deployment order

1. Hold automatic frontend production assignment while qualifying the backend and its matching frontend.
2. Deploy the approved backend image on the target VM using the tested guarded procedure. Quiesce/drain writers where required and retain a single owner throughout.
3. Check direct service health, exact source/image identity, database access, free bytes/reserve, scheduler progress and successful writes. A successful HTTP response alone is insufficient.
4. Recheck exact-main CI, then stage/promote the frontend with the same source SHA and the verified new API rewrite. Verify its public alias, deployment ID and same-origin backend identity.
5. Run the production verification below. Only after all checks pass may the separately approved normal frontend promotion behaviour resume. Record both service and data status in the release report.

## Production verification

Use isolated demo sessions at 1366 × 768 and 1280 × 720. Verify:

- `/api/health`: service healthy, exact approved SHA and VM/image binding, database and disk checks, one advancing scheduler, no failed writes. Record source freshness as a separate result.
- `/api/demo/session` succeeds; all four role entries open the intended workspace.
- S10 → Company approval → Port review and issue → Vessel acknowledgement and acceptance → Port outcome → Company completed → Admin → Research.
- Story end to end; tour renders; command palette works; foreground split twin advances at ×60 with both metrics; SSE updates handoffs.
- Research PDF remains hidden by default; replay/simulation, source dates, latest-available and stale/unavailable labels remain truthful.
- No golden-path console errors or failed API calls. Save screenshots, smoke logs and the immutable SHA/image/routing receipt.

Use smoke tools only after their destination-identity guard has been correctly adapted and tested. Do not remove a guard to make this platform pass.

## Failure and rollback

1. Stop promotion and quiesce the affected writer before any state restoration. Preserve a consistent copy of any new decisions, outcomes and audit entries.
2. Restore the previous verified backend image/configuration on the VM platform. Keep current state when compatible; otherwise use the tested restore/forward-recovery procedure and reconcile post-deploy writes before reopening mutations.
3. Restore the matched VM-bound frontend deployment or routing checkpoint. It must continue to address the new API; historic frontend deployments with a retired-host rewrite are ineligible.
4. Verify both direct and same-origin service health, source/image identity, writer ownership and the full golden path. Record the resulting IDs and incident evidence.

Do not use a former hosting platform as the runtime, preview, emergency fallback or rollback. The independent local demo remains available while an incident is recovered. No force-push, reset of main or silent loss of user/audit state is permitted.

## Historical evidence

Earlier provider IDs, billing and backup receipts remain preserved in Git and the private local evidence. See [the handoff history index](../../docs/operations/HOSTING_HANDOFF_HISTORY.md). They are not current deployment instructions.
