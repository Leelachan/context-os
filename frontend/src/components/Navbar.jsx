function Navbar() {
  return (
    <div
      style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        marginBottom: "40px"
      }}
    >
      <h1>Dashboard</h1>

      <div>
        <strong>Welcome back 👋</strong>
      </div>
    </div>
  );
}

export default Navbar;