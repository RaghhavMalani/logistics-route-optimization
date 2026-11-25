# Guide evidence and release boundary

Guide branch: `docs/user-guide`. Application reference: `3aa285903d795d785b562d44502b6f72d5bf6f8d`, the frozen panel build.

All application screenshots are captured at 1440 × 900 from `http://127.0.0.1:4264`, backed only by `http://127.0.0.1:9299/api`. Browser requests to other HTTP origins are blocked. The panel runtime also blocks non-loopback provider requests. The working data is a local copy of the verified backup; neither production nor the backup archive is modified.

Numbered annotation pins are capture-only DOM overlays. They do not replace, recolour or alter application values, labels or controls. Each figure has its own numbered key in the guide. Captures retain the replay, simulation, stale and unavailable labels.

The build contains the shorter audited Company and Port confirmations, Story mode, command palette, theatre twin, cargo shadow analysis and the service/data health split. The held weather release's `Checked … · issued ~…` wording is explained as unreleased terminology, not presented as part of this build.

## Committed sources

- `docs/UI_NUMBERS.md`: pressure and exposure scales, word bands, history rules.
- `docs/DATA_AUDIT.md`, `docs/DATA_SOURCES.md`: observed/modelled distinctions and provider provenance.
- `docs/DECISION_BENCHMARK.md`, `docs/DECISION_POLICY_GATE.md`, `docs/ROBUST_DECISIONS.md`: benchmark scope, robust incumbent and promotion constraints.
- `docs/paper/METHODS.md`, `docs/paper/RESULTS.md`, `docs/paper/THREATS.md`: synthetic cargo-cost research and limitations.
- `india-portwatch-terminal/src/data/model-status.json`: exact Research evaluation status labels.
- `india-portwatch-terminal/src/data/paper-findings.v1.json`: Research extracts and their paper source SHA.
- `india-portwatch-terminal/src/components/app/navigation.ts`, `src/routes/`, and the corresponding `src/components/` files: control names and click behaviour.
- `india-portwatch-terminal/qa/panel-smoke.mjs`: the audited Company → Port → Vessel → outcome path.

## Verification

Capture inventory, local runtime receipt, browser errors and source hashes are generated beside the screenshots. Private session tokens, database contents and raw backup manifests are excluded. PDF rendering and text/link checks are recorded when the guide is exported.
