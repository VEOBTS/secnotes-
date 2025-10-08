import React from "react";
import { useNavigate } from "react-router-dom";

export default function Navbar() {
  const navigate = useNavigate();
  const logout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  return (
    <div className="flex justify-between items-center p-4 bg-gray-800">
      <h1 className="text-xl font-bold">🔐 SecNotes</h1>
      <button onClick={logout} className="bg-red-600 px-3 py-1 rounded hover:bg-red-700">
        Logout
      </button>
    </div>
  );
}
