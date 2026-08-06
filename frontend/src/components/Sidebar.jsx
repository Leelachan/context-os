function Sidebar() {
  return (
    <div
      style={{
        width: "240px",
        background: "#0f172a",
        padding: "30px",
        borderRight: "1px solid #374151",
        minHeight: "100vh"
      }}
    >
      <h2
        style={{
          marginBottom: "40px"
        }}
      >
        🧠 ContextOS
      </h2>

      <div style={{ display: "flex", flexDirection: "column", gap: "20px" }}>
        <p>📊 Dashboard</p>
        <p>📈 Analytics</p>
        <p>🕒 Timeline</p>
        <p>🔍 Search</p>
        <p>⚙ Settings</p>
      </div>
    </div>
  );
}

export default Sidebar;