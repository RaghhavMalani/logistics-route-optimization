# Backend hosting plan

Updated 3 December 2026. **Preparation only; nothing deployed or provisioned.**

This is the authoritative future hosting plan. The backend, previews, backups, release process and rollback all operate independently of the former hosting platform. There is no option to remain there, create another preview there, or retain it as the operational fallback. Historical deployment and billing records remain evidence, not future instructions.

The current application and all live resources remain untouched until a separately approved cutover. This document does not authorise a merge, deployment, resource purchase, data deletion or billing change.

## Target architecture

```text
Browser
  -> Vercel frontend
  -> same-origin /api rewrite
  -> HTTPS API on an owned subdomain
  -> Caddy on one Google Compute Engine VM in Mumbai
  -> FastAPI: one Uvicorn worker and one scheduler owner
  -> durable state on the VM's persistent disk

Private backup copies and disk snapshots -> tested restore on this VM platform
Local PC -> independent offline demo and default development/preview environment
```

The default cloud target remains Google Compute Engine in `asia-south1`, with a 30–50-GB balanced persistent disk. No resource has been created. Domain, machine size and budget require approval before provisioning. No optional ML training, trial collector or held application release is bundled into the hosting move.

## Capacity and cost qualification

The dated workload measurements in [the historical cost-stop record](operations/HOSTING_HANDOFF_HISTORY.md) show an average working set of 2.66 GB and a measured peak of 5,170,126,848 bytes. They are November measurements, not a current benchmark. For the unchanged application, qualify an 8-GiB machine first; 2-GiB and 4-GiB machines are below that historical peak. A smaller machine is eligible only after local memory improvements and a representative load run demonstrate enough headroom for the application, OS, proxy and containers.

Use one worker. Benchmark scheduler peaks, scenario/Monte Carlo work and the full demo path locally before choosing limits. Require a 24-hour target-host qualification including scheduled jobs, no OOM, healthy writes, sufficient disk reserve and acceptable response times. Do not reduce capacity merely to meet an estimate.

Obtain current compute, disk, IPv4, egress and backup-storage prices before selecting a budget. The old cost comparison is not a current quote. The future budget covers the chosen VM platform and backup storage only, with no legacy-host subscription or rollback allowance. Configure alerts for actual and forecast spend at approved thresholds; alerts are not a hard spending cap. No budget or billing setting is changed by this plan.

## Runtime and security

- Run the backend and Caddy in a dedicated Docker Compose project, using an image pinned by digest and source SHA. Do not start development profiles or duplicate refresh workers.
- Keep exactly one scheduler owner and one production writer. Request handlers continue to read stored source snapshots; opening a workspace never calls a provider.
- Mount durable state at `/srv/portwatch/state` on the VM, mapped to the application's `/app/state`. Preserve the established subpaths, ownership, permissions, SQLite sidecars, evidence and source provenance. Keep certificate storage durable.
- Expose HTTPS on the owned API subdomain, with the backend reachable only through the private Compose network. Verify unbuffered SSE and keep-alive through the frontend path.
- Set restart-on-failure/boot behaviour, bounded container and proxy logs, disk alarms, and service-health monitoring. Preserve the 20% free-space reserve. Do not restart a healthy service for upstream publication lag.
- Keep secrets in an owner-only environment file or approved secret store. Never place values in Git, image layers, process arguments, screenshots, manifests or logs. Preserve identity/signing continuity during transfer.
- Keep existing source permissions, honesty labels, data policies and the weather-relay setting. The relay is an independent Vercel component; moving the backend does not justify enabling, disabling or deleting it without qualification and approval.

## Backups and independent recovery

Follow [DATA_RETENTION](DATA_RETENTION.md). Preserve all critical databases, referenced originals, ledgers, declarations, audit trails, outcomes and unclassified files. An old local export is historical evidence, not a current migration snapshot.

Before a release, back up the actual selected critical scope, including committed WAL and critical non-database dependencies. Keep the 1.5-times free-space guard on the selected uncompressed scope and at least 20% free after staging. Compression never waives a guard. A failed guard stops the release; it is not permission to delete data.

