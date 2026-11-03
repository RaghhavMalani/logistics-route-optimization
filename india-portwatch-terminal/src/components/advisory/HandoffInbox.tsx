import { useEffect, useRef, useState } from "react";
import { useAuth } from "@/auth/AuthProvider";
import { useHandoffs, type Handoff } from "@/services/handoffs";

const states: Record<string, string> = {
  COMPANY_PROPOSED: "With Port for review",
  PORT_REVIEWING: "Port reviewing",
  ISSUED_TO_VESSEL: "Issued, waiting for the bridge",
  ACKNOWLEDGED: "Acknowledged",
  ACCEPTED: "Accepted",
  QUERIED: "Queried",
  DECLINED: "Declined",
  OUTCOME_RECORDED: "Outcome recorded",
  COMPLETED: "Completed",
  WITHDRAWN: "Withdrawn",
  EXPIRED: "Expired",
};

const empty: Record<string, string> = {
  SHIPPING_COMPANY: "Proposals you approve and Port advisories for your fleet appear here.",
  PORT_AUTHORITY: "Company proposals for arrivals at your port appear here.",
  VESSEL_OPERATOR: "Advisories issued by Port for your assigned vessel appear here.",
  NATIONAL_ADMIN: "Company proposals and Port advisories across your workspace appear here.",
};

function actionLabel(item: Handoff) {
  if (item.state === "ACCEPTED") return "Record outcome";
  if (item.nextActor === "VESSEL_OPERATOR") return "Open advisory";
  if (item.deepLink?.includes("proposal=")) return "Review proposal";
  return "Open advisory";
}

function HandoffRow({ item, actionable }: { item: Handoff; actionable: boolean }) {
  const step = item.state === "COMPANY_PROPOSED" ? 0 : item.state === "PORT_REVIEWING" ? 1 : 2;
  return (
    <li className="space-y-1 border-t border-[var(--line)] py-2" data-state={item.state}>
      <div className="flex flex-wrap items-baseline justify-between gap-x-2">
        <strong>{item.vesselName}</strong>
        <span>{states[item.state] ?? item.state}</span>
      </div>
      <div className="flex flex-wrap gap-x-2" aria-label="Handoff chain">
        {["Company approves", "Port issues", "Vessel acknowledges · accepts"].map((label, index) => (
          <span key={label} className={index === step ? "font-semibold text-[var(--signal-ink)]" : "text-[var(--text-3)]"}>
            {index === step ? "●" : "○"} {label}
          </span>
        ))}
      </div>
      <p className="text-[var(--text-2)]">{item.summary}</p>
      <div className="flex flex-wrap items-center gap-x-2 text-[var(--text-3)]">
        <time dateTime={item.stateChangedAt}>{new Date(item.stateChangedAt).toLocaleString()}</time>
        {item.labels.map((label) => <span key={label}>{label}</span>)}
      </div>
      {item.deepLink && (actionable || item.nextActor === null) ? (
        <a className="inline-block rounded border border-[var(--line-strong)] px-2 py-1 text-[var(--signal-ink)]" href={item.deepLink}>
          {actionable ? actionLabel(item) : "Open record"}
        </a>
      ) : null}
    </li>
  );
}

export function HandoffInbox() {
  const { session } = useAuth();
  const role = session?.user.role ?? "";
  const query = useHandoffs();
  const items = query.data?.items;
  const prior = useRef<{ role: string; keys: Set<string> } | null>(null);
  const [arrival, setArrival] = useState<{ role: string; item: Handoff } | null>(null);
  useEffect(() => {
    if (!items) return;
    const key = (item: Handoff) => `${item.id}:${item.state}`;
    const previous = prior.current;
    const fresh = previous?.role === role && items.find((item) =>
      item.nextActor === role && item.fromOrg && item.deepLink &&
      (item.state === "COMPANY_PROPOSED" || item.state === "ISSUED_TO_VESSEL") &&
      !previous.keys.has(key(item)));
    prior.current = { role, keys: new Set(items.map(key)) };
    if (!fresh) return;
    setArrival({ role, item: fresh });
  }, [items, role]);
  const needs = items?.filter((item) => item.nextActor === role) ?? [];
  const waiting = items?.filter((item) => item.nextActor && item.nextActor !== role) ?? [];
  const done = items?.filter((item) => !item.nextActor) ?? [];
  return (
    <section aria-label="Handoffs" data-testid="handoff-inbox"
      className="pointer-events-auto max-h-[32vh] shrink-0 overflow-auto rounded border border-[var(--line)] bg-[var(--panel)] px-3 py-2 text-xs">
      <h2 className="mb-1 font-semibold">Handoffs</h2>
      {arrival?.role === role ? (
        <p role="status" className="mb-1 rounded border border-[var(--line)] p-1">
          {arrival.item.state === "COMPANY_PROPOSED" ? "New proposal" : "New advisory"} from {arrival.item.fromOrg} · {arrival.item.vesselName}{" "}
          <a href={arrival.item.deepLink ?? undefined} className="underline">Review</a>{" "}
          <button type="button" onClick={() => setArrival(null)} aria-label="Dismiss handoff notification">×</button>
        </p>
      ) : null}
      {query.isError ? <p>Handoffs are temporarily unavailable.</p> :
        !items ? <p>Loading handoffs…</p> :
        items.length === 0 ? <p>{empty[role]}</p> : null}
      {needs.length ? <><h3 className="font-medium">Needs your action</h3><ul>{needs.map((item) => <HandoffRow key={item.id} item={item} actionable />)}</ul></> : null}
      {waiting.length ? <><h3 className="font-medium">Waiting on others</h3><ul>{waiting.map((item) => <HandoffRow key={item.id} item={item} actionable={false} />)}</ul></> : null}
      {done.length ? <details><summary>Done ({done.length})</summary><ul>{done.map((item) => <HandoffRow key={item.id} item={item} actionable={false} />)}</ul></details> : null}
    </section>
  );
}
