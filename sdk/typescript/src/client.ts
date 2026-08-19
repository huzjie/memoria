import type { SearchResult, RecallResult } from "./types";

export class MemoriaClient {
  constructor(private baseUrl = "http://localhost:8000", private token?: string) {}

  private async request<T>(method: string, path: string, body?: unknown): Promise<T> {
    const res = await fetch(this.baseUrl + path, {
      method,
      headers: {
        "Content-Type": "application/json",
        ...(this.token ? { Authorization: "Bearer " + this.token } : {}),
      },
      body: body !== undefined ? JSON.stringify(body) : undefined,
    });
    if (!res.ok) throw new Error(await res.text());
    return res.json();
  }

  health() { return this.request<{ status: string }>("GET", "/healthz"); }
  stats() { return this.request<any>("GET", "/readyz"); }
  search(query: string, limit = 20) {
    return this.request<SearchResult>("POST", "/query/search", { query, limit });
  }
  recall(query: string, limit = 5) {
    return this.request<RecallResult>("POST", "/memory/recall", { query, limit });
  }
  context(query: string, topK = 10) {
    return this.request<any>("POST", "/query/context", { query, top_k: topK });
  }
  addNode(id: string, label = "Entity", properties: Record<string, any> = {}) {
    return this.request<any>("POST", "/nodes", { id, label, properties });
  }
  writeMemory(asset: string, key: string, value: unknown) {
    return this.request<any>("POST", "/memory/write", { asset, key, value, meta: {} });
  }
  ingest(payload: unknown, kind = "chat") {
    return this.request<any>("POST", "/ingest", { kind, payload });
  }
  trace(nodeId: string) {
    return this.request<any>("GET", "/account/trace/" + nodeId);
  }
}
