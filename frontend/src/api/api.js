// api.js
// -------
// This file is our ONE place for talking to the backend.
// Every page imports functions from here instead of writing its own
// axios calls, so the API URL only needs to change in one spot.

import axios from "axios";

const API_BASE_URL = "http://localhost:8000";

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: { "Content-Type": "application/json" },
});

// ---------- Applications ----------
export const getApplications = () => api.get("/applications/");
export const getApplication = (id) => api.get(`/applications/${id}`);
export const createApplication = (data) => api.post("/applications/", data);
export const updateApplication = (id, data) => api.put(`/applications/${id}`, data);
export const deleteApplication = (id) => api.delete(`/applications/${id}`);

// ---------- AI Agent ----------
export const analyzeApplication = (applicationId) =>
  api.post("/analyze", { application_id: applicationId });
export const getAIReport = (applicationId) => api.get(`/ai-report/${applicationId}`);
export const generateCoverLetter = (applicationId, tone) =>
  api.post("/cover-letter", { application_id: applicationId, tone });
export const generateFollowUp = (applicationId, daysSinceApplied) =>
  api.post("/follow-up", { application_id: applicationId, days_since_applied: daysSinceApplied });

// ---------- Dashboard & Skills ----------
export const getDashboardStats = () => api.get("/dashboard");
export const getSkills = () => api.get("/skills");
export const addSkill = (skillName) => api.post("/skills", { skill_name: skillName });
export const deleteSkill = (id) => api.delete(`/skills/${id}`);

export default api;
