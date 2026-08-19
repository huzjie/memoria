import { Stats } from "../types";

export default function StatsBar({ stats, onRefresh }: { stats: Stats | null; onRefresh: () => void }) {
  return (
    <div className="statsbar">
      <div className="stat"><span className="k">Nodes</span><span className="v">{stats?.nodes ?? "–"}</span></div>
      <div className="stat"><span className="k">Edges</span><span className="v">{stats?.edges ?? "–"}</span></div>
      <div className="stat"><span className="k">Backend</span><span className="v">{stats?.backend ?? "–"}</span></div>
      <div className="stat grow">
        {stats?.labels &&
          Object.entries(stats.labels).map(([l, c]) => (
            <span key={l} className="chip">{l}: {c}</span>
          ))}
      </div>
      <button className="btn ghost" onClick={onRefresh}>↻ refresh</button>
    </div>
  );
}
