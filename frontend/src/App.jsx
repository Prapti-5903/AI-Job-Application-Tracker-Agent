// App.jsx
// --------
// The root component. Sets up client-side routing so we can navigate
// between pages (Home, Dashboard, Add Job, etc.) without full page reloads.

import React from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";

import AppNavbar from "./components/Navbar";
import Home from "./pages/Home";
import Dashboard from "./pages/Dashboard";
import AddJob from "./pages/AddJob";
import ApplicationList from "./pages/ApplicationList";
import ApplicationDetails from "./pages/ApplicationDetails";
import AIAnalysis from "./pages/AIAnalysis";
import Settings from "./pages/Settings";

function App() {
  return (
    <BrowserRouter>
      <AppNavbar />
      <div className="container pb-5">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/add-job" element={<AddJob />} />
          <Route path="/applications" element={<ApplicationList />} />
          <Route path="/applications/:id" element={<ApplicationDetails />} />
          <Route path="/applications/:id/ai-analysis" element={<AIAnalysis />} />
          <Route path="/settings" element={<Settings />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;
