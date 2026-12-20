# Secure JWT Authentication System

A full-stack authentication application built with **React, FastAPI, and TiDB**, implementing secure user registration, password hashing, JWT-based authentication, and protected API access.

The application uses **Bearer Token Authentication** to securely authenticate users and authorize access to protected resources.

## Live Demo

- **Frontend:** [SecureAuth Application](https://secure-jwt-authentication-system-frontend.onrender.com)
- **Backend API:** [FastAPI Backend](https://secure-jwt-authentication-system-backend.onrender.com)
- **API Documentation:** [Swagger UI](https://secure-jwt-authentication-system-backend.onrender.com/docs)

## Features

- User registration with input validation
- Secure password hashing using bcrypt
- User login and credential verification
- JWT access token generation and validation
- Bearer token authentication
- Protected API endpoints
- Authenticated user dashboard
- Session verification on page refresh
- Secure logout and token removal
- MySQL-compatible TiDB database integration
- SSL/TLS encrypted database connection
- Environment-based configuration
- CORS configuration
- API rate limiting

## Tech Stack

### Frontend
- React
- Vite
- JavaScript
- Axios
- CSS

### Backend
- Python
- FastAPI
- Uvicorn
- JWT (JSON Web Token)
- Python-JOSE
- Passlib
- bcrypt

### Database
- TiDB Cloud (MySQL-compatible)

### Deployment & Tools
- Git and GitHub
- Render
- REST API
- Swagger UI

## Application Architecture

```text
          User
           |
           v
    React Frontend
       (Vite)
           |
           | Axios HTTP Requests
           |
           v
      FastAPI Backend
           |
           | Authentication
           | JWT Verification
           |
           v
       TiDB Database
```

## Authentication Workflow

### 1. User Registration
- User submits username and password.
- Backend validates the registration data.
- Password is hashed using bcrypt.
- User information is stored in the database.

### 2. User Login
- User submits login credentials.
- Backend verifies the password hash.
- A JWT access token is generated after successful authentication.
- The token is returned to the frontend.

### 3. Protected API Access
- Frontend sends the JWT through the Authorization header.
- Backend validates the token before granting access.

Example:

```http
Authorization: Bearer <access_token>
```

### 4. Dashboard Access
- Authenticated users can access protected dashboard information.
- The application verifies the session when the page is refreshed.

### 5. Logout
- The frontend removes the stored authentication token.
- The user is redirected to the login page.

## Project Structure

```text
SecureAuth/
│
├── backend/
│   ├── auth.py
│   ├── config.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── Login.jsx
│   │   ├── Dashboard.jsx
│   │   └── api.js
│   ├── package.json
│   └── .env.example
│
├── .gitignore
└── README.md
```

## Local Installation & Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- TiDB Cloud account or a compatible MySQL database
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Maharaja6/secure-jwt-authentication-system.git

cd secure-jwt-authentication-system
```

### 2. Backend Setup

```bash
cd backend

python -m venv .venv
```

Activate the virtual environment.

**Windows:**

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` and configure the required database and JWT environment variables.

Configure your TiDB/MySQL connection and SSL certificate path as required by the backend configuration.

Start the backend:

```bash
uvicorn main:app --reload
```

Backend runs at:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open a new terminal:

```bash
cd frontend

npm install
```

Create a `.env` file using `.env.example`.

For local development:

```env
VITE_API_URL=http://127.0.0.1:8000
```

Start the frontend:

```bash
npm run dev
```

The Vite development server will provide the frontend URL in the terminal.

## Environment Variables

Configure the following values in the backend `.env` file according to `backend/.env.example`:

- Database host, port, username, password, and database name
- Database SSL CA certificate path
- JWT secret key
- JWT issuer and audience
- Access token expiration
- Allowed frontend origins

Frontend configuration:

```env
VITE_API_URL=http://127.0.0.1:8000
```

**Security Note:** Never commit `.env` files, database credentials, JWT secrets, or private SSL certificates to GitHub.

## Deployment

The application is deployed using Render.

- React frontend: Render
- FastAPI backend: Render
- Database: TiDB Cloud

Production environment variables are configured through the hosting platform.

## Security Considerations

- Passwords are stored as bcrypt hashes, not plaintext.
- JWT tokens are validated before protected resources are accessed.
- Protected API requests use the Authorization Bearer header.
- Database connections use SSL/TLS.
- Sensitive configuration is managed through environment variables.
- HTTPS is used for production communication.

**Note:** JWT tokens stored in browser-accessible storage require appropriate XSS prevention measures.

## Future Improvements

- Email verification
- Password reset functionality
- Refresh token rotation
- Role-based access control
- Automated security and integration tests
- Enhanced monitoring and logging

## Author

**Maharaja**

GitHub: [@Maharaja6](https://github.com/Maharaja6)

---

If you find this project useful, consider giving the repository a ⭐.

