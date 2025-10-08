import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:5000/api",
});

export const registerUser = (data) => API.post("/auth/register", data);
export const loginUser = (data) => API.post("/auth/login", data);

export const saveNote = (content, token) =>
  API.post("/notes", { content }, { headers: { Authorization: token } });

export const getNote = (token) =>
  API.get("/notes", { headers: { Authorization: token } });