The target-host policy retains two verified critical sets and one verified full set, with a full backup weekly. Keep private off-host copies so a lost VM/disk is recoverable; storage choice and spend need approval. A newer verified set and dependency manifest must exist before any separately approved retirement of an older set. Do not use helpers that lack the approved critical/full scope and guards.

Record file names, sizes, SHA-256, image digest, source SHA, configuration revision and integrity results without secret values. Test restore into a disposable copy on the chosen platform. The rehearsal must recover workflow and audit records as well as provider/model inputs. Never manually unlink live WAL/SHM/journal files.

## Migration and cutover gates

1. Prepare and verify an isolated target restore while its scheduler and external collectors are disabled. Do not let validation write back to the existing live source.
2. Implement and test a real all-writers maintenance gate before scheduling cutover. It must cover API mutations, schedulers, startup importers and private jobs. A proxy write block alone is insufficient; do not invent an unsupported environment flag.
3. In an explicitly approved short read-only window, drain writers, create the final consistent database and non-database image, transfer the delta and compare every checksum. Record the cutover manifest and elapsed maintenance time.
4. Prove destination health and a tested recovery checkpoint before routing users. The replacement becomes the sole writer/scheduler owner; old copies do not continue independently.
5. Stage a frontend whose `/api` rewrite and release-identity checks refer only to the new API. Establish a verified VM-bound frontend checkpoint before any subsequent candidate release. Existing frontend deployments with old API rewrites are not eligible future rollback targets.
6. After the separately approved routing cutover, run the full production checks in [the release procedure](../work/integration/RELEASE_PLAN.md). On failure, recover the VM/image/state and its matching frontend checkpoint. Do not route back to the former provider.
7. Retire the legacy account, resources and integrations using the separate [retirement checklist](operations/HOST_RETIREMENT_CHECKLIST.md), only after independent restore is verified and deletion/billing approval is explicit. There is no seven-day paid legacy-host fallback in this plan.

## Releases and rollback on the target platform

Use normal merge commits only after the user authorises a merge. Require full CI green on the exact approved main SHA, verified backups, a recorded last-known-good image/disk/configuration checkpoint, and frontend/backend identity agreement before release. Any platform-specific verification changes require their own reviewed code and tests; do not weaken identity assertions.

Deploy and verify the backend first, then promote the matching frontend. Service health gates release: database opens, disk reserve, an advancing sole scheduler and no failed writes. Record source freshness separately. Verify both projector sizes, the full role handoff, Story, Research, tour, command palette, split twin and SSE with honest labels and no golden-path console/API errors.

Rollback uses the previous verified image on this VM platform and a matching frontend that still routes to the new API. Preserve current data when compatible. If a state restore or schema reversal is necessary, quiesce writers and preserve/reconcile post-cutover decisions and audit entries before restoring; never discard new writes silently. Keep tested forward recovery when reverse compatibility cannot be proved. Never activate two writers.

## Weather-network qualification

No target-host TLS result is claimed. On an approved Mumbai VM, repeat the surface/marine DNS, address-family, TLS, HTTP and handshake/certificate timing matrix, then measure real registered-port cycles. Report per-attempt and per-cycle delivery and all 429s. Retain the existing relay if uncertain; any relay change requires a separate approval and smoke gate.

## Previews and offline fallback

Default previews and demo fallback to the local PC with retained backup data and blocked external collection where required. The existing `start-panel.ps1` path remains independent of any cloud backend. If a cloud preview is explicitly approved, use a short-lived VM on the selected platform with an owner, expiry and verified teardown of the VM, disks and reserved IP. Do not leave persistent preview services or stopped charged disks.

## Status

Plan revised; no execution performed. Live configuration, current deployment bindings, integrations, resources, secrets, state and billing remain unchanged. Historical receipts are indexed in [hosting handoff history](operations/HOSTING_HANDOFF_HISTORY.md).
