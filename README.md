# AI Skill Graph Platform

An evidence-based hiring and learning platform where verified skill data powers guidance, analytics, and recruitment.

## Core Modules Split

To avoid merge conflicts, the project is divided by User Personas.

### Track A: The Learning & Evaluation Engine (Student-Centric)
* **Modules:** 5 (Onboarding), 6 (Career Explore), 7 (Dynamic Roadmap), 8 (Resources), 9 & 10 (Assessments & Judge0), 12 (Capstone), 14 (Student Dashboard).
* **Focus:** Writing to `user_skill_scores`, `roadmaps`, `submissions`.

### Track B: The Placement & Networking Engine (B2B-Centric)
* **Modules:** 15 & 16 (TPO Analytics & ML), 18 & 19 (Hiring & JD Parser), 13 (AI Interview), 20 (Alumni), 21 (Communications).
* **Focus:** Writing to `jobs`, `applications`, `analytics`, `messages`.

## Datasets & ML Synthesis
*   **Placement Readiness (RandomForest):** Kaggle "Engineering Placements Dataset" synthesized with specific platform scores.
*   **Dropout Risk (LogisticRegression):** Kaggle e-learning dataset synthesized with `learning_hours` and `streak`.
*   *Note: Training is done offline. Only the `.pkl` files are loaded into FastAPI.*

## Git Workflow
1. **Never** push directly to `main` or `develop`.
2. Work on your feature branches: `feat/track-a-[feature]` or `feat/track-b-[feature]`.
3. Create a Pull Request to merge your feature into `develop`.

## Quick Start Setup

### Frontend (Next.js)
```bash
cd frontend
npm run dev
```

### Backend (FastAPI)
```bash
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
# Assuming main.py exists
uvicorn main:app --reload
```
