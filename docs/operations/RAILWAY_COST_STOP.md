# Railway cost stop — 22–23 November 2026

**Later update, 25 November:** the user separately approved limited disk cleanup after a verified full local backup. It is complete and service health is `ok`, with 36.58% free. See the [disk recovery receipt](DISK_CLEANUP_20261124.md). The original cost-stop observations below describe 22–23 November.

Production image remains `3aa2859`; the weather candidate remains held. No new Railway service, deployment or production-volume deletion was performed. Production resource caps were changed live through the control plane without changing the deployment ID.

## Inventory and usage

One accessible workspace, two projects, nine services and five volumes were present. Railway’s billing counter showed $93.5478 for the cycle beginning 2 Nov 2026 11:14 UTC and ending 2 Dec. Published-rate allocation of usage returned by the API totals $94.7334. The $1.1856 difference has not been reconciled; these allocations are estimates, not invoice line items. Service estimates include their volume/storage components; do not add volume breakout costs twice. Two already-deleted historical services account for another $0.42 of the allocation.

| Project | Service | Purpose / what ran | Unique data | Period USD estimate | Allocation share | Disposition |
| --- | --- | --- | --- | ---: | ---: | --- |
| india-portwatch-api | `api-integrated-20261102` | Obsolete isolated panel preview; Python/FastAPI plus freshness jobs | Potentially unique preview/trial receipts and demo state; not compared byte-for-byte with production | 30.57 | 32.27% | Deleted |
| india-portwatch-api | `api-live-now` | Live freshness feature preview; Python/FastAPI plus freshness jobs | Potentially unique preview/trial receipts and demo state; not compared byte-for-byte with production | 16.38 | 17.29% | Deleted |
| india-portwatch-api | `api` | Production FastAPI backend and one freshness scheduler; Python/FastAPI plus freshness jobs | Yes: canonical users, workflows and evidence | 12.78 | 13.49% | Kept |
| india-portwatch-api | `api-health-preview` | Service/data health-gate preview; Python/FastAPI plus freshness jobs | Potentially unique preview/trial receipts and demo state; not compared byte-for-byte with production | 11.33 | 11.96% | Deleted |
| india-portwatch-api | `api-cargo-risk-preview` | Cargo Monte Carlo preview; Python/FastAPI plus freshness jobs | Potentially unique preview/trial receipts and demo state; not compared byte-for-byte with production | 8.84 | 9.33% | Deleted |
| india-portwatch-api | `api-ui-overhaul-preview` | UI overhaul preview; Python/FastAPI plus freshness jobs | Potentially unique preview/trial receipts and demo state; not compared byte-for-byte with production | 7.89 | 8.33% | Deleted |
| portwatch-weather-preview | `api-weather-trial` | Surface-weather direct/relay trial; Python/FastAPI plus freshness jobs | Potentially unique preview/trial receipts and demo state; not compared byte-for-byte with production | 3.79 | 4.00% | Deleted |
| india-portwatch-api | `api-feature-integration-20261104` | Integrated hardening preview; Python/FastAPI plus freshness jobs | Potentially unique preview/trial receipts and demo state; not compared byte-for-byte with production | 2.73 | 2.88% | Deleted |
| india-portwatch-api | `api-restored-preview` | Stopped legacy restore preview; Python/FastAPI plus freshness jobs | Potentially unique preview/trial receipts and demo state; not compared byte-for-byte with production | 0.01 | 0.02% | Deleted |

| Volume | Used MB before deletion | Provisioned MB | Period storage USD estimate | Disposition |
| --- | ---: | ---: | ---: | --- |
| `api-weather-trial-volume` | 1409.28 | 5000 | 0.0346 | Deleted/detached; provider 48-hour recovery grace |
| `api-live-now-volume` | 2999.42 | 5000 | 0.1375 | Deleted/detached; provider 48-hour recovery grace |
| `api-integrated-20261102-volume` | 4996.52 | 5000 | 0.2999 | Deleted/detached; provider 48-hour recovery grace |
| `api-volume` | 4033.02 | 5000 | 0.2271 | Kept attached to production |
| `api-restored-preview-volume` | 146.80 | 500 | 0.0147 | Deleted/detached; provider 48-hour recovery grace |

