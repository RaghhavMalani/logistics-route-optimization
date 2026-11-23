# Single-VM backend migration — plan only

Prepared 22–23 November 2026. **Not executed.** No VM, disk, IP address,
budget, new Railway service or application deployment was created. Railway
production remains `3aa2859`, and the weather release remains held. This plan
requires a separate migration approval. It does not authorize deletion of any
production-volume file or activation of the staged weather release.

## Measurements and sizing decision

The [cost-stop receipt](operations/RAILWAY_COST_STOP.md) records the full
inventory, resource changes and private local export. Railway CPU averaged
0.239 vCPU over the previous week, with sampled peaks of 1.713 vCPU. RAM
averaged 2.66 GB; the cgroup lifetime peak was 5,170,126,848 bytes. One backend
process owns the scheduler. Current live caps are 2 vCPU / 6 GB.

| Mumbai machine | Memory | Assessment for this application |
| --- | ---: | --- |
| `e2-small` | 2 GiB | Reject: below the measured steady working set. |
| `e2-medium` | 4 GiB | Conditional target only: below the measured burst. Do not move the unchanged build onto it. |
| `e2-standard-2` | 8 GiB | Safer unchanged-build starting point, with headroom for the measured burst; still requires load verification. Costs more than the cleaned-up Railway production workload. |

