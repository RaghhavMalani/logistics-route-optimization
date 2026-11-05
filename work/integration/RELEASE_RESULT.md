# Production release rolled back

The production browser and API checks passed at normal merge commit `d623b901890ddf5c9c75c0ecaadcd58bad1ca14f`, merged through PR #10. The merge-commit GitHub browser suite subsequently failed two active Research tests. Both services were rolled back immediately under the user's any-failed-check rule.

Vercel is restored to `dpl_7M6Jy4gZetTzM28ppd4AmbcS2s3a`. Railway rolled back the recorded deployment `734e4a9f-4a18-452b-81e3-4d74e8da3f24` as new deployment `923268ac-7170-44f3-9f03-9dfa79411418`. Its image digest exactly matches the recorded original, `sha256:bdc94a60379ef2ead4bfbd678eff865c6dc20d1da12bbfb61a84d71fb4148155`. Both restored health endpoints return `ok`. The merge commit remains in Git history.

| Resource | Attempted release identity |
| --- | --- |
| Terminal | `https://india-portwatch.vercel.app` |
| Production API | `https://india-portwatch-api.up.railway.app` |
| Vercel production deployment | `dpl_C6XxoRo2b53GgsSDqGyVqS7N44QT` |
| Railway production deployment | `f03d6d57-c8d3-4c66-b438-79bf0908c270` |
| Application SHA on both services | `d623b901890ddf5c9c75c0ecaadcd58bad1ca14f` |
| Fallback preview | `https://india-portwatch-58inua1ac-flash2404s-projects.vercel.app` |
| Fallback backend | Isolated feature API, retained at `2e43af315d75faa5d138830b274dc6406ef4df1c` |

Both 1366×768 and 1280×720 passed the connected production panel smoke, including Tour WebGL, Reachable login, S10, Company approval, Port review and issue, Vessel acknowledgement and acceptance, Port outcome, Company completion, National Command, Research benchmark and direct demo entries. Both reports contain an empty error array.

Foreground twin verification sampled modelled time from +04:00 through +24:00 at ×60 in both panes. Both panes updated their metric values. Every sampled document was visible and focused. The browser recorded zero errors. The trimmed recording is `production-twin/twin-comparison-20s.mp4` at 1366×768 and 20 seconds.

The state-write condition applied. The audit is `STATE_AUDIT.md`. The authorized backup contains 26 SQLite databases and 1,163 files entirely on the production volume. The temporary key was removed and its absence confirmed. The full metadata inventory and exact state restore command are in `../ROLLBACK.md`.

Automatic Vercel production alias assignment was held for the cutover and restored to its original enabled setting after production verification. Vercel rollback subsequently disabled it as a rollback safeguard. It is currently disabled. Production Railway was deployed from a clean archive of the actual merge commit. The immutable preview still reaches its isolated service.

The 15 exact quarantined cases, their owners and restoration conditions are in `../QUARANTINED_TESTS.md`. Application CI at `2e43af3` passed. The final merge-commit CI is red at https://github.com/RaghhavMalani/logistics-route-optimization/actions/runs/42004439655. Six jobs passed and browser shard 2 failed these two additional active cases in `desktop-1920`.

- `qa/tests/shared-feedback.spec.ts:507` — earlier as-of views hide later outcomes and confirmation while keeping exact pending reasons.
- `qa/tests/shared-feedback.spec.ts:539` — invalid as-of and corrupt originals remain actionable without a misleading download.

The cases remain active and require a fix. The 15-case quarantine was not expanded. Release-only Railway settings were returned to their original effective defaults with deploys suppressed. The state backup remains on the production volume for recovery. Present the verified isolated preview until another production release is authorized.
