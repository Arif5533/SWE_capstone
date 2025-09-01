import React from "react";
import { Routes, Route } from "react-router-dom";
import LoginPanel from "./components/Login/Login";
import Register from "./components/Register/Register";

function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPanel />} />      {/* Login page */}
      <Route path="/register" element={<Register />} />    {/* Register page */}
    </Routes>
  );
}

export default App;
