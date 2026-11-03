import { useEffect } from "react";
import { useQuery, type QueryClient } from "@tanstack/react-query";
import { useAuth } from "@/auth/AuthProvider";
import { getJson } from "@/services/api";

export interface Handoff {
  id: string;
  vesselId: string;
  vesselName: string;
  fromOrg: string | null;
  portCode: string;
  summary: string;
  state: string;
  stateChangedAt: string;
  nextActor: string | null;
  deepLink: string | null;
  labels: string[];
}

export function useHandoffs(poll = false) {
  const { session, identityHeaders } = useAuth();
  const query = useQuery({
    queryKey: ["handoffs", session?.demoId ?? session?.user.id, session?.user.role],
    queryFn: ({ signal }) =>
      getJson<{ items: Handoff[] }>("/handoffs", identityHeaders, { signal }),
    enabled: !!session,
    refetchOnWindowFocus: true,
    staleTime: 5_000,
  });
  const { refetch } = query;
  const enabled = Boolean(session) && poll;
  useEffect(() => {
    if (!enabled) return;
    // Leave a response budget inside the ten-second visibility target.
    const timer = window.setInterval(() => {
      if (document.visibilityState === "visible") void refetch();
    }, 9_000);
    return () => window.clearInterval(timer);
  }, [enabled, refetch]);
  return query;
}

export function refreshHandoffs(client: QueryClient) {
  for (const key of ["handoffs", "current-proposals", "advisories", "fleet", "company", "port-twin"]) {
    void client.invalidateQueries({ queryKey: [key] });
  }
}
