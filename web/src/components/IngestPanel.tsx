import { useState } from "react";
import { api } from "../api";

export default function IngestPanel({ onDone }: { onDone: () => void }) {
  const [kind, setKind] = useState("chat");
  const [payload, setPayload] = useState('[{"role":"user","content":"We use Neo4j for our knowledge graph"}]');
  const [msg, setMsg] = useState("");

  const run = async () => {
    try {
      let parsed: any = payload;
      try { parsed = JSON.parse(payload); } catch { /* keep as string */ }
      const res = await api.ingest(parsed, kind);
      setMsg(`ingested ${res.ingested_nodes} nodes, ${res.ingested_edges} edges`);
      onDone();
    } catch (e: any) { setMsg("error: " + e); }
  };

  return (
    <div className="panel">
      <h2>Ingest</h2>
      <div className="row">
        <select className="input" value={kind} onChange={(e) => setKind(e.target.value)}>
          <option value="chat">chat</option>
          <option value="document">document</option>
          <option value="code">code</option>
          <option value="web">web</option>
        </select>
        <button className="btn" onClick={run}>Ingest</button>
      </div>
      <textarea className="textarea" rows={8} value={payload} onChange={(e) => setPayload(e.target.value)} />
      {msg && <div className="muted">{msg}</div>}
    </div>
  );
}
