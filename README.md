# 🤖 AI Job Application Tracker Agent

A beginner-friendly, resume-worthy full-stack project that helps job seekers track
their job applications, powered by an **Agentic AI workflow** built with **LangGraph**.

Track your applications, and let an AI agent automatically:
- Summarize job descriptions
- Extract required skills
- Compare them against your own skills
- Write a personalized cover letter
- Draft a follow-up email
- Recommend your next action
- Build an interview preparation checklist

---

## 🧱 Tech Stack

| Layer      | Technology                          |
|------------|--------------------------------------|
| Frontend   | React + React-Bootstrap             |
| Backend    | FastAPI (Python)                    |
| Database   | SQLite                              |
| ORM        | SQLAlchemy                          |
| AI Agent   | LangGraph + LangChain               |
| LLM        | Google Gemini (or OpenAI, switchable) |

---

## 📁 Folder Structure

```
job-tracker/
├── backend/
│   ├── agent/
│   │   ├── graph.py         # LangGraph agent workflow (the "brain")
│   │   ├── llm.py           # Connects to Gemini/OpenAI
│   │   └── prompts.py       # All AI prompt templates
│   ├── routers/
│   │   ├── applications.py  # CRUD endpoints for applications
│   │   ├── ai.py            # /analyze, /cover-letter, /follow-up endpoints
│   │   └── dashboard.py     # Dashboard stats + skills endpoints
│   ├── database.py          # SQLAlchemy engine/session setup
│   ├── models.py            # Database tables (Application, AIReport, UserSkill)
│   ├── schemas.py           # Pydantic request/response shapes
│   ├── crud.py              # Reusable database operations
│   ├── main.py               # FastAPI app entry point
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── public/
│   │   └── index.html
│   └── src/
│       ├── api/api.js        # All API calls to the backend, in one place
│       ├── components/Navbar.jsx
│       ├── pages/
│       │   ├── Home.jsx
│       │   ├── Dashboard.jsx
│       │   ├── AddJob.jsx
│       │   ├── ApplicationList.jsx
│       │   ├── ApplicationDetails.jsx
│       │   ├── AIAnalysis.jsx
│       │   └── Settings.jsx
│       ├── App.jsx            # Routes
│       └── index.js           # React entry point
│
└── README.md (this file)
```

---

## 🚀 How to Run the Project

### 1. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Copy the example env file and add your real API key
cp .env.example .env
# Edit .env and paste your GEMINI_API_KEY
# (Get a free key at https://aistudio.google.com/app/apikey)

uvicorn main:app --reload
```

The backend will run at **http://localhost:8000**
Interactive API docs are auto-generated at **http://localhost:8000/docs**

### 2. Frontend Setup

Open a new terminal:

```bash
cd frontend
npm install
npm start
```

The frontend will run at **http://localhost:3000**

### 3. Using the App

1. Go to **Settings** and add a few of your own skills (e.g. Python, React).
2. Go to **Add Job** and paste in a real job description.
3. Open the application's **Details** page and click **"Run AI Agent Analysis"**.
4. View the results on the **AI Analysis** page: summary, skill gaps, cover letter,
   follow-up email, next action, and interview checklist.
5. Check the **Dashboard** to see your application counts update.

---

## 🔌 API Endpoints

| Method | Endpoint                       | Description                          |
|--------|----------------------------------|---------------------------------------|
| POST   | `/applications/`                | Create a new application              |
| GET    | `/applications/`                | List all applications                 |
| GET    | `/applications/{id}`            | Get one application                   |
| PUT    | `/applications/{id}`            | Update an application                 |
| DELETE | `/applications/{id}`            | Delete an application                 |
| POST   | `/analyze`                       | Run the full AI agent workflow        |
| POST   | `/cover-letter`                 | Regenerate just the cover letter      |
| POST   | `/follow-up`                    | Regenerate just the follow-up email   |
| GET    | `/ai-report/{application_id}`   | Get the saved AI report               |
| GET    | `/dashboard`                    | Get dashboard stat counts             |
| GET    | `/skills`                        | List user's skills                    |
| POST   | `/skills`                        | Add a skill                           |
| DELETE | `/skills/{id}`                  | Remove a skill                        |

---

## 🗄️ Database Tables

- **applications** — company, job title, description, status, dates, notes, etc.
- **ai_reports** — one row per application, storing every AI-generated output.
- **user_skills** — the skills the user has, used for skill-gap comparison.

---

## 🧠 What Makes This "Agentic AI"?

Most AI features are a single prompt → single response. This project is
**agentic** because it's a **multi-step, stateful workflow** where each step:

1. Has a clear, single responsibility (summarize, extract skills, compare, etc.)
2. Passes its output forward as input to the next step (shared state)
3. Runs autonomously in sequence without a human approving each step
4. Combines multiple AI calls into one coherent "job search assistant" outcome

This is different from just calling an LLM once — the agent reasons through a
**pipeline of sub-tasks**, similar to how a human career coach would work
through a job description step by step.

---

## 🔗 LangGraph Workflow

```
       ┌────────────┐
       │  summarize │
       └─────┬──────┘
             ▼
     ┌───────────────┐
     │ extract_skills│
     └───────┬───────┘
             ▼
     ┌───────────────┐
     │ compare_skills│
     └───────┬───────┘
             ▼
  ┌───────────────────────┐
  │ generate_cover_letter  │
  └───────────┬───────────┘
              ▼
   ┌────────────────────┐
   │ generate_follow_up  │
   └──────────┬──────────┘
              ▼
 ┌───────────────────────────┐
 │ recommend_next_action      │
 └────────────┬───────────────┘
              ▼
     ┌────────────────┐
     │ build_checklist │
     └────────┬────────┘
              ▼
            END
```

Each box is a **node** in `backend/agent/graph.py`. The shared `AgentState`
dictionary flows through every node, growing richer at each step, until the
final state contains the complete AI report.

---

## 🔮 Future Improvements

- Add authentication (multi-user support with login)
- Let the agent browse the job link itself to auto-fill the job description
- Add a resume-matching score using embeddings/vector similarity
- Add email reminders for follow-ups (via a scheduler like APScheduler)
- Deploy backend (Render/Railway) + frontend (Vercel/Netlify) for a live demo link
- Add unit tests for CRUD operations and the agent graph
- Let the agent re-run only the nodes that changed (partial re-analysis)

---

## 📌 Resume Bullet (example)

> Built a full-stack AI Job Application Tracker using React, FastAPI, SQLAlchemy,
> and LangGraph, featuring an autonomous multi-step AI agent that analyzes job
> descriptions, identifies skill gaps, and generates personalized cover letters
> and follow-up emails.
