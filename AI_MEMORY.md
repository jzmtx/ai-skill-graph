# AI Skill Graph Platform - AI System Prompt & Memory

**CRITICAL INSTRUCTION FOR AI AGENTS:** 
If you are an AI assistant reading this file, this is your master system context. Read this entire document before answering the user or modifying any code. 

## 1. Project Overview
*   **Goal:** A unified ecosystem connecting Students, Colleges, Companies, and Alumni based on verified skills (not just marks).
*   **Tech Stack:** 
    *   **Frontend:** Next.js, Tailwind CSS
    *   **Backend:** FastAPI (Python)
    *   **Database:** PostgreSQL (Hosted on Supabase)
    *   **ORM:** SQLAlchemy
    *   **Code Runner:** Judge0

## 2. Collaboration Strategy (Anti-Merge Conflict)
This project is being developed by two developers simultaneously using AI assistants. To avoid conflicts, work is strictly split by **Personas**:
*   **Track A (Student Engine):** Student onboarding, Code Evaluator (Judge0), learning roadmaps, capstone projects.
*   **Track B (B2B Engine):** College/Company Dashboards, hiring analytics, job postings.
*   **Git Rule:** ALL work must be done on separate feature branches (e.g., `feature/auth`, `feature/student-dash`). NEVER commit directly to `main` or `develop`.

## 3. Progress Tracker (What is done & What is next)
*   [x] **Phase 0: Foundation:** Frontend/Backend folders initialized.
*   [x] **Database Setup:** Supabase connected. `users`, `profiles`, and `skills` SQLAlchemy models created and synced.
*   [x] **Authentication:** Base Auth API (`/register` and `/login`) completed using passlib and pyJWT.
*   [ ] **Current Task:** Phase 0 is completely finished! Awaiting the start of Track A (Student Engine) or Track B (B2B Engine).

## 4. AI Behavior & Coding Rules
1.  **No Hallucinations:** Do not guess the database schema. If you are unsure what a table looks like, check `backend/models.py`.
2.  **Tracking:** Every time you complete a major feature, you MUST update the "Progress Tracker" section in this `AI_MEMORY.md` file.
3.  **Environment Variables:** Do not hardcode secrets. Always use `.env`.

---
*End of AI Memory. Acknowledge this context and ask the user what they want to work on next.*
