# Hosting handoff history

This index preserves operational evidence while keeping it out of the future architecture. No historical backup, checksum, rollback receipt or Git commit was deleted or rewritten.

The [current hosting plan](../VM_MIGRATION_PLAN.md) and [release procedure](../../work/integration/RELEASE_PLAN.md) supersede the old platform-specific instructions. Old deployment IDs and routing bindings must not be treated as eligible future rollback targets.

Archived committed references:

- [Original single-VM migration proposal](https://github.com/RaghhavMalani/logistics-route-optimization/blob/8ebf75a9035128ee1cdaf9d2f32da5965c568958/docs/VM_MIGRATION_PLAN.md).
- [Original Railway exit/inventory note](https://github.com/RaghhavMalani/logistics-route-optimization/blob/8ebf75a9035128ee1cdaf9d2f32da5965c568958/docs/operations/RAILWAY_EXIT_PLAN.md).
- [Original production release and rollback procedure](https://github.com/RaghhavMalani/logistics-route-optimization/blob/8ebf75a9035128ee1cdaf9d2f32da5965c568958/work/integration/RELEASE_PLAN.md).
- [November cost-stop receipt](RAILWAY_COST_STOP.md), [retention classification](../DATA_RETENTION.md) and the existing private local backup/checksum manifests remain intact.

On 3 December the control-plane latest-deployment metadata differed from the prior successful-release receipt and reported FAILED. That read-only observation was recorded before the feature/documentation pushes; no restart, deployment or repair was performed. Reconcile the actual current writer and dataset before executing any future transfer or deletion.

These records describe the former environment. They do not add it back as a runtime, preview, budget, fallback or rollback option.
