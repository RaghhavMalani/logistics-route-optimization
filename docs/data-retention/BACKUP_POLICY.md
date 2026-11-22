# Backup policy — proposed, not active

The user’s 22 Nov policy is **two verified critical sets and one verified full
set on the production volume**. The existing implementation still makes full
sets and retains two. Do not run it under a different name and call that a
critical backup. No writer, retention job or compressed format has been enabled.

## Scope and cadence

| Set | Scope | When | Retain on volume |
| --- | --- | --- | ---: |
| Critical | Every whole CRITICAL database, including pre-import images, plus its manifest | Before every application production deploy, after exact-main CI is green | 2 verified sets |
| Full | All durable state, including critical non-database evidence, provider snapshots and pre-import images; exclude only the release-backup/staging root and SQLite-managed transient sidecars/ownership files | Weekly; proposed Sunday 02:00 UTC / 07:30 IST, plus a bootstrap or uncovered-dependency full when needed | 1 verified set |

No cron, worker, automation or new schedule has been created. Weekly fulls and
deployment critical sets must be compressed losslessly to fit this volume.
Formats need separate kind/version fields, restore tools and verification.
Never infer backup kind from a name or directory size.

The current proposal selects 171 critical databases. Main files, WAL allowance,
filesystem blocks and manifest allowance give a conservative selected-copy
estimate of **923,330,736 bytes**, requiring **1,384,996,104 free bytes** under
the 1.5× guard. Current free space is insufficient. A compressed critical set is
budgeted at 100 MB; the measured main-file gzip estimate is 70.62 MB, excluding
the effect of incorporating WAL and container overhead. Neither number is a
verified backup size.

Critical non-database files are not silently treated as refetchable. The
database-only deploy manifest records their exact dependency hashes and the
verified full set covering them. Newly referenced originals and changed
authoritative files require a covering full or a separately approved durable
archive before deploy. The bootstrap therefore includes a new full after the
approved cleanup. A manifest of missing dependencies does not constitute a
recoverable backup.

## Guards and verification

1. Verify the exact current main SHA has completed green full CI. Record the
   operator-tool revision separately. Any change to deployed application code
   needs its own exact-main qualification.
2. Resolve the exact selected scope. Unknown state fails closed as critical.
   Include `public_evidence_import/backups/**`; only the release-set root is
   excluded recursively. Include committed WAL through SQLite’s backup API.
3. Require free space of at least **1.5× the selected uncompressed copy estimate**.
   For a full, that is the full selected state. For a critical, that is the
   critical selected state. Compression does not weaken this guard.
4. Also budget peak staging, one or more SQLite copies, compressed output,
   verification scratch space and existing retained sets. Refuse a step whose
   peak or final reserve would fall below **20% actual free space**. Recheck
   actual mounted bytes before each step and immediately before deploy.
5. Back up each SQLite database with a WAL-aware, consistent backup operation.
   Verify `integrity_check`, schema/user versions, expected tables and row
   counts, file size and SHA-256. Keep the existing source-change consistency
   checks. Never replace a failed backup with a main-file-only copy.
6. Verify the compressed container by reading it back, checking every entry’s
   name, size and SHA-256 and testing restoration of its databases. Reject path
   escapes, links, missing entries, duplicate names and unexpected files.
7. Record kind, source deployment/image SHA, target release SHA, UTC snapshot
   times, tool/restore revisions, included/excluded paths, parent full,
   dependency hashes, integrity receipts, container bytes/hash and before/after
   capacity in rollback evidence. Private bytes stay on the volume. Return only
   metadata, never database contents or credentials, to logs or the repository.
8. Mark the set verified only after all checks pass. Before retiring any set,
   record its complete manifest and hashes in rollback history, verify its
   replacement and confirm every retained critical set still has all required
   non-database dependencies available. Stop if a dependency would be stranded.
9. Keep the newest two critical sets and newest full. An extra candidate is
   staging until verified. Remove only approved superseded sets. Preserve any
   unverified/unknown existing folder for investigation. Never apply the old
   global `KEEP=2` rule to mixed critical and full kinds.

## Bootstrap after explicit approval

These are proposed operations, not instructions already executed. Their exact
existing-file allowlist and conditions are in
[PROPOSED_CHANGES.md](PROPOSED_CHANGES.md).

1. Confirm production still serves `3aa2859`, promotion is held and the recorded
   rollback deployments remain eligible. Verify the retained 14 Nov full and
   record both original set manifests and hashes. Re-read capacity.
2. Under the approved one-full policy, retire only the superseded 12 Nov full
   (559.01 MB logical, 571.50 MB allocated). This is justified by the already
   newer verified 14 Nov set, not by an unverified prospective backup. No
   pathname is unique to the old set relative to both the retained full and
   current state. Explicit approval is still required.
3. Stream a compressed representation of the retained 14 Nov full while keeping
   the original intact. Its RAM-only estimate is 111.20 MB; reserve 128 MB and
   separately allow restore-verification scratch space. Verify identical entry
   hashes and SQLite integrity before retiring its uncompressed representation.
   Its logical state and restore capability remain available.
4. With room now available, take and verify the critical set and its compressed
   representation. Recompute pins from that WAL-inclusive snapshot and current
   pointers. This must precede any raw-data pruning or optional checkpoint.
5. Generate and verify daily aggregates, then apply only the approved subset of
   unreferenced three-day raw files and duplicate report files. New references
   reduce the allowlist. Checkpoints, if separately approved, use SQLite only
   after the owning database backup verifies. No VACUUM is proposed.
6. Take a new bootstrap full, including the critical non-database dependencies
   that have accumulated since 14 Nov. After all integrity/dependency checks
   pass, retire the previous compressed full under the one-full rule. This is
   retirement of the verified replacement artifact created in step 3, not an
   additional unlisted existing-state deletion. Clean only the newly created
   staging copies belonging to these operations after their verified archives
   are accepted.
7. Re-run the exact-main CI gate, selected-backup/dependency gate, peak/final
   reserve checks and service-health gate before resuming the weather release.
   Do not deploy merely because estimates fit. Upstream data freshness is
   reported separately and does not block service health.

After the proposed cleanup/repack, projected free space is 2.967 GB before new
critical sets. Two 100 MB critical budgets leave 2.767 GB. The selected full-copy
estimate is 1.634 GB and needs 2.452 GB free at that snapshot. A 224 MB new full
budget replacing the 128 MB retained-full budget would leave about 2.671 GB.
These are planning numbers. All peak checks and live guards must pass.

## Capacity limit and restore

The conservative projection still adds about 0.577 GB/week of irreplaceable
runtime history, or 0.708 GB/week including compressed retained sets. A weekly
full under the same 1.5× scope guard would not fit next week at that growth
rate. Alert and stop rather than skip the full or waive the guard. Lossless
history compaction or separately approved cold-history storage is further work.
An R2 backup copy alone does not shrink the live database.

Keep deployment rollback and state restore distinct. The current rollback IDs
remain the recorded Vercel and Railway targets. A service rollback does not
authorize discarding new operator actions by restoring older state. State
restoration requires its own incident decision, stopped application writers,
the selected full plus critical set and their exact manifest/restore tools.
Temporary SSH credentials must be registered, used and removed within one
guarded invocation, with removal verified. No private backup is copied off the
volume until the separate encrypted R2 proposal is approved.
