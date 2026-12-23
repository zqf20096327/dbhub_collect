# AI Career Copilot

A full-stack AI career analysis web application that evaluates resumes against a user's target job role, extracts relevant skills, identifies skill gaps, generates a personalized learning roadmap, and prepares role-specific interview questions.

## Tech Stack

- **Backend:** Python, Flask
- **AI / LLM:** Groq API (`openai/gpt-oss-120b`), OpenAI Python SDK
- **Document Parsing:** PyPDF2, python-docx
- **Database & ORM:** TiDB Cloud Serverless (MySQL-compatible), SQLAlchemy, PyMySQL, certifi
- **Frontend:** HTML5, Jinja2 Templates, Custom CSS


## Local Setup

1. **Clone the repository:**

```bash
git clone https://github.com/AishwaryaB-28/AI-CAREER-COPILOT
cd AI-CAREER-COPILOT
```

2. **Create and activate a virtual environment:**

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

4. **Create a `.env` file in the root directory with your keys:**

```env
GROQ_API_KEY=your_groq_api_key
DATABASE_URL=mysql+pymysql://<user>:<password>@<host>:4000/test
SECRET_KEY=your_secret_key
```

5. **Start the application:**

```bash
python app.py
```
