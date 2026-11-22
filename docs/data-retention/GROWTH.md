# Production storage growth â€” 22 November 2026

Read-only proposal evidence. No production files were deleted, pruned, checkpointed, vacuumed, backed up or copied off the volume. Only metadata, schemas, counts and reference hashes were returned. Production remains `3aa2859`; the staged application remains held.

Snapshot: 2026-11-22T17:49:20.77871+05:30. Free: 1,013,456,896 bytes (21.63%). Total: 4,685,873,152 bytes.
14 Nov baseline: verified set `20261114-170743-ui-3aa28590`, manifest completed 2026-11-14T17:08:36.208369+05:30. Interval: 8.028294 days.

**16 Nov baseline unavailable.** The complete production walk found only 12 Nov and 14 Nov full release sets. The searched local backup receipts also contain no 16 Nov manifest. No 16 Nov values or daily history have been invented. Rates below are endpoint differences divided by elapsed days, not measurements of each intervening day.

MB means decimal MB. Allocated bytes and logical lengths differ. Full SQLite backups absorb committed WAL into the copied main file; current main-file statistics use immutable reads that exclude live WAL. WAL/SHM growth since 14 Nov cannot be inferred because old manifests intentionally omit them. Historical pre-import copies were also excluded by the old backup walker.

## Directories

| Directory | Now MB | 14 Nov comparable MB | Now comparable MB | Comparable change MB | Average MB/day |
| --- | ---: | ---: | ---: | ---: | ---: |
| `.release-backups/` | 1,448.10 | 1,448.10 | 1,448.10 | 0.00 | 0.00 |
| `current_environment/` | 794.87 | 273.59 | 794.87 | 521.28 | 64.93 |
| `public_port_pilot/` | 387.16 | 211.01 | 387.16 | 176.16 | 21.94 |
| `live/` | 105.68 | 92.85 | 105.68 | 12.84 | 1.60 |
| `demo/` | 54.93 | 17.55 | 17.80 | 0.25 | 0.03 |
| `public_evidence_import/` | 60.35 | 6.28 | 6.28 | 0.00 | 0.00 |
| Root files | 716.76 | 285.62 | 716.76 | 431.14 | 53.70 |

The 54.08 MB of `public_evidence_import/backups/` are pre-import historical SQLite copies, not new growth. They were omitted by the old full-backup walker because it excluded every directory named `backups`. The replacement policy must include these critical pre-images and exclude only its own release-set root.

## Database growth

| Database | 14 Nov MB | Now main MB | Change MB | Average MB/day | WAL MB now |
| --- | ---: | ---: | ---: | ---: | ---: |
| `public_weather_forecasts.sqlite3` | 204.51 | 607.37 | 402.86 | 50.18 | 0.00 |
| `portwatch_ledger.db` | 52.47 | 80.71 | 28.24 | 3.52 | 0.00 |
| `public_port_pilot/public_ports.db` | 67.57 | 129.22 | 61.65 | 7.68 | 0.00 |
| `live/source-snapshots.sqlite3` | 3.63 | 13.30 | 9.67 | 1.21 | 0.00 |
| `live/freshness.sqlite3` | 1.15 | 3.04 | 1.89 | 0.24 | 0.00 |
| `demo/sessions.sqlite3` | 1.56 | 1.56 | 0.00 | 0.00 | 0.00 |

There are 174 live databases, 3 historical pre-import databases, and 240 database copies inside the two full sets: 417 SQLite files in total. The complete per-database table is [DATABASE_GROWTH.csv](DATABASE_GROWTH.csv); every directory is listed in [DIRECTORY_GROWTH.csv](DIRECTORY_GROWTH.csv).

Current WAL: 32,475,312 logical bytes across 142 files, 46 nonempty; SHM: 4,653,056 bytes. Every nonempty WAL belongs to a demo ledger or advisory database. Historical WAL sizes are unknown, so their growth rate is unavailable.
Freelist pages across live databases: 2,961,408 bytes. The three large databases have zero freelist pages. This is not a promise that VACUUM can reclaim every partly empty page.

## Observed causes and boundaries

- `current_environment._save_snapshot` archives a new JSON envelope whose identity includes the check timestamp, including repeated unchanged forecast values. Raw response hashes prevent byte-identical originals from being written twice, but changed transport metadata and GDACS feed responses still create new originals. There is no archive TTL.
- `WeatherFeedback.record_frame` appends distinct forecast-origin predictions and audit entries. The 607 MB weather store contains 140,102 forecasts, 141,575 audit entries, 10,997 annotations and 975 outcome-evidence rows. These are not disposable cache rows.
- `public_collection.collect_port` stores a report body in `collections`, a pretty JSON collection-run file, and cumulative daily exports. The `collections` object alone uses 125.90 MB of the 129.22 MB public-port database. Frozen cases, cohort assignments, checks and original evidence must survive any report deduplication.
- `FreshnessJournal.save` already retains seven days of ordinary attempts and longer successful IMF publication-lag history. It is an active scheduler journal, not a finished trial journal. No standalone finished trial database was found on production.
- The two release sets occupy 1,448.10 MB logically (1,480.31 MB allocated). Their sizes are unchanged from the 14 Nov retained sets. The intermediate inventory contained a third set; the recorded prune receipt removed `20261112-064143-pr14-9b31f635` on 14 Nov. The comparison uses that receipt's two kept sets, not the intermediate three-set stock.
- Twenty-four zero-byte archive JSON files predate this audit. All 24 were already zero bytes in the 14 Nov manifest; their modification times are 11 Nov. Preserve them and their evidence of missing originals. They offer no space saving.

Sources: `src/portwatch_os/intelligence/current_environment.py`, `src/portwatch_os/learning/weather_feedback.py`, `src/portwatch_os/intelligence/public_collection.py`, `src/portwatch_os/freshness/journal.py`, `scripts/production_volume.py`. Production source is `3aa2859`; the weather branch also fixes marine refresh cadence but its future space benefit is not counted as a measured saving.

## Daily archive retention footprint

These are retained files grouped by recorded fetch date (envelopes) and filesystem modification date (immutable raw originals), in IST. They are not daily database-size snapshots, provider issue times or a reconstruction of deleted files. 14 Nov includes hours before the baseline; 22 Nov is partial. The exact daily growth of databases, WAL files and backup stocks cannot be recovered from the available two endpoints.

| IST date | Envelope files | Envelope MB | Raw-original files | Raw-original MB |
| --- | ---: | ---: | ---: | ---: |
| 2026-11-14 | 645 | 21.38 | 644 | 47.39 |
| 2026-11-15 | 583 | 18.67 | 580 | 45.20 |
| 2026-11-16 | 668 | 21.75 | 668 | 44.22 |
| 2026-11-17 | 630 | 20.18 | 630 | 43.58 |
| 2026-11-18 | 474 | 14.14 | 472 | 42.34 |
| 2026-11-19 | 732 | 23.89 | 726 | 42.66 |
| 2026-11-20 | 714 | 22.97 | 713 | 40.42 |
| 2026-11-21 | 716 | 22.67 | 712 | 38.65 |
| 2026-11-22 | 520 | 16.29 | 519 | 27.32 |

## Read-only verification

The inspection opened SQLite with `mode=ro&immutable=1` and `query_only`. A local live-WAL fixture proved that the file set and hashes stayed identical. No record bodies or database bytes were exported. Each guarded SSH invocation removed its temporary account key and confirmed absence. No service restart, provider refresh, deployment, billing or volume-size change occurred.

Raw receipts are in `work/data-retention-20261122/` in the local workspace, including `production-inventory.json`, `evidence-references.json`, and key-removal receipts.
