# 💳 PaySphere - Secure P2P Digital Wallet Platform

<p align="center">
  <strong>A Full-Stack Digital Wallet Application Built with Java, Spring Boot, React.js, and TiDB Cloud</strong>
</p>

<p align="center">
  <a href="https://paysphere-1.onrender.com/">🌐 Live Demo</a> •
  <a href="https://github.com/SyedYasin07/PaySphere">💻 GitHub Repository</a> •
  <a href="https://paysphere-ju54.onrender.com">⚙️ Backend API</a>
</p>

---

## 🏷️ Technology Stack

![Java](https://img.shields.io/badge/Java-21-orange)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-4-brightgreen)
![React](https://img.shields.io/badge/React.js-Frontend-blue)
![JWT](https://img.shields.io/badge/JWT-Authentication-purple)
![TiDB Cloud](https://img.shields.io/badge/TiDB%20Cloud-Database-blue)
![Maven](https://img.shields.io/badge/Maven-Build-red)
![Docker](https://img.shields.io/badge/Docker-Containerization-blue)

A feature-rich **PaySphere Digital Wallet Platform** developed using **Java 21, Spring Boot, React.js, Spring Security, JWT, and TiDB Cloud**. The application provides a secure in-app wallet experience with user registration, wallet management, P2P transfers, QR-based recipient identification, transaction tracking, and administrator controls.

---

## 🌐 Live Demo

### 🔗 Application URL

[https://paysphere-1.onrender.com/](https://paysphere-1.onrender.com/)

### ⚙️ Backend API

[https://paysphere-ju54.onrender.com](https://paysphere-ju54.onrender.com)

### 💻 GitHub Repository

[SyedYasin07/PaySphere](https://github.com/SyedYasin07/PaySphere)

> **Hosting note:** The application is hosted on Render's free tier. The first request after a period of inactivity may take some time while the service starts.

---

## 🔐 Demo Login Credentials

Use the following demo accounts to explore PaySphere.

### 👨‍💼 Admin Login
- **Email:** admin@paysphere.com
- **Password:** `Admin7`

### 👤 User Login
- **Email:** yasin@gmail.com
- **Password:** `yasin4758`

> **Note:** These credentials are intended for demonstration purposes only. Do not use them for personal or production accounts.

---

## 📌 About the Project

**PaySphere** is a full-stack peer-to-peer (P2P) digital wallet application designed to enable registered users to manage in-app wallet balances and transfer balances securely between other PaySphere users.

The application provides user registration, JWT-based authentication, wallet management, QR-based recipient identification, transaction tracking, and role-based access control. It also includes an administrative dashboard for managing users, wallets, and transactions.

Built with **Java 21, Spring Boot 4, React.js, Spring Security, JWT, and TiDB Cloud**, PaySphere demonstrates practical implementation of secure backend services, REST API integration, database management, and full-stack application development.

> **Project Disclaimer:** PaySphere is an academic software-development project, not a real banking, UPI, or payment-settlement platform. Add Money is simulated within the application. No real money is deposited, withdrawn, transferred, or settled through a bank or payment gateway.

---

## ✨ Key Features

### 👤 User Features
- User registration and login.
- JWT-based authentication.
- BCrypt password hashing.
- Role-based access control.
- Email verification and password recovery workflows.
- Profile viewing and updating.
- Automatic wallet creation during registration.
- Wallet balance viewing.
- Simulated Add Money and withdrawal operations.
- P2P transfers between registered PaySphere users.
- QR code generation and scanning for recipient identification.
- Transaction history and reference-number lookup.

### 💰 Wallet & Transaction Rules

| Rule | Configured Limit |
|---|---:|
| Maximum amount per operation | ₹1,00,00,000 (₹1 crore) |
| Successful Add Money operations per day | 5 |
| Successful withdrawals per day | 5 |
| Successful P2P transfers per day | 5 |

**Additional validations**
- Amount must be greater than zero.
- Sender must have sufficient wallet balance.
- Sender and receiver cannot be the same user.
- Both wallets must exist and be active.
- Daily operation limits are checked on the backend.

*These are application-level business rules, not universal banking or payment-system limits.*

### 📱 QR Code Features
- Generate a personal PaySphere QR code.
- Scan QR codes to identify registered recipients.
- Retrieve recipient details before initiating a transfer.
- Application-specific QR payload format:

`PAYSPHERE:USER:{userId}`

PaySphere QR codes identify users within the application. They are not UPI QR codes.

### 👨‍💼 Administrator Features
- Dashboard with user, wallet, and transaction statistics.
- View all registered users and individual user details.
- Block and unblock users.
- Delete users with dependent transaction and wallet records handled by the backend.
- View all wallets and balances.
- Block and unblock wallets.
- View all P2P transactions.
- Search transactions using reference numbers.
- Filter transactions by status.

---

## 🧰 Technology Stack

### Frontend
- React.js
- Vite
- JavaScript
- React Router
- Axios
- Tailwind CSS

### Backend
- Java 21
- Spring Boot 4
- Spring Web / REST APIs
- Spring Security
- JSON Web Token (JWT)
- Spring Data JPA
- Hibernate
- Maven
- BCrypt Password Hashing
- ZXing QR Code Library

### Database & Development Tools
- MySQL — Local Development
- TiDB Cloud — Deployed Database
- Postman — API Testing
- Git & GitHub — Version Control
- Render — Cloud Deployment

---

## 🏗️ Application Architecture

PaySphere follows a layered backend architecture that separates API handling, business logic, database access, and security.

### Application Flow

```text
React.js Frontend
       ↓
Axios HTTP Requests
       ↓
Spring Boot REST Controllers
       ↓
Service Interfaces & Implementations
       ↓
Spring Data JPA Repositories
       ↓
Hibernate ORM
       ↓
TiDB Cloud Database
```

### Backend Layers

| Layer | Responsibility |
|---|---|
| Controller | Handles HTTP requests and responses. |
| Service | Implements business logic and validations. |
| Repository | Performs database operations using Spring Data JPA. |
| Entity | Maps Java objects to database tables. |
| DTO | Transfers request and response data. |
| Security | Handles JWT authentication and role-based authorization. |

---

## 🔐 Security & Validation

- **JWT Authentication:** Uses signed JSON Web Tokens to authenticate requests.
- **Spring Security:** Protects APIs and enforces role-based access.
- **BCrypt:** Hashes passwords before storing them in the database.
- **Role-Based Authorization:** Separates USER and ADMIN permissions.
- **Current User Identification:** Uses the authenticated security context to identify the logged-in user.
- **Transaction Ownership:** Restricts normal users to transactions where they are the sender or receiver.
- **Input Validation:** Checks transaction amounts, balances, wallet status, and daily limits.
- **Transactional Processing:** Uses `@Transactional` for database operations involved in P2P transfers.

---

## 🔌 Main REST API Endpoints

Protected endpoints require a valid JWT and the appropriate role.

### Authentication & User APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users/register` | Register a user and create a wallet |
| POST | `/users/login` | Authenticate and obtain a JWT |
| GET | `/users/me` | Retrieve current user profile |
| PUT | `/users/me` | Update current user profile |
| PUT | `/users/me/password` | Change password |
| POST | `/users/forgot-password` | Initiate password recovery |
| POST | `/users/reset-password` | Reset password |
| POST | `/users/send-verification` | Initiate email verification |
| GET | `/users/verify-email` | Verify email using a token |

### Wallet APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/wallets/my-wallet` | Retrieve current user's wallet |
| GET | `/wallets/balance` | Retrieve current wallet balance |
| POST | `/wallets/add-money?amount=500` | Simulated wallet top-up |
| POST | `/wallets/withdraw?amount=100` | Withdraw from in-app balance |
| POST | `/wallets/transfer` | Transfer using PaySphere QR data |
| GET | `/wallets/user/{userId}` | Retrieve wallet by user ID |

### QR & Transaction APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/qr/my-qr` | Generate current user's QR image |
| POST | `/qr/scan` | Identify recipient from QR data |
| GET | `/transactions/history` | Retrieve current user's transaction history |
| GET | `/transactions/my` | Retrieve current user's transactions |
| GET | `/transactions/reference/{referenceNumber}` | Retrieve an accessible transaction |
| POST | `/transactions/transfer?receiverId=4&amount=500` | Direct receiver-ID transfer |

### Administrator APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/admin/dashboard` | Retrieve dashboard statistics |
| GET | `/admin/users` | View all users |
| GET | `/admin/users/{userId}` | View user details |
| PUT | `/admin/users/{userId}/block` | Block a user |
| PUT | `/admin/users/{userId}/unblock` | Unblock a user |
| DELETE | `/admin/users/{userId}` | Delete a user |
| GET | `/admin/wallets` | View all wallets |
| PUT | `/admin/wallets/{walletId}/block` | Block a wallet |
| PUT | `/admin/wallets/{walletId}/unblock` | Unblock a wallet |
| GET | `/admin/transactions` | View all transactions |
| GET | `/admin/transactions/{referenceNumber}` | Search transaction by reference |
| GET | `/admin/transactions/status/{status}` | Filter transactions by status |

---

## 📁 Repository Structure

```text
PaySphere/
├── src/                    # Spring Boot backend source code
├── pom.xml                 # Maven project configuration
├── mvnw                    # Maven Wrapper
├── Dockerfile              # Backend Docker configuration
└── frontend/
    ├── src/                # React application source code
    ├── public/             # Static assets
    ├── package.json        # Frontend dependencies and scripts
    ├── package-lock.json   # Locked npm dependencies
    └── vite.config.js      # Vite configuration
```

---

## 🚀 Deployment

The application is deployed using Render and TiDB Cloud.

| Component | Deployment |
|---|---|
| Frontend | Render Static Site |
| Backend | Render Docker Service |
| Database | TiDB Cloud |
| Frontend-to-backend connection | Axios |
| API base URL | `VITE_API_BASE_URL` |

### Deployment Configuration

The frontend uses the environment variable:

`VITE_API_BASE_URL`

The backend receives database connection details and the JWT signing secret through environment variables.

**Security reminder:** Never commit database passwords, JWT secrets, or `.env` files to GitHub. Use environment variables on the deployment platform and rotate any credentials that have been exposed.

---

## 💻 Running Locally

### Prerequisites
- Java 21 or compatible JDK
- Node.js and npm
- MySQL
- Git
- IDE such as Spring Tool Suite or IntelliJ IDEA

### 1. Clone the Repository

```bash
git clone https://github.com/SyedYasin07/PaySphere.git
cd PaySphere
```

### 2. Configure the Backend

Configure your local database URL, database username, database password, and JWT secret through local configuration or environment variables.

Do not commit secrets to GitHub.

### 3. Run the Backend

**Windows**

```bash
.\mvnw.cmd spring-boot:run
```

**macOS/Linux**

```bash
chmod +x mvnw
./mvnw spring-boot:run
```

### 4. Install Frontend Dependencies

Open another terminal:

```bash
cd frontend
npm ci
```

### 5. Configure Frontend Environment

Create a `.env.local` file inside the frontend folder:

```env
VITE_API_BASE_URL=http://localhost:8081
```

Make sure the backend CORS configuration allows the frontend's development origin.

### 6. Start the Frontend

```bash
npm run dev
```

The React development server will start, and the frontend can communicate with your locally running Spring Boot backend.

---

## 🧪 API Testing

Postman was used to test and validate backend REST APIs, including:

- User registration and login.
- JWT authentication and protected endpoints.
- Wallet creation and balance retrieval.
- Add Money and withdrawal validation.
- P2P transfer workflows.
- QR generation and recipient identification.
- Transaction history and reference lookup.
- Administrator user, wallet, and transaction operations.

---

## 📚 Key Learning Outcomes

Through PaySphere, I gained practical experience in:

- Developing RESTful backend applications using Java and Spring Boot.
- Implementing authentication and authorization using Spring Security and JWT.
- Applying BCrypt password hashing.
- Designing layered application architecture.
- Working with JPA, Hibernate, and relational databases.
- Implementing wallet operations and transactional P2P transfer logic.
- Creating request and response DTOs.
- Developing and integrating React frontend components with backend REST APIs.
- Implementing QR code generation and scanning using ZXing.
- Testing APIs with Postman.
- Deploying a full-stack application using Render and TiDB Cloud.

---

## 👨‍💻 Developer

**Sayed Yasin**

- GitHub: [SyedYasin07](https://github.com/SyedYasin07)
- Project Repository: [PaySphere](https://github.com/SyedYasin07/PaySphere)
- Live Application: [PaySphere](https://paysphere-1.onrender.com/)

---

⭐ **Thank you for exploring PaySphere!**

Feel free to explore the repository, try the live application, and share your feedback.

**Built with Java, Spring Boot, React.js, and TiDB Cloud.**
