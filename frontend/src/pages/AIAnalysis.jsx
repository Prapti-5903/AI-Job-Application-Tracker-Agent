// AIAnalysis.jsx
// ----------------
// Displays everything the AI agent generated for one application:
// summary, extracted/missing skills, cover letter, follow-up email,
// next action recommendation, and interview checklist.

import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { Card, Badge, Spinner, Alert, ListGroup } from "react-bootstrap";
import { getAIReport } from "../api/api";

function toList(commaSeparatedString) {
  if (!commaSeparatedString) return [];
  return commaSeparatedString.split(",").map((s) => s.trim()).filter(Boolean);
}

export default function AIAnalysis() {
  const { id } = useParams();
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    getAIReport(id)
      .then((res) => setReport(res.data))
      .catch(() =>
        setError('No AI report found yet. Go to the application page and click "Run AI Agent Analysis" first.')
      )
      .finally(() => setLoading(false));
  }, [id]);

  if (loading) {
    return (
      <div className="text-center py-5">
        <Spinner animation="border" />
        <p className="mt-2">Loading AI analysis...</p>
      </div>
    );
  }

  if (error) return <Alert variant="warning">{error}</Alert>;

  return (
    <div>
      <h2 className="mb-4">🤖 AI Analysis</h2>

      <Card className="mb-3 shadow-sm">
        <Card.Body>
          <Card.Title>📄 Job Summary</Card.Title>
          <Card.Text>{report.summary}</Card.Text>
        </Card.Body>
      </Card>

      <Card className="mb-3 shadow-sm">
        <Card.Body>
          <Card.Title>🛠️ Required Skills</Card.Title>
          {toList(report.extracted_skills).map((skill) => (
            <Badge bg="primary" className="me-2 mb-2" key={skill}>{skill}</Badge>
          ))}
        </Card.Body>
      </Card>

      <Card className="mb-3 shadow-sm">
        <Card.Body>
          <Card.Title>⚠️ Missing Skills</Card.Title>
          {toList(report.missing_skills).length === 0 ? (
            <Card.Text className="text-success">Great news — no skill gaps found!</Card.Text>
          ) : (
            toList(report.missing_skills).map((skill) => (
              <Badge bg="danger" className="me-2 mb-2" key={skill}>{skill}</Badge>
            ))
          )}
        </Card.Body>
      </Card>

      <Card className="mb-3 shadow-sm">
        <Card.Body>
          <Card.Title>✉️ Generated Cover Letter</Card.Title>
          <Card.Text style={{ whiteSpace: "pre-wrap" }}>{report.cover_letter}</Card.Text>
        </Card.Body>
      </Card>

      <Card className="mb-3 shadow-sm">
        <Card.Body>
          <Card.Title>📧 Follow-Up Email</Card.Title>
          <Card.Text style={{ whiteSpace: "pre-wrap" }}>{report.follow_up_email}</Card.Text>
        </Card.Body>
      </Card>

      <Card className="mb-3 shadow-sm border-success">
        <Card.Body>
          <Card.Title>✅ Recommended Next Action</Card.Title>
          <Card.Text className="fw-semibold">{report.next_action}</Card.Text>
        </Card.Body>
      </Card>

      <Card className="mb-3 shadow-sm">
        <Card.Body>
          <Card.Title>🎯 Interview Preparation Checklist</Card.Title>
          <ListGroup variant="flush">
            {toList(report.interview_checklist).map((item) => (
              <ListGroup.Item key={item}>☐ {item}</ListGroup.Item>
            ))}
          </ListGroup>
        </Card.Body>
      </Card>
    </div>
  );
}
