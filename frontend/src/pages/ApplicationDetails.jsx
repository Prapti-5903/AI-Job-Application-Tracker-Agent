// ApplicationDetails.jsx
// ------------------------
// Shows full details of one application. Lets the user:
// - update the status
// - delete the application
// - run the AI agent (which redirects to the AI Analysis page)

import React, { useEffect, useState } from "react";
import { useParams, useNavigate, Link } from "react-router-dom";
import { Card, Badge, Button, Form, Spinner, Alert, Row, Col } from "react-bootstrap";
import { getApplication, updateApplication, deleteApplication, analyzeApplication } from "../api/api";

const STATUS_OPTIONS = ["Applied", "Interview Scheduled", "Rejected", "Offer Received"];

export default function ApplicationDetails() {
  const { id } = useParams();
  const navigate = useNavigate();

  const [app, setApp] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [analyzing, setAnalyzing] = useState(false);
  const [statusMsg, setStatusMsg] = useState("");

  const loadApplication = () => {
    setLoading(true);
    getApplication(id)
      .then((res) => setApp(res.data))
      .catch(() => setError("Application not found."))
      .finally(() => setLoading(false));
  };

  useEffect(loadApplication, [id]);

  const handleStatusChange = async (e) => {
    const newStatus = e.target.value;
    try {
      await updateApplication(id, { status: newStatus });
      setApp({ ...app, status: newStatus });
      setStatusMsg("Status updated!");
      setTimeout(() => setStatusMsg(""), 2000);
    } catch {
      setError("Failed to update status.");
    }
  };

  const handleDelete = async () => {
    if (!window.confirm("Are you sure you want to delete this application?")) return;
    try {
      await deleteApplication(id);
      navigate("/applications");
    } catch {
      setError("Failed to delete application.");
    }
  };

  const handleRunAgent = async () => {
    setAnalyzing(true);
    setError("");
    try {
      await analyzeApplication(id);
      navigate(`/applications/${id}/ai-analysis`);
    } catch {
      setError("AI analysis failed. Check that your GEMINI_API_KEY is set correctly in the backend .env file.");
    } finally {
      setAnalyzing(false);
    }
  };

  if (loading) {
    return (
      <div className="text-center py-5">
        <Spinner animation="border" />
      </div>
    );
  }

  if (error && !app) return <Alert variant="danger">{error}</Alert>;

  return (
    <Card className="shadow-sm">
      <Card.Body>
        {error && <Alert variant="danger">{error}</Alert>}
        {statusMsg && <Alert variant="success" className="py-2">{statusMsg}</Alert>}

        <div className="d-flex justify-content-between align-items-start mb-3">
          <div>
            <h2>{app.job_title}</h2>
            <h5 className="text-muted">{app.company_name}</h5>
          </div>
          <Badge bg="secondary" className="fs-6">{app.status}</Badge>
        </div>

        <Row className="mb-3">
          <Col md={6}><strong>Location:</strong> {app.location || "-"}</Col>
          <Col md={6}><strong>Salary:</strong> {app.salary || "-"}</Col>
        </Row>
        <Row className="mb-3">
          <Col md={6}><strong>Date Applied:</strong> {app.date_applied}</Col>
          <Col md={6}>
            <strong>Job Link:</strong>{" "}
            {app.job_link ? <a href={app.job_link} target="_blank" rel="noreferrer">Open</a> : "-"}
          </Col>
        </Row>

        <h6 className="mt-4">Job Description</h6>
        <p style={{ whiteSpace: "pre-wrap" }} className="border rounded p-3 bg-light">
          {app.job_description}
        </p>

        {app.notes && (
          <>
            <h6>Notes</h6>
            <p className="border rounded p-3 bg-light">{app.notes}</p>
          </>
        )}

        <Form.Group className="mb-4" style={{ maxWidth: 300 }}>
          <Form.Label><strong>Update Status</strong></Form.Label>
          <Form.Select value={app.status} onChange={handleStatusChange}>
            {STATUS_OPTIONS.map((s) => <option key={s} value={s}>{s}</option>)}
          </Form.Select>
        </Form.Group>

        <div className="d-flex gap-2 flex-wrap">
          <Button variant="success" onClick={handleRunAgent} disabled={analyzing}>
            {analyzing ? (
              <><Spinner size="sm" animation="border" className="me-2" />Running AI Agent...</>
            ) : (
              "🤖 Run AI Agent Analysis"
            )}
          </Button>
          <Link to={`/applications/${id}/ai-analysis`}>
            <Button variant="outline-primary">View AI Analysis</Button>
          </Link>
          <Button variant="outline-danger" onClick={handleDelete}>Delete</Button>
        </div>
      </Card.Body>
    </Card>
  );
}
