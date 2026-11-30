# 🤖 AI Resume Analyzer

An AI-powered web application that analyzes resumes against a target job role and provides actionable insights to help candidates improve their resumes and better align their skills with job requirements.

## 🚀 Live Demo

**Live Application:**
https://ai-resume-analyzer-jade-three.vercel.app/

## 📌 Overview

**AI Resume Analyzer** is a full-stack web application designed to simplify the resume-review process using Artificial Intelligence.

Users can upload their resume, specify a target job role, and receive an AI-generated analysis covering:

* ✅ Relevant skills
* ❌ Missing skills
* 📊 Skill gaps
* 🧭 Personalized learning roadmap
* 🎯 Role-specific recommendations

The goal is to provide candidates with practical feedback instead of simply giving a generic resume score.

## ✨ Features

### 🔐 User Authentication

* User registration and login
* Secure session-based authentication
* User-specific resume analysis history

### 📄 Resume Analysis

* Upload resumes for analysis
* Supports common resume document formats
* Extracts relevant information from the uploaded resume

### 🧠 AI-Powered Analysis

The application analyzes the resume according to the selected target role and generates:

* Relevant technical skills
* Missing skills
* Identified skill gaps
* Recommended learning roadmap
* Role-specific improvement suggestions

### 📚 Analysis History

Users can access their previous resume analyses from their dashboard.

### 🎨 Responsive Interface

* Clean and professional UI
* Responsive design
* Easy-to-use dashboard
* Modern user experience

## 🛠️ Tech Stack

### Frontend

* HTML5
* CSS3
* JavaScript
* Jinja2 Templates

### Backend

* Python
* Flask

### Database

* TiDB / MySQL
* SQLAlchemy

### AI

* Generative AI API
* AI-powered resume analysis
* Structured analysis output

### Deployment

* Vercel
* GitHub

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py                 # Main Flask application
├── ai.py                  # AI analysis logic
├── db.py                  # Database configuration
├── models.py              # Database models
├── requirements.txt       # Python dependencies
├── .gitignore             # Git ignored files
│
├── templates/
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   ├── history.html
│   └── ...
│
└── static/
    ├── css/
    ├── js/
    └── ...
```

## ⚙️ How It Works

```text
        User
          │
          ▼
    Upload Resume
          │
          ▼
    Select Target Role
          │
          ▼
     Flask Backend
          │
          ▼
   Resume Information
       Extraction
          │
          ▼
      AI Analysis
          │
          ▼
   ┌─────────────────┐
   │ Relevant Skills │
   │ Missing Skills  │
   │ Skill Gaps      │
   │ Learning Path   │
   └─────────────────┘
          │
          ▼
    Results Dashboard
```

## 🖥️ Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/AhmadNawazTech/AI-Resume-Analyzer.git
```

```bash
cd AI-Resume-Analyzer
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your_secret_key
DATABASE_URL=your_database_url
AI_API_KEY=your_ai_api_key
```

> Never commit your `.env` file or expose API keys publicly.

### 5. Run the Application

```bash
python app.py
```

The application will run locally at:

```text
http://127.0.0.1:5000
```

## 🔒 Security

The project follows basic security practices such as:

* Environment variables for sensitive credentials
* `.gitignore` for secret files
* Session-based authentication
* No API keys stored directly in source code

## 🎯 Future Improvements

Planned improvements include:

* [ ] Resume scoring system
* [ ] Job-description matching
* [ ] ATS compatibility analysis
* [ ] Resume improvement suggestions
* [ ] PDF resume generation
* [ ] More AI models/providers
* [ ] Advanced analytics dashboard
* [ ] Personalized career recommendations
* [ ] Improved document parsing
* [ ] Docker deployment

## 📸 Screenshots

Add screenshots of the application here:

```text
screenshots/
├── login.png
├── dashboard.png
├── analysis.png
└── history.png
```

Example:

```markdown
![Dashboard](screenshots/dashboard.png)
```

## 📖 What I Learned

Building this project helped me gain practical experience with:

* Flask application development
* Authentication and session management
* Database integration
* AI API integration
* Resume/document processing
* Backend architecture
* Environment variable management
* Git and GitHub
* Deployment with Vercel
* Building AI-powered web applications

## 👨‍💻 Author

**Ahmad Nawaz**

Full-Stack Web Developer focused on building modern web applications and AI-powered solutions.

### Connect With Me

* GitHub: https://github.com/AhmadNawazTech
* Portfolio: https://mursleenportfolio-tau.vercel.app/

---

⭐ If you find this project useful, consider giving it a star!
