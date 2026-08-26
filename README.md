# SafeIntel AI — Industrial Safety Intelligence Platform (SIH26165)
### AI/NLP Engine to Detect Serious Injury & Fatality (SIF) Precursors

An end-to-end industrial safety intelligence platform built to meet the **SIH26165 Standard Operating Procedure (SOP)**. The platform ingests unstructured safety narratives (manual entry, PDF incident sheets, batch CSV logs), extracts high-energy hazard entities and events, detects SIF precursors, computes calibrated hybrid risk scores, provides token-level visual explainability, retrieves historical recurring patterns via semantic vector search, suggests grounded Corrective and Preventive Actions (CAPA), and empowers Safety Officers through a Human-in-the-Loop (HITL) audit workflow.

---

## 🏗️ System Architecture & 10-Stage SOP Alignment

```mermaid
flowchart TD
    A[1. Multi-Modal Ingestion: Text / PDF / CSV] --> B[2. NLP Preprocessing & Normalization]
    B --> C[3. Information Extraction: NER, Events, Unsafe Acts/Conditions]
    C --> D[4. Multi-Label Precursor Classifier: 14 Taxonomy Categories]
    D --> E[5. Calibrated Hybrid Risk Engine: ML + Rules + Severity + Recurrence]
    E --> F[6. Explainability Layer: Evidence Highlighting & Factor Attribution]
    E --> G[7. Semantic Similarity & Trend Recurrence]
    F & G --> H[8. Grounded CAPA Action Recommendations]
    H --> I[9. Safety Officer HITL Review & Approval Workflow]
    I --> J[10. Executive Dashboard, Heatmaps & Critical Alerting]
```

### Key Technical Modules:
1. **Safety Taxonomy Knowledge Base (`backend/taxonomy/taxonomy.py`)**:
   - 14 Standardized SIF precursor categories (LOTO, Machine Guarding, Working at Height, Confined Space, Suspended Loads, Heavy Equipment Struck-By, Electrical Arc Flash, Hazardous Chemicals, Pressure Vessels, Hot Work, Trenching, Stored Energy, PPE, Housekeeping).
   - Deterministic safety-critical rules (zero-tolerance overrides for catastrophic hazard combinations).
   - Grounded CAPA (Corrective and Preventive Action) library.
2. **NLP Extraction Pipeline (`backend/nlp/nlp_pipeline.py`)**:
   - Equipment, worker roles, PPE, locations, and hazardous agent NER.
   - Behavioral unsafe acts vs physical unsafe conditions classification.
   - Exact token offset evidence span locator for explainability highlighting.
3. **Multi-Label ML Classifier (`backend/nlp/precursor_classifier.py`)**:
   - Calibrated TF-IDF + OneVsRest classification across 14 precursor classes.
4. **Calibrated Hybrid Risk Engine (`backend/risk_engine/hybrid_risk_engine.py`)**:
   - Combines $P_{\text{ML}}$ (35%), Critical Rules Boost (35%), Severity/Exposure Context (20%), and Recurrence (10%).
   - Priority banding: `CRITICAL` (0.75–1.00), `HIGH` (0.50–0.74), `MEDIUM` (0.25–0.49), `LOW` (0.00–0.24).
5. **Semantic Similarity & Recurrence Engine (`backend/nlp/similarity_engine.py`)**:
   - Cosine similarity vector search over historical incident database to detect recurring equipment/process hazard patterns.
6. **FastAPI Backend Server (`backend/main.py`)**:
   - REST endpoints for real-time analysis, submission, filtering, review status mutation, dashboard analytics, and CSV/PDF batch ingestion.
7. **Modern React + Vite + Tailwind CSS Frontend (`frontend/`)**:
   - Executive Safety Dashboard (KPIs, SIF trajectory, precursor distribution, department risk heatmap matrix, recurring equipment leaderboard).
   - Live AI Analyzer with real-time token highlighting and one-click benchmark test scenario loaders.
   - Incident Explorer with multi-attribute filtering and Safety Officer review modal.
   - SIF Taxonomy & Deterministic Rules interactive guide.
   - PDF/CSV batch document drag-and-drop uploader with downloadable CSV template.

---

## 🚀 Quickstart Guide

### 1. Requirements
- Python 3.10+
- Node.js v18+ / npm

### 2. Launching Both Backend & Frontend
Run the all-in-one launcher from the project root:
```bash
python start_servers.py
```
Or start each service separately:

#### Start FastAPI Backend:
```bash
python run_backend.py
```
* Backend API & Swagger Docs: [http://localhost:8000/docs](http://localhost:8000/docs)

#### Start React Frontend:
```bash
cd frontend
npm run dev
```
* Web Dashboard: [http://localhost:5173](http://localhost:5173)

---

## 🧪 Running Automated Tests
Run the comprehensive 8-stage pipeline test suite:
```bash
python test_pipeline.py
```

---

## 📋 API Endpoints Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/incidents/analyze` | Real-time NLP parsing and hybrid risk calculation for raw text |
| `POST` | `/api/incidents/submit` | Ingest and store new incident report |
| `GET` | `/api/incidents` | List, search, and filter incidents by priority, SIF, site, department |
| `GET` | `/api/incidents/{id}` | Detailed incident report with evidence spans and CAPA recommendations |
| `PATCH` | `/api/incidents/{id}/review` | Safety officer HITL audit workflow (Approve / Modify / Reject) |
| `GET` | `/api/analytics/dashboard` | Executive KPIs, SIF distribution, monthly trends, department heatmaps |
| `GET` | `/api/taxonomy` | Fetch 14 precursor taxonomies, deterministic rules, and demo presets |
| `POST` | `/api/incidents/batch-upload` | Ingest batch incident logs via CSV or PDF upload |
