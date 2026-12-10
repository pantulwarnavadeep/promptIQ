import { NavLink, Route, Routes } from "react-router-dom";
import Evaluate from "./pages/Evaluate";
import EmployeeDashboard from "./pages/EmployeeDashboard";
import AdminDashboard from "./pages/AdminDashboard";

export default function App() {
  return (
    <div className="app">
      <nav>
        <strong>PromptIQ</strong>
        <NavLink to="/">Evaluate</NavLink>
        <NavLink to="/me">My dashboard</NavLink>
        <NavLink to="/admin">Admin</NavLink>
      </nav>
      <main>
        <Routes>
          <Route path="/" element={<Evaluate />} />
          <Route path="/me" element={<EmployeeDashboard />} />
          <Route path="/admin" element={<AdminDashboard />} />
        </Routes>
      </main>
    </div>
  );
}