The eight preview services are absent from the final project service inventories. The four preview volumes are detached with `isPendingDeletion=true`, which is Railway’s documented 48-hour deletion grace, not a live attachment. No forced purge or replacement service was attempted. The only active attached volume is `api-volume`. The Vercel weather relay is outside Railway and remains intact. [Railway deleted-volume behavior](https://railway.com/changelog/2025-08-22-restore-deleted-volumes).

## Production controls and daily cost

| Metric | Measurement / result |
| --- | --- |
| Original caps | 8 vCPU / 8,000,000,000 bytes RAM |
| Last-hour RAM | Mean 2.98 GB, p95 3.41 GB, max 3.50 GB |
| Last-week five-minute RAM samples | Mean 2.66 GB, max 3.49 GB |
| Cgroup lifetime peak | 5,170,126,848 bytes, which captures shorter bursts missed by averages |
| Last-week CPU samples | Mean 0.239 vCPU, p95 0.679, max 1.713 |
| Applied caps | 2 vCPU / 6,000,000,000 bytes RAM |
| Live verification | `cpu.max=200000 100000`, `memory.max=5999996928` (page-rounded) |
| Deployment retained | `18d755a3-c18b-4d94-8d03-878eaaf6f197` |
| Scheduler | One in-process owner; no separate scheduler process or service cron |
| Trial/debug configuration | Trial product/start settings unset; no debug setting or extra standalone job found |
| Relay setting | Unset before and after; default off in the running build. No change made. |

Approved published marine/ensemble/FX collection and core refresh jobs remain. They were not relabelled as disposable trials. No active trial collector needed disabling. Reducing the cap below the observed burst would risk an OOM; no 2–4 GB limit was imposed merely to reduce the bill. Caps limit spikes and do not charge or save a reservation.

Last-day production usage at published rates is approximately $1.1626/day: RAM $0.9493, CPU $0.1916, storage $0.0198 and network $0.0019. The prior all-service daily rate was about $9.76, so deleting previews removes roughly 88% of the measured daily burn. Forecast about $35/month at the same workload, not a hard spending cap. Accrued charges are not refunded by deletion. Pending volume storage, if billed during grace, is at most about $0.05/day across the four deleted volumes. [Railway resource pricing](https://docs.railway.com/pricing).

## Local critical database export

The user explicitly authorized this off-volume local copy. It contains all 171 databases selected by `DATA_RETENTION.md`, including three pre-import images. The set is 913,649,664 uncompressed bytes. Provider caches, non-database originals and release backup sets are not part of this export. It is not a full-volume migration copy.

Location: `D:/LogisticOptimization-_Capstone_168/backups/2026-11-22/critical-3aa2859/`. The date reflects the actual local snapshot night. The directory is owner/SYSTEM restricted and excluded by local Git metadata; private data is not committed.

Each source main/WAL pair was copied during a verified stable interval into separate ephemeral `/tmp` storage. SQLite recovery/normalization happened only on that copy. The source database was never opened by SQLite, so no source WAL/SHM cleanup or checkpoint could occur. Every received database passed local SHA-256, integrity and row-count checks, and the complete expected path set was matched. The protocol went directly from SSH to private local files, never through tool/log output. Consistency is per database, not a global transaction across all 171 stores. The temporary SSH key was removed and absence verified.

- Manifest SHA-256: `db86ad68254ec40323f43eb0d298b2c9cbcab95237c0e29a2e15525f8a491440`.
- SHA256SUMS.txt SHA-256: `05e96c7712e8e4a245547bfda3f433aebdd96122b6fbf6cfe9348b5798a94acd`.
- Per-database hashes and snapshot times: the private `manifest.json` and `SHA256SUMS.txt` in the local backup folder.

## Hold and newly observed capacity fault

Vercel production remains `dpl_5w6JMpAvptww7SUS4h4vDciSxoBp`; automatic promotion is held. No app deployment or new service was created. The final public `/api/health` identifies production service `128a61e8-a333-4c93-aa77-550d4e923495` at `3aa2859` and returned HTTP 200. **Service health subsequently became degraded for `state_capacity` only**. At 09:51 IST on 23 Nov it had 909,905,920 free bytes / 19.42%, below the 20% reserve. Databases are open, the single scheduler is advancing, and there are no failed writers. This is disk growth, not an observed memory-cap failure.

No production-volume file was deleted to hide that fault. An explicit approval question is pending for retiring only the superseded 12 Nov full set; it must not be treated as authorized by the preview deletion instruction. All other production files and the newer full set remain untouched.

## Evidence

Raw resource/usage queries, safe flags, deletion allowlist, control-plane receipts, process/cgroup snapshots, key-removal proof, checksum verification and hold proof are under local `work/cost-stop-20261122/`. They are kept outside the tracked source when they contain private operational metadata. The [VM migration plan](../VM_MIGRATION_PLAN.md) is preparation only.
