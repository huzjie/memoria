import { useEffect, useState } from "react";
import { api } from "./api";
import StatsBar from "./components/StatsBar";
import QueryBox from "./components/QueryBox";
import MemoryPanel from "./components/MemoryPanel";
import IngestPanel from "./components/IngestPanel";
import AccountPanel from "./components/AccountPanel";

export default function App() {
  const [stats, setStats] = useState<any>(null);
  const [tab, setTab] = useState<"query" | "memory" | "ingest" | "account">("query");

  const refresh = () => api.stats().then(setStats).catch(() => setStats(null));
  useEffect(() => { refresh(); }, []);

  return (
    <div className="app">
      <header className="topbar">
        <div className="brand">
          <span className="logo">◈</span> memoria
          <span className="sub">Graph-Native Context &amp; Accountable AI Memory</span>
        </div>
        <div className="tabs">
          {(["query", "memory", "ingest", "account"] as const).map((t) => (
            <button key={t} className={tab === t ? "tab active" : "tab"} onClick={() => setTab(t)}>
              {t}
            </button>
          ))}
        </div>
      </header>

      <StatsBar stats={stats} onRefresh={refresh} />

      <main className="content">
        {tab === "query" && <QueryBox />}
        {tab === "memory" && <MemoryPanel />}
        {tab === "ingest" && <IngestPanel onDone={refresh} />}
        {tab === "account" && <AccountPanel />}
      </main>
    </div>
  );
}
