# Approved disk recovery — 24–25 November 2026

Scope: step 1 only, then STOP. Production stays at `3aa2859`, deployment
`18d755a3-c18b-4d94-8d03-878eaaf6f197`. No deployment or new Railway service.
The prior retention document was a proposal. The user now authorizes only its
12 Nov full-set retirement, unreferenced three-day envelopes/originals and
duplicate reports, after a verified full local copy. No repack, checkpoint,
VACUUM, SQL row deletion or other production-file pruning is authorized.

## Full local backup verified before cleanup

User-requested folder (date deliberately retained):
`D:/LogisticOptimization-_Capstone_168/backups/2026-11-23-full/`.

The archive contains 37,008 files and 1,144 directories: 38,152 paths,
3,846,583,719 logical file bytes. Hidden directories, both existing full backup
sets and SQLite sidecars are included. There are no excluded scopes, vanished
files or final existing paths missing from the archive. Every member SHA-256
was verified locally, along with the archive hash. All 417 copied SQLite
databases passed local integrity checks with committed WAL content included.
The live-volume consistency basis is stable per-file and main/sidecar groups,
not one global transaction across every database. Original state files were
never opened by SQLite and no source volume file was written or deleted.

| Artifact | Size / SHA-256 |
| --- | --- |
| `volume.tar.gz` | 448,538,266 bytes |
| Archive SHA-256 | `e05eca5a313c31734468ab3c738aafdd7e25cd6be8d6806c75f792a6df46fdc6` |
| Manifest SHA-256 | `a3d0e22ae937f69d27834d8e4c6f78f04807ae5e61a060a18079cd2185bfe6af` |

`FILE_SHA256SUMS.txt` records all regular member hashes; `SHA256SUMS.txt`
records the archive, manifest and member-list hashes. `VERIFIED.json` records
local verification. The backup folder is owner/SYSTEM restricted, ignored by
Git, and never committed. The temporary SSH key was registered, used and
removed in one guarded operation; absence was verified.

Initial public health had 728,104,960 free bytes (15.54%), with degradation
only for capacity. Databases were open, scheduler running with one owner and
no failed writers. The copy itself used separate ephemeral `/tmp` scratch;
source free space was 727,732,224 bytes at stream start and 727,674,880 at its
end. The slight drift occurred while ordinary production writers continued.

## Approved cleanup completed

The full local copy verified before any deletion. Every deleted path, size,
hash and group was subsequently compared with both the immutable approved CSV
and the verified full-volume manifest. All 7,301 deleted files are within
the authorized subset and are recoverable from the local archive. No other
existing production file was deleted. Empty directories inside the exact
retired backup set were removed after its approved files.

| Approved group | Deleted files | Logical bytes |
| --- | ---: | ---: |
| Retire only `20261112-133446-cargo-1154c2ea` | 5,568 | 559,011,850 |
| Unreferenced envelopes older than three days | 569 | 51,354,604 |
| Unreferenced raw originals older than three days | 564 | 293,122,254 |
| Proven duplicate reports older than three days | 600 | 199,594,860 |
| Total | **7,301** | **1,103,083,568** |

Retained: all 165 candidates with current direct/transitive references and
three reports without sufficient canonical duplicate proof. The latest
per-port reports, all canonical records, every runtime database and sidecar,
and the 14 Nov full set remain. Its 8,649 file hashes and original signature
`c5d3cca9db8e6e72beade0e9b14723269d84ac5ddc0b4296659ddef258076977`
were reverified after cleanup. It was not repacked.

An initial apply stopped before mutation when weather reference stores
changed during its audit. The superseded full-set retirement was then
isolated from runtime-file pruning. Runtime reference checks refresh changed
weather stores using new WAL-inclusive copies, union new pins without
forgetting old ones, recompute transitive references and still require stable
store fingerprints before deletion. Global hazard envelopes legitimately
have a null port code; their format is now distinguished from unknown
portless weather formats, which remain protected. A Windows/LF serialization
mismatch in a retirement receipt also stopped a read-only preflight and was
corrected before the successful runtime pass. No failed preflight deleted
production files.

Pre-deletion file lists/hashes and backup provenance are recorded separately
for `retire/` and `runtime-final/` under the private evidence directory.
Production gained small verified daily summaries and deletion journals under
`/app/state/retention-aggregates/`; the successful operations were
`20261124-approved-disk-` prefixed. Successful-envelope aggregates do not
invent error/429/fallback counts; their full attempt history remains in the
active freshness database. No SQL row deletion, checkpoint, VACUUM or
production backup repack was performed.

## Final health and STOP

| Check | Result |
| --- | --- |
| Initial public health | 728,104,960 bytes free, 15.54%; capacity-only degradation |
| Immediately after old-set retirement | 1,296,719,872 bytes free |
| Immediately after runtime pruning | 1,841,164,288 bytes free, approximately 39.29% |
| Fresh final check, 25 Nov 10:54 IST | **1,714,081,792 bytes free, 36.58%; service `ok`** |
| Runtime database integrity | **177/177 passed**, on fresh stable main/WAL/journal copies in separate `/tmp` storage |
| Retained full backup | All 8,649 file hashes and original signature verified |
| Deleted paths | All approved deleted paths confirmed absent |
| Durable stores / writers | Stores open; zero failed writers |
| Scheduler | Running, one owner, tick count advanced between final health checks, no journal error |
| Production | `3aa285903d795d785b562d44502b6f72d5bf6f8d`, same deployment `18d755a3-c18b-4d94-8d03-878eaaf6f197` |
| Railway inventory | Only protected `api` service; no new service created |
| Temporary SSH keys | All recorded task keys confirmed absent from Railway |
| Local archive | Archive, manifest and member-list checksums independently reverified |
| Local safety fixtures | Five cleanup-boundary fixtures passed; full-export fixture includes committed WAL and hidden backups, with source hashes unchanged |

The difference between immediate post-cleanup and final free space reflects
continued ordinary production writes; no second production deletion or new
application deployment was used to conceal growth. The memory diet, growth
code changes and cost comparison have **not started**. The weather release
remains held.
**STOP at step 1.**

Private operational evidence: `work/disk-cleanup-20261124/`, including
`DELETION_SCOPE_VERIFIED.json`, `final-database-check.json`, `FINAL_HEALTH.json`,
`FINAL_PLATFORM.json`, both successful phase receipts, rollback file lists and
key-removal proofs. Backup payloads and private operational metadata are not
committed. This document contains only the operational summary.
