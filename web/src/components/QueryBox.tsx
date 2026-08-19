import { useState } from "react";
import { api } from "../api";

export default function QueryBox() {
  const [query, setQuery] = useState("SEARCH \"memory\"");
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  const run = async () => {
    setLoading(true);
    try { setResult(await api.search(query)); } catch (e: any) { setResult({ error: String(e) }); }
    setLoading(false);
  };

  return (
    <div className="panel">
      <h2>Graph Query</h2>
      <div className="row">
        <input className="input grow" value={query} onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && run()} placeholder='SEARCH "keyword" or MATCH (n:Label) RETURN n' />
        <button className="btn" onClick={run} disabled={loading}>{loading ? "…" : "Run"}</button>
      </div>
      {result && (
        <div className="result">
          {result.error ? <div className="err">{result.error}</div> : (
            <>
              <div className="muted">{result.count} nodes</div>
              <div className="cards">
                {(result.nodes ?? []).map((n: any) => (
                  <div className="card" key={n.id}>
                    <div className="card-title">[{n.label}] {n.properties?.name || n.id}</div>
                    <pre className="mono">{JSON.stringify(n.properties, null, 2)}</pre>
                  </div>
                ))}
              </div>
            </>
          )}
        </div>
      )}
    </div>
  );
}
