"use client";

import { useState } from "react";
import { scholarshipInputSchema, formatZodError } from "@/lib/schemas";

const INITIAL = {
  name: "",
  url: "",
  organizationName: "",
  description: "",
  amount: "",
  deadline: "",
  eligibility: "",
  contactEmail: "",
  applicationProcess: "",
};

export default function VerificationForm({ onResult }) {
  const [form, setForm] = useState(INITIAL);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const update = (field, value) =>
    setForm((prev) => ({ ...prev, [field]: value }));

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");

    // Validate form fields with Zod schema
    const validation = scholarshipInputSchema.safeParse(form);
    if (!validation.success) {
      setError(formatZodError(validation.error));
      return;
    }

    setLoading(true);
    try {
      const res = await fetch("/api/verify", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(validation.data),
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.error || "Verification failed");
      }
      onResult(data);
    } catch (err) {
      setError(err.message || "Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <div className="form-grid">
        {/* Row 1 */}
        <div className="form-group">
          <label className="form-label">Scholarship Name *</label>
          <input
            className="form-input"
            placeholder="e.g. National Merit Scholarship"
            value={form.name}
            onChange={(e) => update("name", e.target.value)}
          />
        </div>

        <div className="form-group">
          <label className="form-label">Website URL</label>
          <input
            className="form-input"
            placeholder="https://example.com/scholarship"
            value={form.url}
            onChange={(e) => update("url", e.target.value)}
          />
        </div>

        {/* Row 2 */}
        <div className="form-group">
          <label className="form-label">Organization Name</label>
          <input
            className="form-input"
            placeholder="Sponsoring organization"
            value={form.organizationName}
            onChange={(e) => update("organizationName", e.target.value)}
          />
        </div>

        <div className="form-group">
          <label className="form-label">Contact Email</label>
          <input
            className="form-input"
            type="email"
            placeholder="contact@organization.com"
            value={form.contactEmail}
            onChange={(e) => update("contactEmail", e.target.value)}
          />
        </div>

        {/* Row 3 */}
        <div className="form-group">
          <label className="form-label">Award Amount</label>
          <input
            className="form-input"
            placeholder="₹20,000 / $5,000"
            value={form.amount}
            onChange={(e) => update("amount", e.target.value)}
          />
        </div>

        <div className="form-group">
          <label className="form-label">Deadline</label>
          <input
            className="form-input"
            placeholder="March 31, 2026"
            value={form.deadline}
            onChange={(e) => update("deadline", e.target.value)}
          />
        </div>

        {/* Full-width textareas */}
        <div className="form-group full-width">
          <label className="form-label">Description</label>
          <textarea
            className="form-textarea"
            rows={4}
            placeholder="Paste the scholarship description here…"
            value={form.description}
            onChange={(e) => update("description", e.target.value)}
          />
        </div>

        <div className="form-group full-width">
          <label className="form-label">Eligibility Requirements</label>
          <textarea
            className="form-textarea"
            rows={3}
            placeholder="Who is eligible to apply?"
            value={form.eligibility}
            onChange={(e) => update("eligibility", e.target.value)}
          />
        </div>

        <div className="form-group full-width">
          <label className="form-label">Application Process</label>
          <textarea
            className="form-textarea"
            rows={4}
            placeholder="How do you apply? What do they ask for?"
            value={form.applicationProcess}
            onChange={(e) => update("applicationProcess", e.target.value)}
          />
        </div>
      </div>

      {error && (
        <p style={{ color: "var(--accent-red)", marginTop: 12, fontSize: "0.875rem" }}>
          ⚠️ {error}
        </p>
      )}

      <div style={{ marginTop: 24, display: "flex", gap: 12 }}>
        <button type="submit" className="btn btn-primary" disabled={loading}>
          {loading ? (
            <>
              <span className="spinner" /> Analyzing…
            </>
          ) : (
            <>🔍 Analyze Scholarship</>
          )}
        </button>
        <button
          type="button"
          className="btn btn-ghost"
          onClick={() => setForm(INITIAL)}
          disabled={loading}
        >
          Clear
        </button>
      </div>
    </form>
  );
}
