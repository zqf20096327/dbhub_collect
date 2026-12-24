# AttendEase — Classroom Attendance and Analytics Dashboard

A full-stack, role-based **AI-Powered Classroom Attendance & Analytics Platform** built with **React + TypeScript + Vite + Tailwind CSS + Recharts + Monaco Editor**, **Python + Flask Blueprints**, and **MySQL 8+ (3NF)**.

## Project Structure

```text
attendease/
├── backend/
│   ├── app.py                 # Flask application factory & Blueprint registration
│   ├── config.py              # Environment & security configuration
│   ├── db.py                  # MySQL connection pool factory
│   ├── requirements.txt       # Python dependencies
│   ├── middleware/            # Session & role-based auth decorators
│   ├── routes/                # Modular Flask Blueprints (13 route modules)
│   ├── services/              # Auth, SQL Workspace, Explorer, AI Chatbot services
│   ├── utils/                 # bcrypt security & exact attendance recovery math
│   └── tests/                 # Pytest automated integration & security tests
├── database/
│   ├── schema.sql             # 7 core 3NF tables with PK/FK/UNIQUE constraints
│   ├── seed.sql               # Demo faculty, sections, students, courses, attendance
│   ├── init_db.py             # Automated schema + migration + seed initializer
│   └── migrations/            # Operational settings & SQL history tables
├── frontend/                  # React + TypeScript + Vite + Tailwind + Recharts + Monaco
├── docs/
│   └── ARCHITECTURE.md        # Schema, API, and formula documentation
├── .env.example               # Template environment configuration
└── README.md
```

## Demo Login Credentials

| Role | Email | Password | Notes |
|---|---|---|---|
| **Student** | `kalyaniagarawal24@amrita.edu` | `kalyani2024_amrita` | 75% overall (60% OS, 70% ML, 80% UID, 90% DBMS) |
| **Student** | `aditikansal24@amrita.edu` | `aditi2024_amrita` | High attendance (Safe across courses) |
| **Faculty** | `divyanshusinha@amrita.edu` | `divyanshu_amrita` | Teaches DBMS & Machine Learning Basics |
| **Faculty** | `vijaykumarsoni@amrita.edu` | `vijay_amrita` | Teaches User Interface Design & Data Structures |
| **Admin** | `admin@attendease.com` | `admin123` | Full system settings, faculty & analytics access |

## Windows PowerShell Setup & Run Instructions

### 1. Configure Environment
```powershell
cd attendease
Copy-Item .env.example .env
# Edit .env with your MySQL root password and optional GEMINI_API_KEY
```

### 2. Install Backend Dependencies & Initialize MySQL
```powershell
python -m pip install -r backend/requirements.txt
python database/init_db.py
```

### 3. Install Frontend Dependencies
```powershell
cd frontend
npm install
cd ..
```

### 4. Run Automated Backend Tests
```powershell
python -m pytest backend/tests/test_api.py -v
```

### 5. Run the Full-Stack Application
Open two PowerShell terminals inside `attendease`:

**Terminal 1 — Flask Backend (Port 5000):**
```powershell
cd backend
python app.py
```

**Terminal 2 — React Vite Frontend (Port 5173, proxies `/api` to `127.0.0.1:5000`):**
```powershell
cd frontend
npm run dev
```

Open **http://localhost:5173** in your browser.
