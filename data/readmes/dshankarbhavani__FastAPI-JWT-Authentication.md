# FastAPI JWT Authentication

A secure user authentication and authorization backend built using **Python, FastAPI, JWT, SQLAlchemy, and TiDB Cloud**.

## Overview

This project implements a user authentication system with JWT-based authentication and role-based access control (RBAC).

Users can register, log in, view their profiles, update their usernames, and delete their accounts. Admin users have additional permissions to view registered users.

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- TiDB Cloud
- JWT (JSON Web Tokens)
- PyJWT
- Pydantic
- Password Hashing (pwdlib)
- Uvicorn

## Features

### 1. User Registration
- Register new users.
- Validate username, email, and password.
- Prevent duplicate email registrations.
- Hash passwords before storing them in the database.

### 2. User Login
- Authenticate users using email and password.
- Verify hashed passwords.
- Generate JWT access tokens.
- Configure token expiration.

### 3. JWT Authentication
- Verify JWT tokens.
- Extract user information from token payload.
- Protect authenticated API endpoints.
- Handle invalid and expired tokens.

### 4. Role-Based Authorization
- Support user and admin roles.
- Restrict admin endpoints to authorized administrators.
- Return appropriate HTTP status codes.

### 5. User Profile Management
- View logged-in user's profile.
- Update username.
- Delete own account.

### 6. Admin Management
- Admin-only endpoint to retrieve registered users.

## Project Structure

```text
FastAPI-JWT-Authentication/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── security.py
├── create_tables.py
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/dshankarbhavani/FastAPI-JWT-Authentication.git
```

### 2. Navigate to the project directory

```bash
cd FastAPI-JWT-Authentication
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

Install the packages required by the project:

```bash
pip install fastapi uvicorn sqlalchemy pyjwt pwdlib python-dotenv email-validator python-multipart
```

Install the database driver configured in your SQLAlchemy database URL if it is not already installed.

### 5. Configure environment variables

Create a `.env` file and configure your database connection.

```env
DATABASE_URL=your_database_connection_string
```

Configure your JWT signing secret securely through environment configuration as well.

**Important:** Never upload `.env`, database credentials, SSL certificates, or JWT secrets to GitHub.

### 6. Create database tables

```bash
python create_tables.py
```

### 7. Run the application

```bash
python -m uvicorn main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/register` | Register a new user |
| POST | `/login` | Authenticate user and generate JWT |
| GET | `/users/me` | View own profile |
| PUT | `/users/me` | Update own username |
| DELETE | `/users/me` | Delete own account |
| GET | `/admin/users` | Admin-only user listing |

## API Documentation

After starting the application, access interactive API documentation:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

Use the Authorize option in Swagger UI to authenticate with your access token.

## Authentication and Authorization

The application uses JWT tokens to authenticate users.

The JWT payload contains user identification and role information.

Role-based authorization controls access to protected endpoints.

HTTP status codes used include:

- `200` – Successful request
- `201` – User successfully registered
- `400` – Duplicate email or invalid request
- `401` – Authentication failure
- `403` – Insufficient permissions
- `404` – User not found

## Future Improvements

- Ownership authorization for resource-based endpoints.
- Pagination and filtering.
- Automated API testing using Pytest.
- Improved exception handling.
- Production deployment.

## Author

**Shankar Bhavani**

GitHub: https://github.com/dshankarbhavani

Project Repository: https://github.com/dshankarbhavani/FastAPI-JWT-Authentication