E2 shared-core machines expose two vCPUs with fractional sustained CPU:
`e2-small` has 0.5 and `e2-medium` has 1 effective vCPU, with burst capacity.
Do not size from the visible CPU count alone. See Google's
[E2 shared-core specification](https://docs.cloud.google.com/compute/docs/general-purpose-machines#e2_shared-core).

Before selecting `e2-medium`, test memory reductions on a local or explicitly
approved short-lived test VM: keep one Uvicorn worker, set
`PORTWATCH_REFRESH_CONCURRENCY=1`, and benchmark native numerical-library
thread limits (`OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS`, `MKL_NUM_THREADS`,
`NUMEXPR_NUM_THREADS`) at 1. These are proposed test settings, not changes made
to Railway. Investigate full-history weather/feedback scans and bound memory
without changing decision policy or discarding evidence. Code changes need
their own CI and approval.

Require a 24-hour run including the most expensive scheduled refresh, Monte
Carlo/scenario work, the complete demo path and warm role homes. For the
4-GiB machine, application peak must remain below approximately 3 GiB so the
OS, Caddy and Docker have headroom. Require no OOM, unacceptable CPU throttling
or failed requests. If that fails, use an explicitly approved 8-GiB budget or
stay on the now cheaper Railway production service.

## Monthly estimate, not a provisioned resource

Current USD Mumbai rates were retrieved read-only from the Google Cloud
Billing Catalogue API. The public [SKU receipt](operations/GCP_PRICING_SKUS.json)
records prices effective 22 Nov 2026: E2 core `$0.0261993/vCPU-hour`, RAM
`$0.00351072/GiB-hour`, and balanced persistent disk `$0.12/GiB-month`.
The [official catalogue API](https://docs.cloud.google.com/billing/docs/how-to/catalog-api)
provides the underlying rates. Compute below assumes 730 hours/month, no
credits, commitments or Spot discounts.

| Configuration | Compute | 50-GiB pd-balanced | External IPv4 | Base monthly total |
| --- | ---: | ---: | ---: | ---: |
| `e2-small` — unsafe for this workload | $14.69 | $6.00 | $3.65 | $24.34 |
| `e2-medium` — only after memory gate | $29.38 | $6.00 | $3.65 | $39.03 |
| `e2-standard-2` — unchanged-build candidate | $58.75 | $6.00 | $3.65 | $68.40 |

A 30-GiB disk saves $2.40/month; recommend 50 GiB for copy, restore and growth
headroom. These totals use one combined boot/data disk; a separate boot disk
must be added to the estimate if chosen. IPv4 is $0.005/hour under
[Google's network pricing](https://cloud.google.com/vpc/pricing).
Internet egress, snapshots/object storage, tax and any continued Railway plan
fee are additional. Allow an initial $1–3/month contingency for low traffic
and backups, then replace it with measured usage. Large downloads can exceed
that allowance. No load balancer, Cloud NAT, Kubernetes or Cloud SQL is needed.

Cleaned-up Railway production measures about $1.16/day, approximately
$35/month at the current workload. A safe unchanged-build GCE move is therefore
not an immediate cost saving. A qualified `e2-medium` mainly adds disk headroom
and predictable compute cost. Do not choose an unsafe size to meet a budget.

At approved provisioning time create a project-scoped **$50/month alerts-only
budget** for the medium configuration, with actual-spend alerts at 50%, 75%,
90% and 100%, and forecast alert at 100%. Send to billing owners and the
project owner. If the 8-GiB configuration is selected, explicitly approve an
approximately $80 budget first. Alerts are not a hard spending cap and are
not instantaneous. See [Google budget setup](https://docs.cloud.google.com/billing/docs/how-to/budgets).
No budget has been created by this planning task.

## Runtime and security

Use one VM in `asia-south1` with a static external IP and a 50-GiB
`pd-balanced` disk. Disable automatic deletion of the production disk when a
VM is deleted. Mount durable application state at `/srv/portwatch/state`,
mapped to `/app/state`; keep Caddy certificate storage durable too. Retain
the existing authoritative state paths and test ownership/permissions on the
destination copy. Monitor free bytes, alert at 70% and 80% used, and retain
the 20% free reserve. More disk does not solve unbounded evidence growth:
the separate [retention proposal](DATA_RETENTION.md) still needs approval.

Prepare a dedicated production Compose file, rather than starting the existing
development Compose stack with its pipeline, optional refresher, Kafka and
Postgres profiles. Exactly two long-running containers are needed:

1. Backend: approved image pinned by digest and source SHA, existing bootstrap
   and API entry point, **one Uvicorn worker** and one in-process freshness
   scheduler owner. No second cron/refresher or trial collector. Backend port
   8000 stays on the private Compose network. Preserve licence/authentication,
   source provenance, honesty labels and all approved source policies.
2. Caddy: HTTPS reverse proxy on 80/443 to the backend. Use a subdomain the
   user owns (`api.<owned-domain>` is a placeholder, not an assigned domain).
   Add its A record after the target IP is verified. Configure long-lived SSE
   forwarding without response buffering, and test it through Vercel.

Set `restart: unless-stopped`; enable Docker at boot and a systemd unit for
the Compose project. Set Docker logs to `json-file`, `max-size: 10m`,
`max-file: 3` per container, and cap host journald around 100 MB. Rotate Caddy
access logs or send them to bounded stdout. Disable debug payload logging.
Probe parsed **service** health, not merely HTTP 200 and not upstream data
freshness; do not restart a healthy service because IMF publication is late.

Store secrets in `/etc/portwatch/backend.env`: directory mode 0700, file mode
0600, owned by the dedicated service user. Never commit it, bake it into an
image, place it in startup metadata, expose it in process arguments or print
it in logs. Docker-admin access is privileged; restrict it accordingly. Copy
the required values through an authenticated private channel at migration
time. Preserve the weather relay flag exactly until a separately approved
change; do not silently enable the held candidate. No secret values appear
in this plan.

Build from a clean Git archive with the approved provenance manifest, not the
dirty workspace root or its private backups. Validate the image's reported
SHA and state paths. The current main and the running image differ; select
the migration SHA explicitly. If code or Vercel routing changes are needed,
use a normal merge and green CI on the exact new main SHA before deployment.
Do not combine this migration with the held weather release by accident.

## Data transfer and cutover

The verified local export contains 171 critical SQLite databases and is
913,649,664 uncompressed bytes. It is per-database consistent, not a single
transaction across all stores. **It is not a full-volume migration copy.**
The move must also preserve critical non-database originals, JSONL records,
forecasts, pinned evidence, permissions and backup manifests described in
`DATA_RETENTION.md`.

1. Inventory the complete source path set, hashes, sizes and active writers.
   Recheck local backup hashes and perform a restore rehearsal on an isolated
   destination. Preserve the existing production volume and on-volume sets;
   no pruning is authorized by this plan. Where a new backup is needed, apply
   the 1.5× free-space guard to the actual selected set and require at least
   20% free after backup. Current low source free space is a blocker to any
   additional on-volume backup, not permission to delete files.
2. Stage a bulk encrypted transfer with checksums while the source remains
   live. Live SQLite bases alone are not adequate: use verified consistent
   snapshots including committed WAL contents. Do not let destination
   validation jobs write to the source or start a second owner of its data.
3. **Pre-cutover requirement:** prove an all-writers maintenance gate that
   blocks API mutations and pauses scheduled, startup and private background
   writers while the old container remains reachable. There is no verified
   such control in the current release. A proxy write block alone does not
   stop a scheduler. Implement/review/test this control before scheduling the
   window; do not invent an unsupported environment flag. Railway SSH needs
   a running deployment, so “stop Railway, then SSH-copy it” is not a plan.
4. In the announced short read-only window, activate the maintenance gate,
   drain writers, take the final consistent database/non-database snapshots,
   transfer the delta and compare every path/hash. Record the cutover manifest
   and elapsed downtime. Stop the old Railway service only after final
   transfer verification. Its volume and service remain undeleted.
5. Start the GCE backend with one scheduler owner, verify its service health,
   SHA, free space, writer and source provenance. Run direct-API checks before
   routing real users. Change the reviewed Vercel API rewrite to the new HTTPS
   origin and promote only after the exact-main CI gate, required backup and
   rollback receipts pass. Keep previews pointed at local/ephemeral backends.
6. Smoke the same-origin production path at 1366×768 and 1280×720: health,
   demo-session, S10 → Company → Port → Vessel → outcome → Company completed,
   Admin, Research, tour, split twin and SSE. Require zero console/API errors,
   current/stale labels to be truthful, one scheduler and no failed writers.
   Check TLS/cert renewal, reboot restart, log bounds and disk alarms too.
7. Keep Railway **stopped, not deleted, for seven days**. Its preserved volume
   still incurs storage charges (roughly $0.14 for seven days at 4 GB), and
   workspace plan charges may remain. No second live scheduler. Decommission
   only after explicit approval and a tested off-host restore.

## Rollback without losing new decisions

Record Vercel deployment, Railway deployment, GCE image/disk snapshot, source
SHA and configuration before any future cutover. Current reference targets:
Vercel `dpl_5w6JMpAvptww7SUS4h4vDciSxoBp`; Railway
`18d755a3-c18b-4d94-8d03-878eaaf6f197` at `3aa2859`. Re-record them at the
actual migration, since a plan is not a fresh rollback receipt.

If the new backend has accepted writes, pointing at Railway's old baseline
would lose handoffs, outcomes and audit entries. Re-enter a read-only window,
freeze GCE writers, take a verified consistent backup of the new state and
reverse-copy the compatible current critical and non-database state onto the
preserved Railway volume using a reviewed restore procedure. Verify hashes
and schema compatibility before starting its single scheduler. Restore the
old Vercel API routing, run smoke and keep the GCE writer stopped. Never run
two active writers or use a force-push. A schema-changing migration needs a
tested reverse-restore or forward recovery plan before cutover.

## Google-network weather relay decision

No GCE VM exists in the active Google project, and creating one would execute
part of the migration and incur spend. Therefore the Mumbai TLS test is
**not run** in this plan-only task. Cloud Shell or a laptop would not prove
the target VM's network path. Keep the existing Vercel relay deployment
`dpl_E6dmcT2CsD4jJcTdxTeDY9NRtrGn` and secrets intact; the current Railway
relay flag stays unchanged.

On an explicitly approved Mumbai test VM, repeat the same matrix for
`api.open-meteo.com` and `marine-api.open-meteo.com`: DNS A/AAAA, actual chosen
address, IPv4/IPv6, TLS 1.2/1.3, HTTP/1.1 versus HTTP/2, time to ServerHello
and certificate, chain bytes, and path-MTU evidence. Follow with persistent
client/keep-alive and the real registered-port batch cycles. Save timings and
redacted receipts, never credentials. Compare per-attempt and per-cycle
delivery over at least 12 hours, target ≥98% cycles and report every 429.
Retain the relay if there is any doubt; changing the flag or production
configuration needs the normal approval and smoke gate.

## Future preview rule

Default to local previews. Any cloud preview must be explicitly approved,
short-lived, labelled with an owner/expiry and have an actual external cleanup
mechanism plus a `finally` teardown. A label alone does not expire a VM.
After verification, destroy its VM, disks and reserved IP and verify absence;
do not leave stopped charged disks or create persistent Railway previews.
Keep production resources excluded by immutable IDs from every cleanup list.

## Completion gates before implementation

Approval is still needed for the migration, selected size/budget, owned API
subdomain, all-writers maintenance control, actual cutover and any production
retention change. No GCP resources or budgets were provisioned, no Google-VM
TLS result is claimed, and no production state was deleted by this work.
