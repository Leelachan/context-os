
import Navbar from "../components/Navbar";
import StatCard from "../components/StatCard";       

function Dashboard() {
  const [analytics, setAnalytics] = useState(null);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/prompt/analytics")
      .then((res) => res.json())
      .then((data) => setAnalytics(data));
  }, []);

  if (!analytics) {
    return <h2>Loading...</h2>;
  }

  return (
  <>
    <Navbar />

    <h1 className="dashboard-title">
      🧠 ContextOS Dashboard
    </h1>

    <div className="stats-grid">

      <StatCard
        title="Total Sessions"
        value={analytics.total_sessions}
      />

      <StatCard
        title="Total Time"
        value={`${analytics.total_time_seconds} sec`}
      />

      <StatCard
        title="Most Used App"
        value={analytics.most_used_application}
      />

      <StatCard
        title="Applications"
        value={analytics.top_5_applications.length}
      />

    </div>
  </>
);