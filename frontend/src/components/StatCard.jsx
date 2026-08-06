function StatCard({ title, value }) {
  return (
    <div
      style={{
        background: "#1e293b",
        borderRadius: "18px",
        padding: "25px",
        boxShadow: "0 8px 20px rgba(0,0,0,.35)",
        transition: ".25s"
      }}
    >
      <p
        style={{
          color: "#94a3b8",
          marginBottom: "12px",
          fontSize: "15px"
        }}
      >
        {title}
      </p>

      <h2
        style={{
          fontSize: "28px"
        }}
      >
        {value}
      </h2>
    </div>
  );
}

export default StatCard;