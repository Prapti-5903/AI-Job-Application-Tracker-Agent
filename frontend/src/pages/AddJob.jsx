// AddJob.jsx
// -----------
// Form to add a new job application. Includes simple validation,
// a loading state during submit, and a success message.

import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Form, Button, Card, Alert, Spinner } from "react-bootstrap";
import { createApplication } from "../api/api";

const STATUS_OPTIONS = ["Applied", "Interview Scheduled", "Rejected", "Offer Received"];

export default function AddJob() {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    company_name: "",
    job_title: "",
    job_link: "",
    location: "",
    salary: "",
    job_description: "",
    date_applied: new Date().toISOString().slice(0, 10), // defaults to today
    status: "Applied",
    notes: "",
  });

  const [errors, setErrors] = useState({});
  const [submitting, setSubmitting] = useState(false);
  const [success, setSuccess] = useState(false);
  const [serverError, setServerError] = useState("");

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const validate = () => {
    const newErrors = {};
    if (!form.company_name.trim()) newErrors.company_name = "Company name is required";
    if (!form.job_title.trim()) newErrors.job_title = "Job title is required";
    if (!form.job_description.trim()) newErrors.job_description = "Job description is required";
    if (!form.date_applied) newErrors.date_applied = "Date applied is required";
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setServerError("");
    setSuccess(false);
    if (!validate()) return;

    setSubmitting(true);
    try {
      const res = await createApplication(form);
      setSuccess(true);
      // Redirect to the new application's detail page after a short pause
      setTimeout(() => navigate(`/applications/${res.data.id}`), 900);
    } catch (err) {
      setServerError("Failed to save application. Please check the backend server and try again.");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <Card className="shadow-sm">
      <Card.Body>
        <h2 className="mb-4">➕ Add Job Application</h2>

        {success && <Alert variant="success">Application saved successfully! Redirecting...</Alert>}
        {serverError && <Alert variant="danger">{serverError}</Alert>}

        <Form onSubmit={handleSubmit} noValidate>
          <Form.Group className="mb-3">
            <Form.Label>Company Name *</Form.Label>
            <Form.Control
              name="company_name"
              value={form.company_name}
              onChange={handleChange}
              isInvalid={!!errors.company_name}
              placeholder="e.g. Google"
            />
            <Form.Control.Feedback type="invalid">{errors.company_name}</Form.Control.Feedback>
          </Form.Group>

          <Form.Group className="mb-3">
            <Form.Label>Job Title *</Form.Label>
            <Form.Control
              name="job_title"
              value={form.job_title}
              onChange={handleChange}
              isInvalid={!!errors.job_title}
              placeholder="e.g. AI/ML Engineer"
            />
            <Form.Control.Feedback type="invalid">{errors.job_title}</Form.Control.Feedback>
          </Form.Group>

          <Form.Group className="mb-3">
            <Form.Label>Job Link</Form.Label>
            <Form.Control
              name="job_link"
              value={form.job_link}
              onChange={handleChange}
              placeholder="https://..."
            />
          </Form.Group>

          <Form.Group className="mb-3">
            <Form.Label>Location</Form.Label>
            <Form.Control
              name="location"
              value={form.location}
              onChange={handleChange}
              placeholder="e.g. Bangalore / Remote"
            />
          </Form.Group>

          <Form.Group className="mb-3">
            <Form.Label>Salary (optional)</Form.Label>
            <Form.Control
              name="salary"
              value={form.salary}
              onChange={handleChange}
              placeholder="e.g. 8-10 LPA"
            />
          </Form.Group>

          <Form.Group className="mb-3">
            <Form.Label>Job Description *</Form.Label>
            <Form.Control
              as="textarea"
              rows={6}
              name="job_description"
              value={form.job_description}
              onChange={handleChange}
              isInvalid={!!errors.job_description}
              placeholder="Paste the full job description here..."
            />
            <Form.Control.Feedback type="invalid">{errors.job_description}</Form.Control.Feedback>
          </Form.Group>

          <Form.Group className="mb-3">
            <Form.Label>Date Applied *</Form.Label>
            <Form.Control
              type="date"
              name="date_applied"
              value={form.date_applied}
              onChange={handleChange}
              isInvalid={!!errors.date_applied}
            />
            <Form.Control.Feedback type="invalid">{errors.date_applied}</Form.Control.Feedback>
          </Form.Group>

          <Form.Group className="mb-3">
            <Form.Label>Status</Form.Label>
            <Form.Select name="status" value={form.status} onChange={handleChange}>
              {STATUS_OPTIONS.map((s) => (
                <option key={s} value={s}>{s}</option>
              ))}
            </Form.Select>
          </Form.Group>

          <Form.Group className="mb-4">
            <Form.Label>Notes</Form.Label>
            <Form.Control
              as="textarea"
              rows={3}
              name="notes"
              value={form.notes}
              onChange={handleChange}
              placeholder="Any personal notes..."
            />
          </Form.Group>

          <Button type="submit" variant="primary" disabled={submitting}>
            {submitting ? (
              <>
                <Spinner animation="border" size="sm" className="me-2" />
                Saving...
              </>
            ) : (
              "Save Application"
            )}
          </Button>
        </Form>
      </Card.Body>
    </Card>
  );
}
