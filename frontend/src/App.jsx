import { useState } from "react";

const API_BASE = "http://localhost:8000";

function App() {
  const [siteId, setSiteId] = useState("");
  const [stats, setStats] = useState(null);
  const [error, setError] = useState("");

  async function fetchStats() {
    setError("");
    setStats(null);
    try {
      const res = await fetch(`${API_BASE}/sites/${siteId}/stats`);
      if (!res.ok) {
        throw new Error("Could not fetch stats for this site ID");
      }
      const data = await res.json();
      setStats(data);
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <h1 className="text-2xl font-bold text-gray-800 mb-6">Pico Analyzer Dashboard</h1>

      <div className="flex gap-2 mb-8">
        <input
          type="text"
          placeholder="Paste your site_id here"
          value={siteId}
          onChange={(e) => setSiteId(e.target.value)}
          className="border border-gray-300 rounded px-3 py-2 w-96"
        />
        <button
          onClick={fetchStats}
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Load Stats
        </button>
      </div>

      {error && <p className="text-red-600 mb-4">{error}</p>}

      {stats && (
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <StatCard label="Total Visits" value={stats.total_visits} />
          <StatCard label="Unique Visitors" value={stats.unique_visitors} />
          <BreakdownCard title="Top Browsers" data={stats.top_browsers} />
          <BreakdownCard title="Top Devices" data={stats.top_devices} />
          <BreakdownCard title="Top Countries" data={stats.top_countries} />
        </div>
      )}
    </div>
  );
}

function StatCard({ label, value }) {
  return (
    <div className="bg-white rounded-lg shadow p-4">
      <p className="text-gray-500 text-sm">{label}</p>
      <p className="text-3xl font-bold text-gray-800">{value}</p>
    </div>
  );
}

function BreakdownCard({ title, data }) {
  const entries = Object.entries(data || {});
  return (
    <div className="bg-white rounded-lg shadow p-4">
      <p className="text-gray-500 text-sm mb-2">{title}</p>
      {entries.length === 0 ? (
        <p className="text-gray-400 text-sm">No data yet</p>
      ) : (
        entries.map(([key, count]) => (
          <div key={key} className="flex justify-between text-sm py-1">
            <span>{key}</span>
            <span className="font-semibold">{count}</span>
          </div>
        ))
      )}
    </div>
  );
}

export default App;