const BASE = "/api";

async function request<T>(path: string, opts?: RequestInit): Promise<T> {
  const res = await fetch(BASE + path, {
    headers: { "Content-Type": "application/json" },
    ...opts,
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

export const api = {
  stats: () => request<Stats>("/readyz"),
  search: (query: string, limit = 50) =>
    request<any>("/query/search", { method: "POST", body: JSON.stringify({ query, limit }) }),
  recall: (query: string) =>
    request<RecallResult>("/memory/recall", { method: "POST", body: JSON.stringify({ query, limit: 5 }) }),
  context: (query: string) =>
    request<any>("/query/context", { method: "POST", body: JSON.stringify({ query, top_k: 10 }) }),
  trace: (nodeId: string) => request<any>("/account/trace/" + nodeId),
  ingest: (payload: any, kind = "chat") =>
    request<any>("/ingest", { method: "POST", body: JSON.stringify({ kind, payload }) }),
  audit: () => request<any>("/account/audit"),
};
