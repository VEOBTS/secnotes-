import React, { useState } from "react";
import { registerUser } from "../utils/api";
import { Link, useNavigate } from "react-router-dom";

export default function Register() {
  const [form, setForm] = useState({ username: "", password: "" });
  const navigate = useNavigate();

  const handleRegister = async (e) => {
    e.preventDefault();
    try {
      await registerUser(form);
      alert("Registered! Now log in.");
      navigate("/login");
    } catch {
      alert("User already exists");
    }
  };

  return (
    <div className="flex flex-col items-center justify-center h-screen">
      <h1 className="text-3xl mb-4 font-bold">📝 Create Account</h1>
      <form onSubmit={handleRegister} className="flex flex-col gap-3 w-64">
        <input
          className="p-2 bg-gray-800 rounded"
          placeholder="Username"
          onChange={(e) => setForm({ ...form, username: e.target.value })}
        />
        <input
          className="p-2 bg-gray-800 rounded"
          type="password"
          placeholder="Password"
          onChange={(e) => setForm({ ...form, password: e.target.value })}
        />
        <button className="bg-green-600 p-2 rounded hover:bg-green-700">
          Register
        </button>
      </form>
      <p className="mt-4">
        Already have an account?{" "}
        <Link to="/login" className="text-blue-400 underline">
          Login
        </Link>
      </p>
    </div>
  );
}
