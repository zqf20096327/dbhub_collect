# Employee Management System

A complete REST API for managing employees using **FastAPI**, **SQLAlchemy ORM**, and **TiDB Cloud Starter** (MySQL-compatible). This project demonstrates cloud database integration and deployment.

## 📋 Table of Contents

1. [Quick Start](#quick-start)
2. [What is FastAPI?](#what-is-fastapi)
3. [What is TiDB?](#what-is-tidb)
4. [Why Use TiDB Cloud?](#why-use-tidb-cloud)
5. [Architecture](#architecture)
6. [Task 1: Local Development](#task-1-local-development)
7. [Task 2: Render Deployment](#task-2-render-deployment)
8. [API Documentation](#api-documentation)
9. [Testing](#testing)
10. [Troubleshooting](#troubleshooting)

---

## Quick Start

### For Local Development (Task 1)
```powershell
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
.\venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure .env (copy from .env.example and add TiDB credentials)
Copy-Item .env.example .env
# Edit .env with your TiDB credentials

# 5. Run the application
uvicorn app.main:app --reload

# 6. Open in browser
# http://127.0.0.1:8000/docs
```

---

## What is FastAPI?

**FastAPI** is a modern, fast web framework for building REST APIs in Python. Think of it as a tool to create web services that other applications can call.

### Key Concepts:

- **API (Application Programming Interface)**: A set of rules for how software communicates
- **REST (Representational State Transfer)**: A standard way to design APIs using HTTP methods:
  - `POST` - Create data
  - `GET` - Read data
  - `PUT` - Update data
  - `DELETE` - Remove data

### Example Flow:
```
Your Browser/Client
       ↓
   HTTP Request (GET /employees/1)
       ↓
   FastAPI Application
       ↓
   Database Query
       ↓
   HTTP Response (JSON with employee data)
       ↓
Your Browser/Client receives data
```

### Why FastAPI?
- **Fast execution**: One of the fastest Python frameworks
- **Easy to learn**: Clean, intuitive syntax
- **Auto-documentation**: Automatic Swagger UI at `/docs`
- **Type checking**: Built-in validation with Pydantic
- **Production-ready**: Used by companies like Uber, Netflix

---

## What is TiDB?

**TiDB** is a distributed SQL database that is MySQL-compatible. It's designed to handle large amounts of data with high availability.

### Key Concepts:

- **Database**: Organized storage for data (like an Excel spreadsheet, but powerful)
- **SQL**: Language to query databases (similar to Excel formulas)
- **MySQL-Compatible**: Can use standard MySQL commands and tools
- **Cloud**: Hosted on the internet, not your computer

### How It Looks:

```
TiDB Cloud (Server on the Internet)
├── Cluster (Your database instance)
│   ├── Database (employee_db)
│   │   ├── Table: employees
│   │   │   ├── Columns: id, name, email, age, department, designation, salary
│   │   │   ├── Row 1: John Doe, john@example.com, 30, Engineering, ...
│   │   │   ├── Row 2: Jane Smith, jane@example.com, 28, Product, ...
│   │   │   └── Row 3: ...
```

---

## Why Use TiDB Cloud?

| Feature | SQLite | PostgreSQL | TiDB Cloud Starter |
|---------|--------|------------|-------------------|
| Cost | Free | Free (need server) | FREE |
| Cloud Hosted | No | Requires setup | Yes ✅ |
| Scalability | Limited | Good | Excellent |
| MySQL Compatible | No | No | Yes ✅ |
| Auto Backups | No | Requires setup | Yes ✅ |
| Connection Pooling | Limited | Good | Good ✅ |

**For this project**: TiDB Cloud Starter is free, cloud-hosted, MySQL-compatible, and production-ready.

---

## Architecture

### Task 1: Local Development with TiDB Cloud

```
┌─────────────────────────────────────────────────────────────┐
│                    Your Laptop (Windows)                    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌────────────────────────────────────────────────────┐    │
│  │  FastAPI Application (Uvicorn Server)              │    │
│  │  - Runs on http://127.0.0.1:8000                   │    │
│  │  - Listens to HTTP requests                        │    │
│  │  - Sends responses in JSON format                  │    │
│  └────────────────────────────────────────────────────┘    │
│           ↓                                                 │
│           ↓ Database Connection                           │
│           ↓ (Using PyMySQL over TLS/SSL)                 │
│           ↓                                                 │
└───────────│──────────────────────────────────────────────┘
            │
            │ INTERNET
            ↓
      ┌───────────────────────────────┐
      │   TiDB Cloud Starter (FREE)   │
      ├───────────────────────────────┤
      │  MySQL-Compatible Database    │
      │  - employee_db database       │
      │  - employees table            │
      │  - Secure TLS connection      │
      │  - Automatic backups          │
      └───────────────────────────────┘
```

### Task 2: Production Deployment on Render

```
┌─────────────────────────────────────────────────────────────┐
│                   GitHub Repository                         │
│  - Push your code to GitHub                                 │
└─────────────────────────────────────────────────────────────┘
            ↓
            ↓ Git Push
            ↓
┌─────────────────────────────────────────────────────────────┐
│                    Render.com (FREE)                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌────────────────────────────────────────────────────┐    │
│  │  FastAPI Application (Uvicorn)                     │    │
│  │  - Runs on render.com domain                       │    │
│  │  - Public URL: https://your-app.onrender.com      │    │
│  │  - Auto-scales (free tier limitations)             │    │
│  │  - Listens on 0.0.0.0:PORT                         │    │
│  └────────────────────────────────────────────────────┘    │
│           ↓                                                 │
│           ↓ Database Connection                           │
│           ↓ (Using PyMySQL over TLS/SSL)                 │
│           ↓                                                 │
└───────────│──────────────────────────────────────────────┘
            │
            │ INTERNET (Same TiDB from Task 1)
            ↓
      ┌───────────────────────────────┐
      │   TiDB Cloud Starter (FREE)   │
      │  - Shared with local app      │
      │  - Single source of truth     │
      └───────────────────────────────┘
```

---

## Task 1: Local Development

### Prerequisites

1. **Python 3.9+** installed on Windows
2. **Git** installed (optional, for version control)
3. **TiDB Cloud Account** (free tier)
4. **Text Editor** (VS Code recommended)

### Step-by-Step Guide

#### Step 1: Create TiDB Cloud Starter Database

1. Go to [tidbcloud.com](https://tidbcloud.com)
2. Sign up (free) or log in
3. Create a new cluster:
   - Choose "Starter" (FREE)
   - Select region closest to you
   - Create a database (name: `employee_db`)
4. Wait for cluster to be ready (5-10 minutes)
5. Click "Connect" button:
   - Copy **Host** (e.g., `your-cluster.c0bbl6p.shared.prod.aws.tidbcloud.com`)
   - Copy **Port** (should be `4000`)
   - Copy **Username** (usually `root`)
   - Copy or set **Password**
6. Keep these credentials safe!

#### Step 2: Setup Local Project

```powershell
# 1. Navigate to project folder
cd C:\Users\stembe\OneDrive - Cisco\Desktop\Cloud_Phase5

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
.\venv\Scripts\Activate.ps1

# Should see (venv) in your prompt

# 4. Install dependencies
pip install -r requirements.txt

# This installs: FastAPI, SQLAlchemy, PyMySQL, Pydantic, etc.
```

#### Step 3: Configure Environment Variables

```powershell
# 1. Copy the example file
Copy-Item .env.example .env

# 2. Open .env in text editor and fill in YOUR TiDB credentials
# DO NOT use quotes around values
# Example:
# TIDB_HOST=your-cluster.c0bbl6p.shared.prod.aws.tidbcloud.com
# TIDB_PORT=4000
# TIDB_USER=root
# TIDB_PASSWORD=YourActualPassword123
# TIDB_DATABASE=employee_db

# 3. Save the file
```

#### Step 4: Run the Application

```powershell
# Make sure venv is activated (should see (venv) in prompt)

# Start the server
uvicorn app.main:app --reload

# You should see:
# INFO:     Uvicorn running on http://127.0.0.1:8000
# INFO:     Application startup complete
```

#### Step 5: Test Health Checks

**In another PowerShell window** (keep the server running):

```powershell
# Test application health
curl http://127.0.0.1:8000/health

# Should return:
# {"status":"healthy","message":"Employee Management System is running"}

# Test database health
curl http://127.0.0.1:8000/health/db

# Should return:
# {"connected":true,"message":"Database connection successful"}
```

#### Step 6: Use Swagger UI

1. Open in browser: **http://127.0.0.1:8000/docs**
2. You'll see interactive API documentation
3. Try each endpoint:

**Create Employee (POST)**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "age": 30,
  "department": "Engineering",
  "designation": "Senior Engineer",
  "salary": 120000.0
}
```

**Get All Employees (GET)**
- No parameters needed
- Returns list of all employees

**Get Employee by ID (GET)**
- Path: `/employees/1`
- Returns one employee

**Update Employee (PUT)**
- Path: `/employees/1`
- Send partial data to update:
```json
{
  "salary": 125000.0
}
```

**Delete Employee (DELETE)**
- Path: `/employees/1`
- No body needed
- Returns 204 (No Content)

#### Step 7: Verify in TiDB Console

1. Go to TiDB Cloud Console
2. Click your cluster → "SQL Console"
3. Run query:
```sql
SELECT * FROM employee_db.employees;
```
4. You should see your created employees!

#### Step 8: Run Tests

```powershell
# From project root with venv activated
pytest tests/ -v

# Should see all tests passing
# Tests use in-memory SQLite (not your TiDB)
```

---

## Task 2: Render Deployment

### Prerequisites

1. GitHub account (free)
2. Render.com account (free)
3. Project uploaded to GitHub
4. TiDB credentials ready (same database from Task 1)

### Step-by-Step Guide

#### Step 1: Push Code to GitHub

```powershell
# 1. Initialize git repository
git init

# 2. Configure git
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# 3. Add all files
git add .

# 4. Create first commit
git commit -m "Initial commit: Employee Management System"

# 5. Create repository on GitHub.com and copy URL
# Then push:
git remote add origin https://github.com/YOUR_USERNAME/employee-management.git
git branch -M main
git push -u origin main
```

#### Step 2: Deploy on Render

1. Go to [render.com](https://render.com)
2. Sign up with GitHub (easiest option)
3. Click "New" → "Web Service"
4. Connect GitHub repository
5. Fill in details:
   - **Name**: `employee-management-api`
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Plan**: Free (selected automatically)
6. Add Environment Variables:
   ```
   TIDB_HOST = your-cluster.c0bbl6p.shared.prod.aws.tidbcloud.com
   TIDB_PORT = 4000
   TIDB_USER = root
   TIDB_PASSWORD = YourActualPassword
   TIDB_DATABASE = employee_db
   SERVER_HOST = 0.0.0.0
   ENVIRONMENT = production
   ```
7. Click "Create Web Service"
8. Wait for deployment (2-3 minutes)
9. Get your public URL from Render dashboard

#### Step 3: Test Deployed Application

```powershell
# Replace with your actual Render URL
$baseUrl = "https://your-app.onrender.com"

# Test health
curl $baseUrl/health

# Create employee
$employee = @{
    name = "Alice Johnson"
    email = "alice@example.com"
    age = 32
    department = "Product"
    designation = "Product Lead"
    salary = 130000.0
} | ConvertTo-Json

curl -X POST "$baseUrl/employees" `
  -Headers @{"Content-Type" = "application/json"} `
  -Body $employee

# Get all employees
curl $baseUrl/employees

# View Swagger UI
# Open in browser: https://your-app.onrender.com/docs
```

#### Step 4: Redeploy After Changes

Render automatically redeployes when you push to GitHub:

```powershell
# 1. Make changes to your code
# 2. Commit
git add .
git commit -m "Update employee API"

# 3. Push
git push origin main

# 4. Render automatically rebuilds and deploys
# Check status in Render dashboard
```

---

## API Documentation

### Base URL
- **Local**: `http://127.0.0.1:8000`
- **Deployed**: `https://your-app.onrender.com`

### Endpoints

#### Health Checks

**Check Application Health**
```
GET /health
Response: 200 OK
{
  "status": "healthy",
  "message": "Employee Management System is running"
}
```

**Check Database Health**
```
GET /health/db
Response: 200 OK
{
  "connected": true,
  "message": "Database connection successful"
}

Response: 503 Service Unavailable (if TiDB is down)
{
  "connected": false,
  "message": "Database connection failed",
  "error": "..."
}
```

#### Employee Management

**Create Employee**
```
POST /employees
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "age": 30,
  "department": "Engineering",
  "designation": "Senior Engineer",
  "salary": 120000.0
}

Response: 201 Created
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "age": 30,
  "department": "Engineering",
  "designation": "Senior Engineer",
  "salary": 120000.0,
  "created_at": "2024-01-01T10:00:00",
  "updated_at": "2024-01-01T10:00:00"
}

Response: 409 Conflict (if email exists)
{
  "detail": "Email 'john@example.com' already exists"
}

Response: 422 Unprocessable Entity (invalid data)
{
  "detail": [{"loc": ["body", "age"], "msg": "ensure this value is greater than or equal to 18"}]
}
```

**Get All Employees**
```
GET /employees?skip=0&limit=100

Response: 200 OK
[
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    ...
  },
  {
    "id": 2,
    "name": "Jane Smith",
    "email": "jane@example.com",
    ...
  }
]
```

**Get Employee by ID**
```
GET /employees/{id}

Response: 200 OK
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  ...
}

Response: 404 Not Found
{
  "detail": "Employee with ID 999 not found"
}
```

**Update Employee**
```
PUT /employees/{id}
Content-Type: application/json

{
  "salary": 125000.0
}

Response: 200 OK
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "age": 30,
  "department": "Engineering",
  "designation": "Senior Engineer",
  "salary": 125000.0,
  "updated_at": "2024-01-01T11:00:00"
}

Response: 404 Not Found
{
  "detail": "Employee with ID 999 not found"
}

Response: 409 Conflict (if email exists)
{
  "detail": "Email already exists"
}
```

**Delete Employee**
```
DELETE /employees/{id}

Response: 204 No Content
(empty response)

Response: 404 Not Found
{
  "detail": "Employee with ID 999 not found"
}
```

### Field Validation Rules

| Field | Type | Rules | Example |
|-------|------|-------|---------|
| name | String | 1-255 chars, required | "John Doe" |
| email | Email | Unique, valid format, required | "john@example.com" |
| age | Integer | 18-100, required | 30 |
| department | String | 1-255 chars, required | "Engineering" |
| designation | String | 1-255 chars, required | "Senior Engineer" |
| salary | Float | > 0, required | 120000.0 |

---

## Testing

### Run Unit Tests

```powershell
# From project root with venv activated
pytest tests/ -v

# Output shows:
# - PASSED: Test succeeded
# - FAILED: Test failed (see error message)

# Run specific test file
pytest tests/test_employees.py -v

# Run specific test class
pytest tests/test_employees.py::TestCreateEmployee -v

# Run specific test
pytest tests/test_employees.py::TestCreateEmployee::test_create_employee_success -v
```

### Test Coverage

```powershell
# Generate coverage report
pytest tests/ --cov=app --cov-report=html

# View report
start htmlcov/index.html
```

### Manual Testing with PowerShell

```powershell
# Set base URL
$base = "http://127.0.0.1:8000"

# Test 1: Create employee
$emp = @{
    name = "Test User"
    email = "test@example.com"
    age = 30
    department = "IT"
    designation = "Developer"
    salary = 100000
} | ConvertTo-Json

$response = Invoke-WebRequest -Uri "$base/employees" `
    -Method POST `
    -ContentType "application/json" `
    -Body $emp

Write-Host "Created employee:" $response.Content | ConvertFrom-Json | Select-Object id, name

# Test 2: Get employee
$id = ($response.Content | ConvertFrom-Json).id
Invoke-WebRequest -Uri "$base/employees/$id" | Select-Object -ExpandProperty Content

# Test 3: Update employee
$update = @{salary = 110000} | ConvertTo-Json
Invoke-WebRequest -Uri "$base/employees/$id" `
    -Method PUT `
    -ContentType "application/json" `
    -Body $update

# Test 4: Delete employee
Invoke-WebRequest -Uri "$base/employees/$id" -Method DELETE
```

---

## Troubleshooting

### Common Issues & Solutions

#### 1. "Connection refused" or "Cannot connect to database"

**Problem**: Application can't connect to TiDB Cloud

**Solutions**:
```powershell
# Check 1: Verify TiDB cluster is running
# - Go to TiDB Cloud Console
# - Check cluster status (should be "Available")

# Check 2: Verify credentials in .env
# - TIDB_HOST must be exact (copy from TiDB console)
# - TIDB_USER and TIDB_PASSWORD must be correct
# - TIDB_DATABASE must exist

# Check 3: Test connection manually
# - From PowerShell:
python
from app.database import check_db_connection
result = check_db_connection()
print(result)
# Should show: {"connected": True, ...}

# Check 4: Check firewall
# - TiDB Cloud allows connections from anywhere
# - If behind corporate firewall, ask IT to allow port 4000
```

#### 2. "Email already exists" error

**Problem**: Can't create employee with an email

**Solutions**:
```powershell
# Check if email is used by another employee
# GET /employees to see all employees

# If you need to reuse email:
# - Delete the old employee first (DELETE /employees/{id})
# - Then create new one with same email

# For testing, use unique emails:
# john@example.com
# jane@example.com
# alice@example.com
# bob@example.com
# etc.
```

#### 3. "Module not found" or "No module named 'pymysql'"

**Problem**: Dependencies not installed

**Solutions**:
```powershell
# Check 1: Verify venv is activated
# Should see (venv) in prompt

# Check 2: Reinstall requirements
pip install -r requirements.txt --upgrade

# Check 3: Check Python version
python --version
# Should be 3.9 or higher
```

#### 4. "Port 8000 already in use"

**Problem**: Another application is using port 8000

**Solutions**:
```powershell
# Option 1: Kill process using port 8000
netstat -ano | findstr :8000
# Find the PID (number in last column)
taskkill /PID <PID> /F

# Option 2: Use different port
uvicorn app.main:app --host 127.0.0.1 --port 8001 --reload
# Then access at http://127.0.0.1:8001/docs
```

#### 5. "AttributeError: 'NoneType' object has no attribute 'id'"

**Problem**: Trying to access employee that doesn't exist

**Solutions**:
```powershell
# Check 1: Verify employee ID exists
# GET /employees to list all employees
# Check if your ID is in the list

# Check 2: Try with valid ID
# GET /employees/1 (if at least 1 employee exists)
```

#### 6. TiDB connection drops after idle time

**Problem**: Application stops working after a few hours

**Solutions**:
- Application is configured with:
  - `pool_pre_ping=True` - Tests connections before use
  - `pool_recycle=300` - Recycles connections every 5 minutes
  - `pool_size=5` - Maintains 5 connections

This is handled automatically. If still seeing issues:
```python
# In database.py, increase pool size:
pool_size=10,  # Increase from 5 to 10
pool_recycle=300,  # Recycle more frequently
```

#### 7. Render deployment fails

**Problem**: Deployment on Render fails or stays pending

**Solutions**:
```
Check 1: Review deployment logs in Render dashboard
  - Click service → Logs
  - Look for error messages

Check 2: Verify build command
  - Should be: pip install -r requirements.txt
  - Render will find requirements.txt automatically

Check 3: Verify start command
  - Should be: uvicorn app.main:app --host 0.0.0.0 --port $PORT
  - $PORT is Render's dynamic port

Check 4: Check environment variables
  - All TiDB credentials must be set in Render dashboard
  - No .env file needed in Render (uses dashboard variables)

Check 5: Free tier limitations
  - Render free tier spins down after 15 min inactivity
  - First request after spin-down takes 30 seconds
  - This is normal behavior
```

#### 8. "403 Forbidden" or certificate errors from TiDB

**Problem**: TLS/SSL certificate validation fails

**Solutions**:
```python
# This is handled in database.py:
connect_args = {
    "ssl_verify_cert": True,
    "ssl_verify_identity": True,
}

# If still having issues:
# 1. Update cryptography library:
pip install --upgrade cryptography

# 2. Update SQLAlchemy:
pip install --upgrade sqlalchemy

# 3. Verify TiDB cluster uses standard TLS
# (Render should handle this automatically)
```

---

## Key Concepts Explained

### Virtual Environment (venv)

A virtual environment is a separate Python installation just for your project. It's like having a separate folder with all your project's dependencies, so they don't conflict with other projects.

```
Computer
├── Python Global Installation
├── Project A
│   └── Virtual Environment (venv) - Python + FastAPI + SQLAlchemy
└── Project B
    └── Virtual Environment (venv) - Python + Different packages
```

### Environment Variables

Environment variables are values stored outside your code. They're used for sensitive data like passwords.

```powershell
# In .env file (NOT in git):
TIDB_PASSWORD=MySecretPassword123

# In Python code:
password = os.getenv("TIDB_PASSWORD")  # Gets the value

# Never do this:
password = "MySecretPassword123"  # WRONG! Would be in git!
```

### SQLAlchemy ORM

**ORM** = Object-Relational Mapping. It's a layer between Python and the database that lets you write Python instead of SQL.

```python
# Without ORM (raw SQL):
cursor.execute("SELECT * FROM employees WHERE age > 30")
result = cursor.fetchall()

# With SQLAlchemy ORM (Pythonic):
employees = db.query(Employee).filter(Employee.age > 30).all()
```

### Connection Pooling

Connection pooling maintains a pool of database connections that can be reused. It's like having a taxi stand with 5 taxis ready to go, instead of calling a taxi every time.

```python
# Without pooling: Call TiDB for each query (slow)
# With pooling: Reuse existing connections (fast)

pool_size=5  # Keep 5 connections ready
pool_recycle=300  # Refresh connections every 5 minutes
```

### TLS/SSL Certificates

TLS/SSL ensures your connection to TiDB is encrypted and secure. It's like a locked envelope for your data.

```python
# Without TLS: Data travels over internet in plain text
# With TLS: Data is encrypted (ssl_verify_cert=True)
```

---

## Deployment Checklist

### Before Task 1 (Local):
- [ ] TiDB Cloud Starter cluster created
- [ ] TiDB credentials copied
- [ ] Python 3.9+ installed
- [ ] Project folder created
- [ ] Virtual environment created and activated
- [ ] Dependencies installed
- [ ] .env file configured with TiDB credentials
- [ ] Application runs without errors
- [ ] Health checks pass
- [ ] Swagger UI opens at /docs

### Before Task 2 (Render):
- [ ] Code pushed to GitHub
- [ ] Render account created
- [ ] Web service created on Render
- [ ] Environment variables set in Render dashboard
- [ ] Application builds successfully
- [ ] Deployment completes without errors
- [ ] Health checks pass on Render URL
- [ ] Can create/read/update/delete employees

---

## Project Structure

```
employee-management/
│
├── app/
│   ├── __init__.py              # Package marker
│   ├── main.py                  # FastAPI application
│   ├── database.py              # TiDB connection and pooling
│   ├── settings.py              # Configuration management
│   ├── models.py                # SQLAlchemy ORM models
│   ├── schemas.py               # Pydantic request/response schemas
│   ├── crud.py                  # Create, Read, Update, Delete operations
│   │
│   └── routes/
│       ├── __init__.py
│       └── employees.py         # Employee endpoints
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Test configuration and fixtures
│   └── test_employees.py        # Test cases
│
├── .env.example                 # Example environment variables
├── .gitignore                   # Files to exclude from git
├── requirements.txt             # Python dependencies
├── render.yaml                  # Render deployment config
└── README.md                    # This file
```

---

## Support & Resources

### Official Documentation
- **FastAPI**: https://fastapi.tiangolo.com/
- **SQLAlchemy**: https://docs.sqlalchemy.org/
- **TiDB**: https://docs.pingcap.com/tidb/stable
- **Render**: https://render.com/docs

### Learning Resources
- FastAPI tutorial: https://fastapi.tiangolo.com/tutorial/
- TiDB Cloud getting started: https://tidbcloud.com/console/onboarding
- Render deployment: https://render.com/docs/getting-started

### Getting Help
1. Check the **Troubleshooting** section above
2. Review error messages carefully
3. Check application logs (`app.main` logs)
4. Verify environment variables are set correctly
5. Test database connection with health endpoint

---

## License

This project is provided as-is for learning purposes.

---

## Author Notes

This is a complete, production-ready Employee Management System that demonstrates:
- ✅ FastAPI fundamentals
- ✅ Database design and ORM usage
- ✅ Cloud database integration (TiDB Cloud)
- ✅ Proper error handling and validation
- ✅ Testing with pytest
- ✅ Cloud deployment (Render)
- ✅ Security best practices (no hardcoded credentials)
- ✅ Scalable architecture

**Happy coding!** 🚀
