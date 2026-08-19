import { useState } from "react";
import { api } from "../api";

const ASSETS = ["episodic", "procedural", "semantic", "structural"];

export default function MemoryPanel() {
  const [query, setQuery] = useState("memory");
  const [result, setResult] = useState<any>(null);

  const recall = async () => {
    try { setResult(await api.recall(query)); } catch (e: any) { setResult({ error: String(e) }); }
  };

  return (
    <div className="panel">
      <h2>Memory Recall</h2>
      <div className="row">
        <input className="input grow" value={query} onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && recall()} />
        <button className="btn" onClick={recall}>Recall</button>
      </div>
      {result?.error && <div className="err">{result.error}</div>}
      {result?.results &&
        ASSETS.map((a) => (
          <div className="asset" key={a}>
            <h3>{a}</h3>
            <ul>
              {(result.results[a] ?? []).map((r: any, i: number) => (
                <li key={i}><span className="mono">{JSON.stringify(r)}</span></li>
              ))}
            </ul>
          </div>
        ))}
    </div>
  );
}
