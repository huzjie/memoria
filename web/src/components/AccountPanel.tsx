import { useState } from "react";
import { api } from "../api";

export default function AccountPanel() {
  const [nodeId, setNodeId] = useState("");
  const [trace, setTrace] = useState<any>(null);
  const [audit, setAudit] = useState<any[]>([]);

  const runTrace = async () => {
    try { setTrace(await api.trace(nodeId)); } catch (e: any) { setTrace({ error: String(e) }); }
  };
  const loadAudit = async () => {
    try { const r = await api.audit(); setAudit(r.events ?? []); } catch {}
  };

  return (
    <div className="panel">
      <h2>Accountability</h2>
      <div className="row">
        <input className="input grow" placeholder="node id" value={nodeId} onChange={(e) => setNodeId(e.target.value)} />
        <button className="btn" onClick={runTrace}>Trace</button>
        <button className="btn ghost" onClick={loadAudit}>Load audit</button>
      </div>
      {trace && (
        <pre className="mono block">{JSON.stringify(trace, null, 2)}</pre>
      )}
      {audit.length > 0 && (
        <div className="result">
          <div className="muted">{audit.length} audit events</div>
          <ul>{audit.slice(-20).map((e: any, i) => <li key={i} className="mono">{e.ts} · {e.event}</li>)}</ul>
        </div>
      )}
    </div>
  );
}
