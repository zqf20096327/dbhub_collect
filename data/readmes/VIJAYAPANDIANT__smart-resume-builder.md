# 📄 Smart Resume Builder with AI ATS Checker

![Deployed on Vercel](https://img.shields.io/badge/Deployed%20on-Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![Node Version](https://img.shields.io/badge/v18+-brightgreen?style=for-the-badge)
![React](https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8E75C2?style=for-the-badge&logo=googlegemini&logoColor=white)

---

**Smart Resume Builder** is a full-stack web application that enables job seekers to **build professional resumes with live preview, evaluate ATS compatibility using Google Gemini 2.5 Flash, tailor applications to specific job descriptions, and export print-ready PDFs**. Built with **React 18**, **Express.js**, **PostgreSQL (`pg`)**, and the **Google GenAI SDK (`@google/genai`)**, and deployed on **Vercel**.

---

## 📋 Table of Contents

1. [Overview](#-overview)
2. [Live Demo](#-live-demo)
3. [Screenshots](#-screenshots)
4. [Features](#-features)
5. [How ATS Scoring Works](#-how-ats-scoring-works)
6. [Architecture Diagram](#-architecture-diagram)
7. [Tech Stack](#-tech-stack)
8. [Project Structure](#-project-structure)
9. [Getting Started](#-getting-started)
10. [Environment Variables](#-environment-variables)
11. [API Reference](#-api-reference)
12. [Deployment Guide](#-deployment-guide)
13. [Limitations & Disclaimers](#-limitations--disclaimers)
14. [Contributing](#-contributing)

---

## 🔍 Overview

**Smart Resume Builder** brings resume authoring, management, and AI-assisted feedback into a single workflow:

- **Build & Preview**: Author multi-step resumes (Template selection, Personal Info, Education, Experience, Skills, and Projects) with a side-by-side live preview across 5 templates (`modern`, `minimal`, `professional`, `creative`, `executive`).
- **Import with AI**: Upload an image of an existing resume to pre-fill form sections automatically using Gemini Vision.
- **Analyze ATS Compatibility**: Upload a resume image to receive an estimated ATS score (`0–100`), summary, strengths, weaknesses, and actionable recommendations.
- **Tailor for Roles**: Match a saved resume against a target job description to view matching keywords, keyword gaps, bullet-point tips, and a tailored cover letter.
- **Manage & Export**: Store resumes in PostgreSQL behind JWT authentication and export PDFs client-side using `html2pdf.js`.

---

## 🌐 Live Demo

> 🚀 **[View the Live App on Vercel →](https://smart-resume-builder-a1ej.vercel.app)**
>
> 📦 **Repository:** [github.com/VIJAYAPANDIANT/Smart-Resume-Builder](https://github.com/VIJAYAPANDIANT/Smart-Resume-Builder)

---

## 📸 Screenshots

### Landing Page
*Hero page (`Home.jsx`) introducing the builder, AI suggestions, ATS optimization, and PDF templates. (Note: in `frontend/src/App.jsx`, `/` currently redirects to `/login` by default.)*

![Landing Page](docs/screenshots/landing-page.png)

### Personal Dashboard
*Manage saved resumes, inspect stored ATS scores, quick-download PDFs, delete drafts, or jump back into editing.*

![Dashboard](docs/screenshots/dashboard.png)

### Resume Builder (Split-Screen Editor)
*Guided 6-step form editor paired with real-time updates on the right pane.*

![Resume Builder](docs/screenshots/resume-builder.png)

### Live Preview
*High-fidelity live template rendering with instant PDF export controls.*

![Live Preview](docs/screenshots/live-preview.png)

### AI ATS Analysis
*ATS Checker results showing the estimated score gauge, profile summary, strengths, weaknesses, and recommendations.*

![ATS Analysis](docs/screenshots/ats-analysis.png)

---

## ✨ Features

### 1. 📝 Interactive Resume Builder (`/builder`, `/builder/:id`)
- **6-Step Guided Workflow**: Template, Personal Info, Education, Experience, Skills, and Projects.
- **5 Built-in Templates**: `modern`, `minimal`, `professional`, `creative`, and `executive`.
- **Real-Time Live Preview**: Side-by-side preview updates immediately as you type.
- **Magic AI Import**: Upload an image of an existing resume (`POST /api/ai/parse`) to extract structured JSON fields directly into the form.

### 2. 🤖 AI-Powered ATS Checker (`/ats-checker`)
- Upload an image/screenshot of any resume (`image/*`).
- Analyzed by **Google Gemini 2.5 Flash** (`@google/genai`).
- Returns an **ATS score (0–100)** with color-coded rating (**Excellent** `>= 80`, **Good** `60–79`, **Needs Work** `< 60`) plus **Strengths**, **Weaknesses**, and **Recommendations**.

### 3. 🎯 AI Job Tailor (`/job-tailor`)
- Select any saved resume and paste a target job title, company name, and job description.
- Returns a **Job Match Score (`0–100%`)**, **Matching Skills & Keywords**, **Missing Keywords (Gaps)**, **Resume Tailoring Recommendations**, and a **Generated Cover Letter** with one-click copy.

### 4. 🖨️ PDF Export
- Export resumes directly from the **Live Preview** pane or via quick-download on the **Dashboard** using `html2pdf.js`.

### 5. 🎨 Responsive UI & Dark Mode
- Styled with **Tailwind CSS** (`glass` cards and custom gradient controls).
- Persistent **Light / Dark Mode** toggle via `ThemeContext`.
- Smooth page and step transitions powered by **Framer Motion**.

### 6. 🔐 JWT Authentication & Personal Dashboard (`/dashboard`)
- Stateless JWT authentication (`x-auth-token` header, 7-day expiry) with passwords hashed via **bcryptjs** (12 salt rounds).
- `PrivateRoute` protects `/dashboard`, `/builder`, `/builder/:id`, `/ats-checker`, and `/job-tailor`.
- Public routes: `/login`, `/register`, `/help` (with `/` currently redirecting to `/login` in `App.jsx`).

### 7. 💬 Help Center (`/help`)
- Guides for building resumes, ATS optimization, and direct WhatsApp & Email support links.

---

## 🧠 How ATS Scoring Works

This application uses **both image-based multimodal analysis and structured text analysis**, depending on which feature you use:

| Feature / Endpoint | Input Type | How Gemini Evaluates It |
|---|---|---|
| **ATS Checker UI** (`/ats-checker` → `POST /api/ai/analyze-ats-image`) | **Uploaded resume image** (`image/*` via Multer memory buffer) | **Both visual layout + extracted text:** Gemini 2.5 Flash receives the base64 image (`inlineData`), extracts the text from the image, and simultaneously evaluates visual layout/ATS readability (e.g., multi-column traps, blocking icons), content quality (quantified achievements, action verbs), and section coverage to produce a `0–100` score and feedback. |
| **Magic AI Import** (`Builder` → `POST /api/ai/parse`) | **Uploaded resume image** (`image/*`) | Gemini 2.5 Flash Vision extracts text from the image and maps it into structured resume JSON (`personalInfo`, `education`, `experience`, `skills`, `projects`). |
| **AI Job Tailor** (`/job-tailor` → `POST /api/ai/tailor`) | **Structured resume text (JSON)** from PostgreSQL + job description | Gemini compares your saved resume text against the target job description to calculate a `matchScore` (`0–100`), matching keywords, missing keyword gaps, edit tips, and a cover letter. |
| **Keyword ATS Score API** (`POST /api/ai/ats-score`) | **Structured resume text (JSON)** + `targetKeywords[]` | Backend API endpoint that scores structured resume JSON against a target keyword list (`0–100`) with a brief explanation. |

> **Summary:** The interactive **ATS Checker page** analyzes **uploaded resume images** by performing text extraction and visual layout inspection together via Gemini 2.5 Flash Vision, whereas **AI Job Tailor** and `/api/ai/ats-score` analyze **structured text (JSON)** data directly.

---

## 🏗️ Architecture Diagram

```mermaid
flowchart LR
    U["User Browser"] --> R["React 18 Frontend (Vite + Tailwind CSS)"]
    R -->|"PDF Export (Client-Side)"| PDF["html2pdf.js"]
    R -->|"REST API + x-auth-token JWT (Axios)"| E["Express.js API Server (backend/server.js & api/index.js)"]
    E -->|"Auth & Ownership Checks"| MW["JWT Middleware (auth.js) + bcryptjs"]
    E -->|"Memory Image Upload"| M["Multer (memoryStorage)"]
    E -->|"SQL Pool (pg)"| DB[("PostgreSQL Database (users & resumes JSONB)")]
    E -->|"Multimodal Vision & Text Prompts (@google/genai)"| G["Google Gemini 2.5 Flash API"]
    M -->|"Base64 Image Buffer"| G
```

### Request Flow
1. **React (`frontend/src/services/api.js`)** attaches the stored JWT token in the `x-auth-token` header and sends requests to **Express (`VITE_API_BASE_URL`)**.
2. **Express (`backend/server.js`)** applies `cors`, `helmet`, `morgan`, lazy PostgreSQL pool initialization (`initDb`), and routes requests to `/api/auth`, `/api/resumes`, or `/api/ai`.
3. **PostgreSQL (`pg`)** stores user credentials (`users`) and structured resume documents (`resumes` with `JSONB` columns for `personalInfo`, `education`, `experience`, `skills`, `projects`, and `aiSuggestions`).
4. **Google Gemini 2.5 Flash (`@google/genai`)** handles multimodal image analysis (`/analyze-ats-image`, `/parse`) and text-based reasoning (`/tailor`, `/suggestions`, `/ats-score`).

---

## 💻 Tech Stack

### Frontend (`frontend/package.json`)
| Technology | Version | Purpose |
|---|---|---|
| **React** | `^18.3.1` | UI Framework |
| **Vite** | `^5.3.1` | Bundler & Dev Server |
| **Tailwind CSS** | `^3.4.4` | Utility-First Styling & Dark Mode |
| **Framer Motion** | `^11.2.10` | Animations & Transitions |
| **Lucide React** | `^0.395.0` | Icon Library |
| **html2pdf.js** | `^0.10.1` | Client-Side PDF Export |
| **React Router DOM** | `^6.23.1` | Client-Side Routing & `PrivateRoute` Guards |
| **Axios** | `^1.7.2` | HTTP Client with JWT Request Interceptor |

### Backend (`backend/package.json`)
| Technology | Version | Purpose |
|---|---|---|
| **Node.js** | `>=18` | Runtime Environment |
| **Express.js** | `^4.19.2` | Web Server & REST API |
| **PostgreSQL (`pg`)** | `^8.21.0` | PostgreSQL Connection Pool & Queries |
| **Google GenAI SDK (`@google/genai`)** | `^1.46.0` | Google Gemini 2.5 Flash Integration |
| **Multer** | `^2.1.1` | In-Memory Multipart Image Upload |
| **jsonwebtoken** | `^9.0.2` | JWT Token Signing & Verification |
| **bcryptjs** | `^2.4.3` | Password Hashing |
| **Helmet** | `^7.1.0` | HTTP Security Headers |
| **Morgan** | `^1.10.0` | HTTP Request Logging |
| **CORS** | `^2.8.5` | Cross-Origin Resource Sharing |
| **dotenv** | `^16.4.5` | Environment Variable Loader |

---

## 📂 Project Structure

```text
📦 Smart-Resume-Builder/
├── 📁 api/
│   ├── 📄 index.js                # Vercel serverless entry point exporting Express app
│   └── 📄 test.js                 # Standalone Vercel health check handler
├── 📁 backend/                    # Express.js API Server
│   ├── 📁 config/
│   │   └── 📄 db.js               # PostgreSQL connection pool (pg) & schema auto-initialization
│   ├── 📁 controllers/
│   │   ├── 📄 authController.js   # Register, Login, and authenticated user profile logic
│   │   ├── 📄 resumeController.js # Resume CRUD operations via PostgreSQL models
│   │   └── 📄 aiController.js     # Google Gemini 2.5 Flash handlers (ATS, parse, tailor, suggestions)
│   ├── 📁 middleware/
│   │   └── 📄 auth.js             # JWT verification middleware (reads x-auth-token)
│   ├── 📁 models/
│   │   ├── 📄 User.js             # PostgreSQL User queries & bcrypt password helpers
│   │   └── 📄 Resume.js           # PostgreSQL Resume CRUD queries
│   ├── 📁 routes/
│   │   ├── 📄 authRoutes.js       # POST /api/auth/register, /login & GET /api/auth/user
│   │   ├── 📄 resumeRoutes.js     # GET/POST/PUT/DELETE /api/resumes
│   │   └── 📄 aiRoutes.js         # POST /api/ai/suggestions, /ats-score, /analyze-ats-image, /parse, /tailor
│   ├── 📄 package.json            # Backend dependencies (pg, @google/genai, express, etc.)
│   ├── 📄 schema.sql              # PostgreSQL DDL schema (users & resumes tables)
│   ├── 📄 server.js               # Express app setup, middleware, and server startup
│   └── 📄 vercel.json             # Vercel serverless deployment configuration for backend
├── 📁 docs/
│   └── 📁 screenshots/            # UI screenshots embedded in README.md
├── 📁 frontend/                   # React 18 + Vite UI
│   ├── 📁 src/
│   │   ├── 📁 components/
│   │   │   ├── 📄 Navbar.jsx      # Sticky top navigation bar & dark mode toggle
│   │   │   └── 📄 ResumePreview.jsx # Live multi-template resume preview & PDF export
│   │   ├── 📁 context/
│   │   │   ├── 📄 AuthContext.jsx # Auth state, JWT persistence, login/register/logout
│   │   │   └── 📄 ThemeContext.jsx# Light / Dark mode context
│   │   ├── 📁 pages/
│   │   │   ├── 📄 Home.jsx        # Landing page component
│   │   │   ├── 📄 Login.jsx       # Login form (public)
│   │   │   ├── 📄 Register.jsx    # Registration form (public)
│   │   │   ├── 📄 Dashboard.jsx   # Saved resumes dashboard (protected)
│   │   │   ├── 📄 Builder.jsx     # 6-step resume builder + live preview (protected)
│   │   │   ├── 📄 ATSChecker.jsx  # Image-based AI ATS checker (protected)
│   │   │   ├── 📄 JobTailor.jsx   # Job match analysis & cover letter generator (protected)
│   │   │   └── 📄 Help.jsx        # Help center & support links (public)
│   │   ├── 📁 services/
│   │   │   └── 📄 api.js          # Axios instance configured with VITE_API_BASE_URL & x-auth-token
│   │   ├── 📄 App.jsx             # React Router routes & PrivateRoute guards
│   │   ├── 📄 index.css           # Tailwind CSS layers & custom utility classes
│   │   └── 📄 main.jsx            # React DOM entry point
│   ├── 📄 .env.development        # Local API URL (http://localhost:8001/api)
│   ├── 📄 package.json            # Frontend dependencies
│   ├── 📄 tailwind.config.js      # Tailwind CSS configuration & primary palette
│   ├── 📄 vercel.json             # Frontend Vercel build configuration
│   └── 📄 vite.config.js          # Vite configuration
├── 📄 package.json                # Root start script
├── 📄 vercel.json                 # Root Vercel rewrites (/api/* -> api/index.js)
└── 📄 README.md
```

---

## 🚀 Getting Started

### Prerequisites
- **Node.js v18+** installed
- A **Google Gemini API Key** ([get one from Google AI Studio](https://aistudio.google.com/))
- A **PostgreSQL database** (local PostgreSQL instance or hosted Postgres such as Neon, Render, or Supabase PostgreSQL)

### 1. Clone the Repository

```bash
git clone https://github.com/VIJAYAPANDIANT/Smart-Resume-Builder.git
cd Smart-Resume-Builder
```

### 2. Backend Setup

```bash
cd backend
npm install
```

Create a `.env` file in `backend/` (see [Environment Variables](#-environment-variables)), then start the API server:

```bash
npm start
# PostgreSQL Database Connected Successfully
# Database tables verified/initialized successfully.
# Server started on port 8001
```

On startup, `backend/config/db.js` automatically runs `backend/schema.sql` (`CREATE TABLE IF NOT EXISTS ...`) to ensure the `users` and `resumes` tables exist.

### 3. Frontend Setup

Open a **new terminal**:

```bash
cd frontend
npm install
npm run dev
# App starts on http://localhost:5173
```

`frontend/.env.development` already configures `VITE_API_BASE_URL=http://localhost:8001/api` for local development. Open **[http://localhost:5173](http://localhost:5173)** in your browser.

---

## 🔑 Environment Variables

### Backend (`backend/.env`)

```env
# Server Port
PORT=8001

# Authentication — use a long, random secret string
JWT_SECRET=your_super_secret_jwt_key_here

# Google Gemini API Key — required for all AI endpoints
GEMINI_API_KEY=your_gemini_api_key_here

# PostgreSQL Connection String
DATABASE_URL=postgresql://username:password@localhost:5432/postgres
```

### Frontend (`frontend/.env` / `frontend/.env.development`)

```env
# Development (frontend/.env.development)
VITE_API_BASE_URL=http://localhost:8001/api

# Production (frontend/.env or Vercel dashboard)
VITE_API_BASE_URL=https://your-backend-api.example.com/api
```

> ⚠️ **Never commit `.env` files containing real secrets.** All `.env*` files are excluded in `.gitignore` (except the local dev template `.env.development`).

---

## 📡 API Reference

All protected routes require the header:
```text
x-auth-token: <your_jwt_token>
```

### Health Check
| Method | Endpoint | Auth | Description |
|--------|----------|:----:|-------------|
| `GET` | `/api/health` | ❌ | Verify API server uptime |

### 🔐 Auth — `/api/auth`

| Method | Endpoint | Auth | Body | Description |
|--------|----------|:----:|------|-------------|
| `POST` | `/api/auth/register` | ❌ | `{ email, password }` | Register a new user and return JWT (`{ token }`) |
| `POST` | `/api/auth/login` | ❌ | `{ email, password }` | Authenticate user and return JWT (`{ token }`) |
| `GET` | `/api/auth/user` | ✅ | *None* | Get the authenticated user's profile (`id`, `email`) |

### 📄 Resumes — `/api/resumes`

| Method | Endpoint | Auth | Description |
|--------|----------|:----:|-------------|
| `GET` | `/api/resumes` | ✅ | Get all resumes for the logged-in user (sorted by `updatedAt` desc) |
| `POST` | `/api/resumes` | ✅ | Save a new resume |
| `GET` | `/api/resumes/:id` | ✅ | Get a single resume by ID |
| `PUT` | `/api/resumes/:id` | ✅ | Update an existing resume |
| `DELETE` | `/api/resumes/:id` | ✅ | Delete a resume by ID |

### 🤖 AI — `/api/ai`

| Method | Endpoint | Auth | Body / Payload | Description |
|--------|----------|:----:|----------------|-------------|
| `POST` | `/api/ai/suggestions` | ✅ | `{ resumeData }` | Analyze structured resume JSON and return 5–7 improvement suggestions |
| `POST` | `/api/ai/ats-score` | ✅ | `{ resumeData, targetKeywords: [] }` | Score structured resume JSON against target keywords (`{ score, explanation }`) |
| `POST` | `/api/ai/analyze-ats-image` | ✅ | `FormData: { resumeImage: File }` | Analyze an uploaded resume image via Gemini Vision for ATS score, summary, and feedback |
| `POST` | `/api/ai/parse` | ✅ | `FormData: { resumeImage: File }` | Extract structured JSON resume fields from an uploaded resume image |
| `POST` | `/api/ai/tailor` | ✅ | `{ resumeId, jobDescription, jobTitle, companyName }` | Compare a saved resume against a job listing and return match score, gaps, tips, and cover letter |

**Example `POST /api/ai/analyze-ats-image` Response:**
```json
{
  "score": 86,
  "summary": "Strong, well-structured engineering resume with clear impact metrics and readable hierarchy.",
  "feedback": {
    "strengths": [
      "Clean single-column content hierarchy that automated parsers can extract accurately.",
      "Quantified engineering impact across experience bullets."
    ],
    "weaknesses": [
      "Two-column sidebar layout in decorative templates may reorder text in legacy ATS parsers."
    ],
    "recommendations": [
      "Add specific testing and cloud keywords matching target job listings."
    ]
  }
}
```

---

## ☁️ Deployment Guide

### Frontend → Vercel
1. Push your fork/repository to GitHub.
2. In [Vercel](https://vercel.com), import `VIJAYAPANDIANT/Smart-Resume-Builder` (or your fork).
3. Set **Root Directory** to `frontend`.
4. Add the environment variable `VITE_API_BASE_URL` pointing to your deployed backend `/api` URL.
5. Deploy (`npx vite build`, output directory `dist`).

### Backend → Vercel Serverless or Render / Railway
- **Option A — Vercel (`backend/vercel.json` or root `vercel.json` via `api/index.js`)**:
  - Set `JWT_SECRET`, `GEMINI_API_KEY`, and `DATABASE_URL` in the Vercel project environment variables.
- **Option B — Render / Railway (`backend/` as Root Directory)**:
  - Build command: `npm install`
  - Start command: `node server.js`
  - Set `PORT`, `JWT_SECRET`, `GEMINI_API_KEY`, and `DATABASE_URL`.

---

## ⚠️ Limitations & Disclaimers

- **ATS Scores Are Estimates, Not Guarantees:** All ATS scores (`0–100`) and job match percentages are **AI-generated estimates** produced by Google Gemini 2.5 Flash. They are **not guarantees** of actual performance, parsing behavior, keyword ranking, or shortlisting outcomes in real-world Applicant Tracking Systems (such as Workday, Greenhouse, Lever, Taleo, or iCIMS).
- **LLM Output Variability:** Because analysis relies on generative AI, numerical scores and phrasing may vary slightly across repeated runs on the same resume.
- **Image-Only Upload for ATS Checker & AI Import:** `/ats-checker` and Magic AI Import (`/api/ai/parse`) currently accept image files (`image/*`) via `FormData`; resumes saved as `.pdf` or `.docx` must be converted or screenshotted as an image before uploading to those tools.
- **Review AI Content Before Submitting:** Always verify AI-extracted resume details, tailoring suggestions, and generated cover letters for accuracy before sending job applications.
- **Document Export Support:** PDF export is active via `html2pdf.js`. The DOCX download button in `ResumePreview.jsx` is currently a UI placeholder without an export handler wired.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the repository: [VIJAYAPANDIANT/Smart-Resume-Builder](https://github.com/VIJAYAPANDIANT/Smart-Resume-Builder)
2. Create your feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m "Add my feature"`
4. Push to your branch: `git push origin feature/my-feature`
5. Open a [Pull Request](https://github.com/VIJAYAPANDIANT/Smart-Resume-Builder/pulls) or report bugs in [Issues](https://github.com/VIJAYAPANDIANT/Smart-Resume-Builder/issues)

---

> *"Your resume is not just a document — it's the blueprint of your professional journey. Build it with purpose, design it with care, and let it open the doors to your future."*
