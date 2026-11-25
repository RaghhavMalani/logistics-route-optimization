# Production data retention — proposal for approval

22 November 2026 proposal. **Update, 25 November:** the user subsequently
authorized the exact old-full-set, unreferenced three-day raw-file and duplicate
report CSV subset after a verified full local copy. That limited cleanup is
complete; see the [execution receipt](operations/DISK_CLEANUP_20261124.md).
All other retention changes remain proposals. Production remains `3aa2859`,
the staged application remains held, and no volume upgrade, checkpoint,
VACUUM, backup repack, R2 upload or deployment was performed.

## Inventory and classification

The [growth report](data-retention/GROWTH.md) records the read-only measurement
and the missing 16 Nov baseline. Every one of the 417 physical SQLite files is
listed in [DATABASE_GROWTH.csv](data-retention/DATABASE_GROWTH.csv), with its
class, proposed owner, retention and size. This includes 174 live databases,
three pre-import database copies and 240 copies in release backup sets.
All 1,138 directories have the same fields in
[DIRECTORY_GROWTH.csv](data-retention/DIRECTORY_GROWTH.csv).

Owners below are maintenance roles, not newly assigned people. A mixed parent
directory is CRITICAL. Its explicitly classified children may have different
rules. Unknown or newly introduced files default to CRITICAL even when placed
inside a directory normally used for caches. Never recursively prune a mixed
parent directory.

**CRITICAL** means authoritative or irreplaceable state: users, sessions,
handoffs, advisories, approvals, outcomes, declarations, cost assumptions,
ledgers, audits, frozen cohorts, original evidence and historical forecasts
needed to reproduce a claim. A database containing any such table is backed up
whole. A filename containing `public`, `demo`, `weather` or `cache` does not
make its audit tables disposable.

**RE-DERIVABLE** means a proven provider cache, generated view, duplicate report
or scheduler working state. Historical forecasts and publisher originals cannot
necessarily be refetched byte for byte. An original referenced by a decision,
prediction, audit, frozen corpus, current pointer or qualified seed is promoted
to CRITICAL and retained. Unclassified or malformed originals are retained.

| Database or directory family | Class | Proposed owner | Proposed retention |
| --- | --- | --- | --- |
| `identity.db` | CRITICAL | Identity maintainer | Preserve accounts and sessions. No new deletion policy. |
| `demo/sessions.sqlite3`, `demo/terminal/**` | CRITICAL | Workflow maintainer | Preserve role sessions, scenarios, handoffs, advisories, ledger and camera records, audit trails and outcomes. No expiry-based purge proposed. |
| `portwatch_ledger.db`, `portwatch_advisories.db`, `intelligence.db`, `cost_assumptions.jsonl` | CRITICAL | Decision/evidence maintainer | Indefinite canonical history. |
| `public_weather_forecasts.sqlite3` | CRITICAL | Weather evidence maintainer | Preserve forecasts, prediction origins, annotations, outcomes and ledger audits. No row pruning proposed. |
| `public_port_pilot/public_ports.db` | CRITICAL | Public-port evidence maintainer | Preserve cases, frozen ETAs, cohort assignments, checks, parses, collection records and benchmarks. No row pruning proposed. |
| `public_port_pilot/evidence/**`, `case_audits/**` and other non-report pilot state | CRITICAL | Public-port evidence maintainer | Indefinite original PDFs, hashes, reviews and audit chains. |
| `public_evidence_import/**`, including its `backups/**` databases | CRITICAL | Research/evidence maintainer | Preserve import receipts, conflicts, quarantine and pre-import images. The old full-backup walker omitted the pre-import images; the new selector must include them. |
| Pinned or unclassified `current_environment/archive/**` | CRITICAL | Weather/source evidence maintainer | Indefinite while referenced or unclassified. Includes 24 already-empty JSON files, which are missing-original evidence and save zero bytes. |
| `current_environment/outcomes/**`, `shared_feedback/**`, `operational_notices/**`, `shipping_intelligence/**` | CRITICAL | Source/evidence maintainer | Preserve original evidence and immutable source revisions. No deletion proposed. |
| Unpinned surface, marine and hazard archive envelopes and originals | RE-DERIVABLE | Weather/source maintainer | Three days of raw operational history, daily aggregates for 365 days. Pin references before applying age retention. |
| Latest `current_environment/*.json` pointers | RE-DERIVABLE | Weather/source maintainer | Keep every latest port/provider pointer even when stale. Never remove the latest pointer merely because it is old. |
| `source-snapshots.sqlite3`, `live/source-snapshots.sqlite3` | RE-DERIVABLE | Ingestion maintainer | Latest successful payload per product/scope plus three days of unpinned raw attempts. Daily aggregates for 365 days. No SQL row deletion is proposed in the first cleanup. |
| `live/freshness.sqlite3` | RE-DERIVABLE | Freshness maintainer | Keep active breaker state and seven days of detailed attempts. Keep successful IMF publication-lag receipts for the existing 90-day history window. Daily aggregates for 365 days. Do not move or remove the active database. |
| Future `live/bigquery-budget.sqlite3` | CRITICAL | Ingestion cost-control maintainer | Preserve spending/cap history. It is not a disposable cache. Not currently present. |
| `public_port_pilot/collection_runs/**`, `export-*.json` | RE-DERIVABLE | Public-port collection maintainer | Three days of duplicate report files plus daily aggregates for 365 days. Canonical collection rows, cases and evidence remain untouched. |
| `public_weather_feedback.json` | RE-DERIVABLE | Weather maintainer | Keep latest generated report. No removal in the first cleanup. |
| Observed generated `live/data/**` and `live/outputs/**`, including the qualified public seed | RE-DERIVABLE | Data/model maintainer | Keep active and rollback release inputs, the latest outputs and the qualified seed. No removal proposed. New or unproven paths fail closed as CRITICAL. |
| Ownership files and source lock directories | RE-DERIVABLE, or CRITICAL if unclassified | Freshness maintainer | Keep while owned. No live lock removal proposed. |
| `-wal`, `-shm`, `-journal` files | Parent database class | Parent database owner | Part of the database state. Never unlink manually. A verified WAL-inclusive backup must precede an approved SQLite-managed checkpoint. |
| `.release-backups/**` | CRITICAL backup bundles | Release operator | Two verified critical sets and one verified full set. Prune whole superseded bundles only after verification and explicit approval. |

