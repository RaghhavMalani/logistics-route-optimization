# Proposed production changes — approval required

**Update, 25 November 2026:** the user approved only the old-full-set retirement, unreferenced three-day raw files and duplicate-report rows after a verified full local copy. That subset has been applied with fresh reference checks; 168 unsafe/unproven candidates were retained. See the [execution receipt](../operations/DISK_CLEANUP_20261124.md). Repacking, checkpoints and every other proposed change remain unexecuted. The complete original existing-file list is [PROPOSED_ACTIONS.csv](PROPOSED_ACTIONS.csv), preserved unchanged. It contains 16,118 paths proposed for retirement/replacement/pruning, plus 46 WAL paths listed solely for optional SQLite-managed checkpoints. It is an allowlist, not a recursive-delete instruction.

## Immediate actions and measured sizes

| Action | Existing files | Existing logical MB | Expected saving / bound |
| --- | ---: | ---: | --- |
| Retire full set `20261112-133446-cargo-1154c2ea` | 5,568 | 559.01 | 559.01 MB logical / 571.50 MB allocated; newer full must verify first |
| Repack retained full `20261114-170743-ui-3aa28590` | 8,649 | 889.09 | Measured gzip estimate 111.20 MB; reserve 128 MB. About 761.09 MB logical net saving at that budget |
| Prune unreferenced raw envelope JSON older than 3 days | 652 | 59.36 | 59.36 MB logical, conditional on fresh reference closure |
| Prune unreferenced raw originals older than 3 days | 646 | 338.22 | 338.22 MB logical, conditional on no retained envelope or critical pin |
| Prune duplicate collection-run and daily-export files older than 3 days | 603 | 199.65 | 199.65 MB logical; canonical DB rows, latest per port and evidence retained |
| Optional SQLite-managed TRUNCATE checkpoint after DB backup | 46 | 32.48 | 0–32.48 MB logical upper bound; DB files may grow as WAL pages merge, so not counted as guaranteed saving |

**VACUUM: none proposed for the first cleanup. SQL row deletion: none.** Live DB freelists total only 2.96 MB and the three large stores have no free pages. No standalone finished trial journal was found on production: moving such journals saves zero bytes today. `live/freshness.sqlite3` is active and stays in place.

The read-only compression probe discarded its output in RAM. Its numbers are estimates, not new backups or restore verification. Compression is lossless repacking of backup representations; it is not permission to remove database rows. The 12 Nov set has no pathname absent from both the retained 14 Nov set and current state. Different historical contents still exist by design; retirement requires explicit approval under the new retention policy.

## Conditions in the allowlist

- **A1:** Explicit approval; verify the 14 Nov full set, its restore program and all hashes, and record the old set’s complete manifest/signature in rollback history before retiring it. The already-recorded signature is `d9c0d133731827dcdbc85f0066e171b9701d94de77b354d2684938722c0e2449`. No other existing full set is an A1 candidate.
- **A2:** Explicit approval; create a compressed representation of the 14 Nov set without changing its source files. Verify every extracted file hash and SQLite integrity, preserve the manifest and restore tool, and record the new container hash/size. Only then retire the uncompressed representation. The original set signature is `c5d3cca9db8e6e72beade0e9b14723269d84ac5ddc0b4296659ddef258076977`. Keep its state available throughout. Abort and retain the original if the replacement exceeds its budget or verification fails.
- **A3:** Explicit approval; take a verified WAL-inclusive critical backup first; recompute all references, include corpus/seed/current-pointer pins and transitively required originals; verify daily aggregates; record each current file hash before mutation and recheck identity. New pins only reduce the allowlist. Preserve the 24 already-empty JSON files. Never use age alone for a referenced historical forecast.
- **A4:** Explicit approval; keep canonical `collections`, cases, cohorts, checks, audits and original PDFs unchanged; verify daily aggregate counts and retain the latest report per port even when old. Record each file hash before mutation.
- **A5:** Separate optional approval; verify the owning database backup first, wait for an idle/busy-safe window, use SQLite’s checkpoint API and inspect its result. Busy checkpoints are skipped, not forced. Never unlink a WAL, SHM or journal by hand. No checkpoint savings are needed for the release-space calculation.

