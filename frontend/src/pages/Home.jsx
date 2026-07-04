// Home.jsx
// ---------
// A simple welcome/landing page explaining what the app does.

import React from "react";
import { Link } from "react-router-dom";
import { Button, Card, Row, Col } from "react-bootstrap";

export default function Home() {
  const features = [
    { icon: "📊", title: "Dashboard", text: "See totals for Applied, Interview, Rejected, and Offers at a glance." },
    { icon: "📝", title: "Track Applications", text: "Store every job you apply to with all the important details." },
    { icon: "🤖", title: "AI Agent", text: "Automatically summarizes JDs, finds skill gaps, and writes cover letters." },
    { icon: "📅", title: "Next Actions", text: "Get AI-recommended next steps like when to follow up." },
  ];

  return (
    <div className="py-4">
      <div className="text-center mb-5">
        <h1 className="fw-bold">AI Job Application Tracker Agent</h1>
        <p className="text-muted fs-5">
          Track your job applications and let an AI agent handle the busywork —
          summaries, cover letters, follow-ups, and interview prep.
        </p>
        <div className="mt-4">
          <Link to="/add-job">
            <Button variant="primary" size="lg" className="me-3">+ Add Your First Job</Button>
          </Link>
          <Link to="/dashboard">
            <Button variant="outline-secondary" size="lg">View Dashboard</Button>
          </Link>
        </div>
      </div>

      <Row className="g-4">
        {features.map((f) => (
          <Col md={3} sm={6} key={f.title}>
            <Card className="h-100 text-center shadow-sm border-0">
              <Card.Body>
                <div style={{ fontSize: "2rem" }}>{f.icon}</div>
                <Card.Title className="mt-2">{f.title}</Card.Title>
                <Card.Text className="text-muted small">{f.text}</Card.Text>
              </Card.Body>
            </Card>
          </Col>
        ))}
      </Row>
    </div>
  );
}