## Reference protection

The read-only reference audit scanned canonical JSON-bearing database columns,
current pointers, existing workflow/import/case-audit files and the qualified
seed manifest `d00aa539dbbe96fb18777b24fb0c65e48fa59602d918969f56aeb5c6f9cb1587`.
It conservatively scanned complete hashes in existing WAL bytes without opening
a writable connection. It currently protects 13,744 archive files, 232.50 MB.

This is a proposal-time index, not a transactional deletion authority. Before
any approved pruning, recompute the reference graph from a freshly verified,
WAL-inclusive critical backup and the current latest pointers. Revalidate the
approved file list and hashes. New pins may reduce that list. New files or an
expanded list require approval again. Preserve unknown/empty originals.

Daily aggregates must retain provider, port/product/scope, UTC day, checked and
issue-time basis, units, counts, coverage, success/failure/429/fallback counts,
and references to retained originals. Forecast aggregates remain labelled
forecasts. They must not become observations or replace frozen test inputs,
individual audit events or the evidence behind an evaluated result.

## Deploy-backup scope

The proposed database-only deployment set has **171 CRITICAL databases**:
168 current canonical/workflow stores plus three pre-import images.
Their measured main files total 889,106,432 bytes. Existing related WAL files
add a conservative 32,475,312 bytes before block/manifest allowance. SQLite
backup must incorporate committed WAL; copying only the main file is invalid.
The current main files compress to about 70.62 MB at gzip level 1. This is an
in-memory size estimate, not a verified backup.

The manifest must list every included database, source identity, schema/user
version, logical integrity result, bytes and SHA-256, the exact excluded paths
and classes, and the verified parent full set. It must also record critical
non-database dependencies, including the assumptions journal and pinned
originals. A database-only set does not independently back up those files.
If changed critical non-database material is not covered by a verified full set
or an explicitly approved durable archive, a fresh full set is required before
deploying. Do not call an incomplete database-only set a full-state backup.

The detailed backup schedule, guards and bootstrap order are recorded in
[BACKUP_POLICY.md](data-retention/BACKUP_POLICY.md). They remain a proposal until
approved. The currently deployed backup implementation is unchanged.

## Review package

- [Proposed changes, savings and weekly growth](data-retention/PROPOSED_CHANGES.md).
- [Exact existing-file action allowlist](data-retention/PROPOSED_ACTIONS.csv).
- [Encrypted R2 copies and costs](data-retention/R2_PROPOSAL.md).

The allowlist contains only proposal-time candidates. Approval, live capacity
checks, a verified backup, current reference closure and replacement verification
are prerequisites for their respective actions. No production mutation has been
performed. The 16 Nov comparison remains unavailable because no such manifest
was found.
