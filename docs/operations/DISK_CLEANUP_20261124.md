# Approved disk recovery — 24 November 2026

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

## Cleanup status

Full local backup is verified. Cleanup has not yet been executed at this
commit. Its read-only plan must recheck references, both full-set signatures,
canonical report identities and latest-per-port reports. Exact pre-deletion
hashes are recorded in local rollback history before mutation. Newly pinned,
changed, unclassifiable or unproven duplicate files must remain.

Private operational evidence: `work/disk-cleanup-20261124/`. The later cleanup
receipt and final health check will be appended in a separate commit.
