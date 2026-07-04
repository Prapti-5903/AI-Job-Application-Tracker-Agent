// Dashboard.jsx
// --------------
// Shows the 5 key stats: Total, Applied, Interview Scheduled, Rejected, Offer Received.

import React, { useEffect, useState } from "react";
import { Card, Row, Col, Spinner, Alert } from "react-bootstrap";
import { getDashboardStats } from "../api/api";

export default function Dashboard() {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    getDashboardStats()
      .then((res) => setStats(res.data))
      .catch(() => setError("Could not load dashboard stats. Is the backend running?"))
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <div className="text-center py-5">
        <Spinner animation="border" role="status" />
        <p className="mt-2">Loading dashboard...</p>
      </div>
    );
  }

  if (error) return <Alert variant="danger">{error}</Alert>;

  const cards = [
    { label: "Total Applications", value: stats.total_applications, color: "primary" },
    { label: "Applied", value: stats.applied, color: "info" },
    { label: "Interview Scheduled", value: stats.interview_scheduled, color: "warning" },
    { label: "Rejected", value: stats.rejected, color: "danger" },
    { label: "Offer Received", value: stats.offer_received, color: "success" },
  ];

  return (
    <div>
      <h2 className="mb-4">📊 Dashboard</h2>
      <Row className="g-4">
        {cards.map((c) => (
          <Col md={4} lg key={c.label}>
            <Card bg={c.color} text={c.color === "warning" ? "dark" : "white"} className="shadow-sm">
              <Card.Body className="text-center">
                <h2 className="fw-bold">{c.value}</h2>
                <Card.Text>{c.label}</Card.Text>
              </Card.Body>
            </Card>
          </Col>
        ))}
      </Row>
    </div>
  );
}
