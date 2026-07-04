// Settings.jsx
// -------------
// Lets the user manage their own skill list. This list is used by the
// AI agent to compare against each job's required skills (skill-gap analysis).

import React, { useEffect, useState } from "react";
import { Card, Form, Button, Badge, Spinner, Alert } from "react-bootstrap";
import { getSkills, addSkill, deleteSkill } from "../api/api";

export default function Settings() {
  const [skills, setSkills] = useState([]);
  const [newSkill, setNewSkill] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [adding, setAdding] = useState(false);

  const loadSkills = () => {
    getSkills()
      .then((res) => setSkills(res.data))
      .catch(() => setError("Could not load skills."))
      .finally(() => setLoading(false));
  };

  useEffect(loadSkills, []);

  const handleAdd = async (e) => {
    e.preventDefault();
    if (!newSkill.trim()) return;
    setAdding(true);
    try {
      await addSkill(newSkill.trim());
      setNewSkill("");
      loadSkills();
    } catch {
      setError("Failed to add skill.");
    } finally {
      setAdding(false);
    }
  };

  const handleDelete = async (id) => {
    try {
      await deleteSkill(id);
      loadSkills();
    } catch {
      setError("Failed to delete skill.");
    }
  };

  return (
    <Card className="shadow-sm">
      <Card.Body>
        <h2 className="mb-3">⚙️ Settings — My Skills</h2>
        <p className="text-muted">
          Add the skills you currently have. The AI agent compares these against
          each job's required skills to find gaps and personalize your cover letters.
        </p>

        {error && <Alert variant="danger">{error}</Alert>}

        <Form onSubmit={handleAdd} className="d-flex gap-2 mb-4" style={{ maxWidth: 400 }}>
          <Form.Control
            placeholder="e.g. Python"
            value={newSkill}
            onChange={(e) => setNewSkill(e.target.value)}
          />
          <Button type="submit" disabled={adding}>
            {adding ? <Spinner size="sm" animation="border" /> : "Add"}
          </Button>
        </Form>

        {loading ? (
          <Spinner animation="border" />
        ) : skills.length === 0 ? (
          <Alert variant="secondary">No skills added yet.</Alert>
        ) : (
          <div>
            {skills.map((s) => (
              <Badge
                key={s.id}
                bg="light"
                text="dark"
                className="border me-2 mb-2 p-2"
                style={{ fontSize: "0.95rem" }}
              >
                {s.skill_name}{" "}
                <span
                  role="button"
                  className="text-danger ms-1"
                  onClick={() => handleDelete(s.id)}
                  title="Remove skill"
                >
                  ✕
                </span>
              </Badge>
            ))}
          </div>
        )}
      </Card.Body>
    </Card>
  );
}
