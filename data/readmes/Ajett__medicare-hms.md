
# MediCare — Hospital Management System

<p align="center">
  <img src="https://img.shields.io/badge/Java-21-orange" alt="Java 21">
  <img src="https://img.shields.io/badge/Spring_Boot-4-brightgreen" alt="Spring Boot">
  <img src="https://img.shields.io/badge/React-19-blue" alt="React">
  <img src="https://img.shields.io/badge/Tailwind_CSS-v4-06B6D4" alt="Tailwind CSS">
  <img src="https://img.shields.io/badge/Database-TiDB_Cloud-blue" alt="TiDB Cloud">
  <img src="https://img.shields.io/badge/Security-JWT_%7C_OAuth2-green" alt="Security">
  <img src="https://img.shields.io/badge/Deployment-Render_%7C_Vercel-black" alt="Deployment">
</p>

A full-stack, cloud-deployed Hospital Management System designed to simplify healthcare administration and patient interactions through secure, role-based portals.

**MediCare** features a dedicated Patient Portal and Administrator Console, built using Spring Boot 4, Java 21, React 19, Tailwind CSS v4, and TiDB Cloud. It integrates JWT authentication, Google OAuth2, an AI-powered care assistant, email notifications, and containerized backend deployment.

---

## Live Demo

| Portal | Live Application |
| --- | --- |
| Patient Portal | [Launch Patient Portal](https://medicare-patient-portal.vercel.app) |
| Admin Console | [Launch Admin Console](https://medicare-hms-peach.vercel.app/admin/login) |

### Demo Credentials

| Role | Username | Password |
| --- | --- | --- |
| Patient | `patient` | `Patient@123` |
| Administrator | `admin` | `Admin@123` |

> The backend is hosted on Render using Docker, and the production database is hosted on TiDB Cloud. The backend may take a few moments to respond if the hosting service is inactive.

---

## Project Evolution

MediCare is the upgraded successor to my earlier Hospital Management System, evolving from an initial full-stack application into a more advanced, cloud-deployed healthcare platform.

| Version | Links | Highlights |
| --- | --- | --- |
| **v1 — Legacy** | [Backend](https://github.com/Ajett/hospital-management-system) · [Frontend](https://github.com/Ajett/hospital-management-frontend) | Initial full-stack hospital management application |
| **v2 — MediCare** | [Patient Portal](https://medicare-patient-portal.vercel.app) · [Admin Console](https://medicare-hms-peach.vercel.app/admin/login) | Split portals, Spring Boot 4, React 19, JWT, OAuth2, AI assistant, cloud database, and Docker |

### What improved in v2?

- Dedicated, independently deployed patient and administrator portals.
- JWT-based authentication and role-based authorization.
- Google OAuth2 authentication.
- Cloud-hosted MySQL-compatible database.
- AI-powered healthcare assistant.
- Email notifications and password recovery.
- Containerized backend deployment.
- Improved user interface using Tailwind CSS v4.

---

## Key Features

### Patient Portal

- Secure patient registration and authentication.
- JWT-based login and Google OAuth2 integration.
- Password reset functionality.
- Browse hospitals, clinical departments, and doctor schedules.
- Personalized patient dashboard.
- Manage appointments, prescriptions, and profile information.
- AI-powered care assistant using GPT-4o-mini.
- Email notifications through Gmail SMTP or Brevo.

### Administrator Console

- Secure administrator authentication.
- Strict `ADMIN` role-based access control.
- Executive dashboard with hospital summary metrics.
- CRUD management for hospitals.
- CRUD management for clinical departments.
- CRUD management for doctors.
- CRUD management for patients.
- CRUD management for portal users.
- One-click demo administrator login.
- Dedicated admin frontend deployment.

---

## Tech Stack

| Layer | Technologies |
| --- | --- |
| Programming Language | Java 21, JavaScript |
| Backend | Spring Boot 4 |
| Security | Spring Security, JWT, OAuth2 |
| ORM | Spring Data JPA, Hibernate |
| Frontend | React 19, Vite |
| Styling | Tailwind CSS v4 |
| Routing | React Router |
| Icons | Lucide React |
| Production Database | TiDB Cloud (MySQL-compatible) |
| Local Database | H2 Database |
| AI Integration | GPT-4o-mini |
| Email Service | Gmail SMTP / Brevo |
| Containerization | Docker |
| Backend Deployment | Render |
| Frontend Deployment | Vercel |
| Build Tools | Maven, npm |

---

## System Architecture

```mermaid
flowchart TB

    Patient[Patient]
    Admin[Administrator]

    Patient --> PP[Patient Portal<br/>React 19 + Vite]
    Admin --> AP[Admin Console<br/>React 19 + Vite]

    PP --> API[Spring Boot REST API]
    AP --> API

    API --> SEC[Spring Security<br/>JWT + OAuth2]
    SEC --> SERVICE[Service Layer]
    SERVICE --> JPA[Spring Data JPA / Hibernate]
    JPA --> DB[(TiDB Cloud)]

    SERVICE --> AI[AI Care Assistant<br/>GPT-4o-mini]
    SERVICE --> EMAIL[Email Service<br/>Gmail SMTP / Brevo]

    PP -.-> VERCEL[Vercel]
    AP -.-> VERCEL
    API -.-> RENDER[Render + Docker]
```

The application follows a layered architecture to separate request handling, business logic, data access, and security concerns.

- **Presentation layer:** React-based patient and administrator interfaces.
- **API layer:** Spring Boot REST controllers.
- **Security layer:** JWT authentication, OAuth2, and role-based authorization.
- **Service layer:** Application business logic.
- **Persistence layer:** Spring Data JPA and Hibernate.
- **Database layer:** TiDB Cloud in production and H2 for local development.

---

## Security

MediCare implements multiple security mechanisms to protect application resources and enforce access control.

- JWT-based stateless authentication.
- Spring Security integration.
- Role-based access control.
- Google OAuth2 authentication.
- Restricted Cross-Origin Resource Sharing (CORS).
- Environment-based configuration for sensitive credentials.
- Database SSL configuration.
- Separate patient and administrator interfaces.

> Separate frontend portals improve user experience and access separation. Backend authorization remains responsible for enforcing security.

---

## Local Development

### Prerequisites

Ensure the following tools are installed:

- Java 21
- Maven or Maven Wrapper
- Node.js and npm
- Git

### 1. Clone the repository

```bash
git clone <your-v2-repository-url>
cd medicare-hms
```

### 2. Start the backend

Run the backend using the local H2 database profile:

```bash
./mvnw spring-boot:run -Dspring-boot.run.profiles=local
```

For Windows:

```powershell
.\mvnw.cmd spring-boot:run "-Dspring-boot.run.profiles=local"
```

The backend uses port `8081` by default.

### 3. Install frontend dependencies

Open another terminal:

```bash
cd frontend
npm install
```

### 4. Start the Patient Portal

```bash
npm run dev
```

Access the Patient Portal:

```text
http://localhost:5173
```

### 5. Start the Administrator Console

```bash
npm run dev:admin
```

Access the Admin Console:

```text
http://localhost:5174
```

---

## Environment Variables

Sensitive configuration should be provided through environment variables rather than committed to source control.

### Backend Configuration — Render

| Variable | Description |
| --- | --- |
| `DB_HOST` | Database hostname |
| `DB_PORT` | Database port |
| `DB_NAME` | Database name |
| `DB_USERNAME` | Database username |
| `DB_PASSWORD` | Database password |
| `DB_SSL_MODE` | Database SSL mode |
| `JWT_SECRET` | JWT signing secret |
| `FRONTEND_URL` | Patient Portal URL |
| `CORS_ALLOWED_ORIGINS` | Comma-separated allowed frontend origins |
| `MEDICARE_SEED_ENABLED` | Enables or disables demo data seeding |
| `PORT` | Backend server port |

Example frontend URL:

```env
FRONTEND_URL=https://medicare-patient-portal.vercel.app
```

Example CORS configuration:

```env
CORS_ALLOWED_ORIGINS=https://medicare-patient-portal.vercel.app,https://medicare-hms-peach.vercel.app
```

Enable initial demo data seeding:

```env
MEDICARE_SEED_ENABLED=true
```

After successful initialization:

```env
MEDICARE_SEED_ENABLED=false
```

> Keep database passwords, JWT secrets, OAuth credentials, and API keys confidential. Never commit real secrets to GitHub.

### Patient Portal — Vercel

| Setting | Value |
| --- | --- |
| Root Directory | `frontend` |
| Build Command | `npm run build` |
| Output Directory | `dist` |

Environment variable:

```env
VITE_API_BASE_URL=https://<your-render-backend-url>
```

### Administrator Console — Vercel

| Setting | Value |
| --- | --- |
| Root Directory | `frontend` |
| Build Command | `npm run build:admin` |
| Output Directory | `dist-admin` |

Environment variables:

```env
VITE_API_BASE_URL=https://<your-render-backend-url>
VITE_PATIENT_PORTAL_URL=https://medicare-patient-portal.vercel.app
```

---

## Production Deployment

MediCare uses independently deployed frontend applications connected to a centralized backend API.

| Component | Hosting Platform |
| --- | --- |
| Patient Portal | Vercel |
| Administrator Console | Vercel |
| Spring Boot Backend | Render |
| Production Database | TiDB Cloud |
| Backend Container | Docker |

### Deployment Workflow

1. Configure the production database on TiDB Cloud.
2. Configure backend environment variables on Render.
3. Deploy the Spring Boot application using Docker.
4. Deploy the Patient Portal on Vercel.
5. Deploy the Administrator Console as a separate Vercel project.
6. Configure allowed CORS origins and frontend URLs.
7. Initialize demo data when required.

### Deployment Considerations

- **SPA Routing:** Vercel rewrites frontend routes to `index.html` to support direct navigation and page refreshes.
- **Separate Builds:** Patient and administrator portals use separate build configurations.
- **Cross-Portal Navigation:** The admin application resolves the Patient Portal URL using `VITE_PATIENT_PORTAL_URL`.
- **Cloud Database:** TiDB Cloud provides MySQL-compatible persistence for the production environment.

---

## Future Enhancements

- Online appointment scheduling.
- Doctor availability management.
- Digital medical records.
- Online payment integration.
- Prescription PDF generation.
- Real-time notifications.
- Advanced reporting and analytics.
- Automated testing and CI/CD pipelines.

---

## Disclaimer

MediCare is a demonstration and educational healthcare management application. Its AI care assistant is not a substitute for professional medical advice, diagnosis, or treatment.

The application should not be used to store real patient information without appropriate healthcare privacy, compliance, and security safeguards.

---

## Author

**Ajeet Kumar**

Java Full-Stack Developer

- GitHub: [Ajett](https://github.com/Ajett)
- LinkedIn: [Ajeet Kumar](https://www.linkedin.com/in/ajeet-kumar-it/)

If you find this project useful, consider giving the repository a star.

---

<p align="center">
  Built with Java, Spring Boot, React, and a passion for solving real-world problems.
</p>
