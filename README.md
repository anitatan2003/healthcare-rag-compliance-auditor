# Healthcare RAG Compliance Auditor

A Streamlit web application powered by Python and Gemini 2.5 Flash that extracts regulatory risks, coverage exclusions, and patient privacy requirements from healthcare policy PDFs.

## Features
- **PDF Text Ingestion:** Parses multi-page healthcare policy documents with `pypdf`.
- **Audit Lenses:** Includes pre-built compliance queries (out-of-pocket costs, emergency room rules, patient privacy protocols) plus custom query support.
- **Anti-Hallucination Guardrails:** Enforces document-only grounding, explicit "INFORMATION NOT FOUND" fallback behavior, and verbatim text citations for every finding.

## Run Locally