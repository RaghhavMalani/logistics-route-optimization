# PortWatch X production rollback

Recorded 2026-11-04 10:14:16 +05:30 from Vercel inspect, Railway deployment list, and the GitHub main ref.

| Resource | Verified before release |
| --- | --- |
| Production domain | https://india-portwatch.vercel.app |
| Production Vercel deployment | dpl_A1h2oea2ujsFCgL5BCx3hYvjYyYQ (READY) |
| Immutable Vercel URL | https://india-portwatch-luie54ubf-flash2404s-projects.vercel.app |
| Production Railway service | 128a61e8-a333-4c93-aa77-550d4e923495 in environment 7a940de4-9c13-411e-ad59-eb30ee42a9d4 |
| Production Railway deployment | 734e4a9f-4a18-452b-81e3-4d74e8da3f24 (SUCCESS) |
| GitHub main | f876bcccaa52f38cd951631a0b397c35200d4d90 |
| Running local fallback | http://127.0.0.1:4264/login at 33f27ecf3be54c2054b7e035fea5b054266980a3 |

## Restore production

Run from the linked project or with the explicit team scope:

```
vercel rollback dpl_A1h2oea2ujsFCgL5BCx3hYvjYyYQ --scope flash2404s-projects
```

In the dashboard, open india-portwatch, then Deployments, select the deployment above and choose **Instant Rollback**. Confirm that inspecting the production domain reports the original deployment ID and that its login and API health respond. Leave the Git merge commit in place. A later Git reversal is a new commit using git revert -m 1 with the merge SHA. Railway production is outside the release and rollback scope.

[Vercel rollback CLI](https://vercel.com/docs/cli/rollback) · [Vercel Instant Rollback](https://vercel.com/docs/instant-rollback).
