// ApplicationList.jsx
// ---------------------
// Shows all job applications in a table with a status badge and a
// "View" button linking to that application's details page.

import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Table, Badge, Button, Spinner, Alert } from "react-bootstrap";
import { getApplications } from "../api/api";

const STATUS_COLORS = {
  Applied: "info",
  "Interview Scheduled": "warning",
  Rejected: "danger",
  "Offer Received": "success",
};

export default function ApplicationList() {
  const [applications, setApplications] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    getApplications()
      .then((res) => setApplications(res.data))
      .catch(() => setError("Could not load applications. Is the backend running?"))
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <div className="text-center py-5">
        <Spinner animation="border" />
        <p className="mt-2">Loading applications...</p>
      </div>
    );
  }

  if (error) return <Alert variant="danger">{error}</Alert>;

  return (
    <div>
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h2>📋 Applications</h2>
        <Link to="/add-job">
          <Button variant="primary">+ Add Job</Button>
        </Link>
      </div>

      {applications.length === 0 ? (
        <Alert variant="secondary">
          No applications yet. Click "Add Job" to create your first one!
        </Alert>
      ) : (
        <div className="table-responsive">
          <Table hover bordered className="bg-white shadow-sm">
            <thead className="table-dark">
              <tr>
                <th>Company</th>
                <th>Job Title</th>
                <th>Location</th>
                <th>Date Applied</th>
                <th>Status</th>
                <th></th>
              </tr>
            </thead>
            <tbody>
              {applications.map((app) => (
                <tr key={app.id}>
                  <td>{app.company_name}</td>
                  <td>{app.job_title}</td>
                  <td>{app.location || "-"}</td>
                  <td>{app.date_applied}</td>
                  <td>
                    <Badge bg={STATUS_COLORS[app.status] || "secondary"}>{app.status}</Badge>
                  </td>
                  <td>
                    <Link to={`/applications/${app.id}`}>
                      <Button size="sm" variant="outline-primary">View</Button>
                    </Link>
                  </td>
                </tr>
              ))}
            </tbody>
          </Table>
        </div>
      )}
    </div>
  );
}
