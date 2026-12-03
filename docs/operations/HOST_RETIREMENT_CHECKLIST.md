# Legacy resource retirement checklist

Preparation only, 3 December 2026. The future [hosting plan](../VM_MIGRATION_PLAN.md) has no runtime or recovery dependency on the former provider. This checklist describes the final removal after migration; it does not authorise execution now.

1. Verify the current full state export, critical dependency manifest, checksums, SQLite integrity and a successful independent restore. Preserve unclassified data and every referenced original. Do not mistake a historical backup for the current dataset.
2. Qualify the destination's sole writer/scheduler, owned API domain, HTTPS/SSE, service health, exact source/image identity and both-viewport golden path. Prove rollback from the destination's image/state and a matching frontend rewrite without calling the former host.
3. Obtain explicit cutover, resource-deletion and billing approval. Quiesce old writers in the scheduled maintenance window and finish the final consistent transfer before disconnecting resources.
4. After verified cutover and independent recovery, remove legacy API rewrites, environment bindings, private DNS, allowlists, callbacks and deploy hooks from active configuration in an approved reviewed release. Retain historical citations as evidence.
5. Remove the repository's former hosting App/webhook access and deployment secrets. Do not remove an organisation-wide installation used by unrelated projects. Revoke service/workspace tokens and temporary SSH registrations; remove local CLI credentials/links after their work is complete. Never print secret values.
6. Delete legacy services, volumes and empty projects only under explicit approval after state recovery is proved. There is no required seven-day paid standby period. Record deletion receipts and preserve backups independently of the deleted account.
7. Check that no provider-specific scheduled jobs, active health monitors, CLI scripts, callbacks or environment variables remain in the operational path. Default previews and the emergency demo to the local PC; use separately approved short-lived target-platform VMs only when necessary.
8. Have the owner cancel any remaining subscription or account charges after verifying unrelated resources and final invoices. Do not alter billing or the existing cap as part of preparation.
9. Verify absence of legacy runtime/storage/integration dependencies and document any genuine unfinished item. Do not declare the exit completed just because a Git integration was disabled.

Execution record: no items executed. The current live application, account, resources, data, integrations and billing are unchanged.