Cutoff at the inventory snapshot: `2026-11-19T17:49:20.778710+05:30`. Three days covers a 48-hour trial plus a day of operational buffer. Seven-day health metrics and longer IMF publication-lag evidence remain in the active journal. A seven-day raw-file alternative would save about 357.58 MB instead of 597.23 MB; it is not included in the proposed allowlist.

Daily aggregate output must be generated and verified before any raw removal. Aggregates preserve source/port/day, forecast units and issue/check basis, coverage, counts and error/429/fallback totals. Referenced raw evidence, frozen test inputs and audit events remain exact originals. New aggregate/backup staging files are separate newly created outputs. Their cleanup is limited to those generated staging paths after verification; no extra existing production paths are covered.

## Capacity projection

All numbers are estimates at the measured snapshot. Re-read live capacity and redo the guards before each approved operation. No checkpoint or speculative VACUUM saving is credited.

| Quantity | Bytes |
| --- | ---: |
| Current available | 1,013,456,896 |
| Projected free after approved file cleanup and full-set repack budget | 2,967,232,512 |
| Critical selected-copy estimate, including WAL and block/manifest allowance | 923,330,736 |
| Required free under 1.5× critical guard | 1,384,996,104 |
| Post-cleanup full selected-copy estimate, including pre-import images | 1,634,375,856 |
| Required free under 1.5× full guard | 2,451,563,784 |
| Projected free after two 100 MB compressed critical sets | 2,767,232,512 |

The repack/backup sequence must also budget transient uncompressed SQLite copies and compressed output while retaining existing verified sets. A final-space estimate is not a peak-space check. The full bootstrap order is in [BACKUP_POLICY.md](BACKUP_POLICY.md).

## Weekly growth after the proposed retention changes

This is a conservative projection, not an after-measurement. It uses 14 Nov–22 Nov endpoint averages. It assumes the three-day unpinned raw window and generated-report retention have reached steady size. No benefit from unreleased marine cadence changes, future SQL payload deduplication, or R2 is assumed.

| Retained component | Projected additional MB/week |
| --- | ---: |
| Canonical critical databases | 429.80 |
| Pinned forecast/source originals | 131.93 |
| Other critical files | 15.54 |
| Growth of two compressed critical sets | 68.28 |
| Growth of one compressed full set | 62.20 |
| Total local volume growth | **707.75** |

Runtime critical history alone still grows about 577.28 MB/week. The proposed cleanup is sufficient for the initial guarded backup/release at the measured sizes; it does not make a 5 GB volume sustainable indefinitely. Under this constant-growth scenario, next week’s full backup would fail the 1.5× guard. It must stop and report, not waive the guard.

Longer-term work must reduce retained-history storage without losing records: lossless content-addressed storage/compression or an approved cold-history archive with tested as-of retrieval and restore. For scale, the 607.72 MB weather DB compressed to 33.81 MB in RAM, and the 129.37 MB port DB to 19.30 MB. Those are archive estimates, not possible VACUUM savings. Changing runtime representation needs a separate reviewed migration, backwards-compatible readers, unchanged research/as-of tests, CI and an explicit rollback plan; no such migration is in this first cleanup. R2 backup copies alone do not reduce the size of the live ledgers.

## SQLite maintenance boundary

SQLite checkpoints can be held back by readers, and VACUUM may need up to twice the database size in extra free space. Any later VACUUM requires a verified backup of that database, a maintenance window, sufficient peak space and evidence that actual free pages justify the work. It is not part of this approval list. See [SQLite WAL](https://www.sqlite.org/wal.html) and [SQLite VACUUM](https://www.sqlite.org/lang_vacuum.html).
