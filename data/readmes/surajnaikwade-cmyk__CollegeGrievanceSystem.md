# College Grievance System (CampusCare)

A web-based College Grievance and Maintenance Management System designed to simplify how campus complaints are submitted, assigned, managed, monitored, and resolved.

CampusCare provides a centralized platform that connects students, staff members, and administrators through a structured grievance management process. Students can raise complaints and track their progress, staff members can manage assigned complaints and update their status, and administrators can oversee users, departments, assignments, and complaint analytics.

The system aims to improve communication, transparency, accountability, and efficiency in handling campus-related grievances and maintenance requests.

---

## 1. Live Application

CampusCare is deployed using cloud-based services.

| Component | Platform |
|---|---|
| Frontend | Cloudflare Pages |
| Backend | Render |
| Database | TiDB Cloud |

**Live Frontend:**  
https://campuscare-mob.pages.dev

The frontend communicates with the Spring Boot REST API hosted on Render. The backend connects to the TiDB Cloud database for persistent data storage.

Note: The backend service URL should be configured according to the active Render deployment.

---

## 2. Key Features

### 2.1 Student Module

The student module allows students to submit and monitor campus complaints.

- Student registration and secure login.
- Role-based student dashboard.
- Submit campus complaints with relevant details.
- Select complaint category and department.
- Provide complaint location and description.
- Upload an optional complaint image.
- View previously submitted complaints.
- Track complaint status and progress.
- View staff remarks and complaint updates.
- Monitor the resolution of submitted complaints.

### 2.2 Staff Module

The staff module helps staff members manage complaints assigned to them.

- Secure staff login.
- Role-based staff dashboard.
- View complaints assigned to the logged-in staff member.
- Access complete complaint details.
- Update complaint status.
- Add remarks while updating complaint progress.
- Track assigned maintenance and grievance tasks.
- View the current status of assigned complaints.

Staff members can access and update only their own assigned complaints through the backend's authorization and ownership validation.

### 2.3 Administrator Module

The administrator module provides centralized control over grievance management.

- Dedicated administrator dashboard.
- Manage student and staff information.
- Manage departments.
- View all submitted complaints.
- Access complaint details and information.
- Monitor complaint status and progress.
- Assign complaints directly from the Complaint Management table.
- Select available staff members through the assignment dropdown.
- Receive assignment confirmation.
- View assigned staff information.
- Monitor complaint statistics and analytics.
- Oversee grievance resolution activities.

**Staff Assignment Functionality**

Administrators can assign a submitted complaint directly from the complaints table:

1. Open Complaint Management.
2. Identify a complaint with `SUBMITTED` status.
3. Select an available staff member from the dropdown.
4. Click the Assign button.
5. The system processes the assignment through the backend.
6. The complaint status changes to `ASSIGNED`.
7. The assigned staff information is displayed in the complaints table.

The backend validates the staff role and prevents duplicate assignments.

---

## 3. Complaint Management Workflow

CampusCare follows a structured complaint lifecycle.

| Status | Description |
|---|---|
| `SUBMITTED` | A student has successfully submitted a complaint. |
| `ASSIGNED` | An administrator has assigned the complaint to a staff member. |
| `IN_PROGRESS` | The assigned staff member is working on the complaint. |
| `RESOLVED` | The complaint has been resolved. |

### Workflow Overview

1. **Complaint Submission:** A student submits a complaint with the relevant category, department, location, description, and optional image.
2. **Initial Status:** The complaint is saved with the `SUBMITTED` status.
3. **Administrator Review:** The administrator reviews the submitted complaint.
4. **Staff Assignment:** The administrator selects an appropriate staff member and assigns the complaint.
5. **Assignment Confirmation:** The backend records the assignment and updates the complaint status to `ASSIGNED`.
6. **Complaint Processing:** The assigned staff member accesses the complaint and updates its progress.
7. **Status Updates:** Staff members update the complaint status and add relevant remarks.
8. **Resolution:** Once the issue is resolved, the complaint is marked `RESOLVED`.
9. **Student Tracking:** Students can monitor the complaint's progress through their dashboard.

This workflow supports transparent complaint handling and clear responsibility throughout the resolution process.

---

## 4. Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React 19, Vite |
| UI and Icons | CSS, Lucide React |
| HTTP Client | Axios |
| Backend | Java 17, Spring Boot |
| Web Framework | Spring MVC |
| Security | Spring Security, JWT Authentication |
| Data Access | Spring Data JPA, Hibernate |
| Database | MySQL / TiDB Cloud |
| API Testing | Postman |
| Build Tool | Maven |
| Frontend Package Manager | npm |
| Version Control | Git, GitHub |
| Frontend Hosting | Cloudflare Pages |
| Backend Hosting | Render |
| Cloud Database Hosting | TiDB Cloud |

---

## 5. Project Architecture

CampusCare follows a frontend-backend-database architecture.

### Frontend Layer

The frontend is developed using React and Vite.

Responsibilities include:
- User registration and login interfaces.
- Student, staff, and administrator dashboards.
- Complaint submission and tracking.
- Complaint assignment interface.
- API communication through Axios.
- Displaying complaint information and status updates.

### Backend Layer

The backend is developed using Java and Spring Boot.

Responsibilities include:
- Authentication and authorization.
- REST API development.
- Complaint management.
- User and department management.
- Staff assignment operations.
- Complaint status updates.
- Database operations.
- Request validation and access control.

### Database Layer

The application uses a MySQL-compatible relational database.

Responsibilities include:
- Storing user information.
- Maintaining department records.
- Storing complaint details.
- Managing complaint assignments.
- Maintaining complaint status and related information.

The application uses MySQL-compatible database technology locally and TiDB Cloud for the deployed environment.

### Architecture Flow

```text
          STUDENT / STAFF / ADMIN
                    |
                    v
             REACT FRONTEND
                (Vite)
                    |
                    | HTTP / REST API
                    | JWT Authentication
                    v
           SPRING BOOT BACKEND
                    |
          +---------+---------+
          |         |         |
          v         v         v
       Security  Services  Controllers
          |         |         |
          +---------+---------+
                    |
                    v
             SPRING DATA JPA
                HIBERNATE
                    |
                    v
             MYSQL / TIDB
```

---

## 6. Project Structure

```text
CollegeGrievanceSystem/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── assets/
│   │   ├── App.jsx
│   │   └── ...
│   │
│   ├── package.json
│   ├── package-lock.json
│   ├── vite.config.js
│   └── index.html
│
├── grievance/
│   ├── src/
│   │   ├── main/
│   │   │   ├── java/
│   │   │   │   └── com/college/grievance/
│   │   │   │       ├── config/
│   │   │   │       ├── controller/
│   │   │   │       ├── dto/
│   │   │   │       ├── entity/
│   │   │   │       ├── repository/
│   │   │   │       ├── security/
│   │   │   │       └── service/
│   │   │   │
│   │   └── resources/
│   │       └── application.properties
│   │
│   │   └── test/
│   │
│   ├── pom.xml
│   ├── mvnw
│   └── mvnw.cmd
│
├── .gitignore
├── .gitattributes
└── README.md
```

The structure above represents the major application components. Individual files and packages may vary as development progresses.

---

## 7. Prerequisites

Install the following software before running the project locally:

- Java Development Kit (JDK) 17 or newer.
- Node.js 20.19+ or 22.12+.
- npm.
- MySQL Server 8 or newer, or a compatible MySQL database.
- Git.
- Visual Studio Code or another suitable IDE.
- Postman (recommended for API testing).

The backend includes a Maven wrapper, so a separate Maven installation is generally not required.

---

## 8. Installation and Local Setup

Follow these instructions to run CampusCare on your local machine.

### Step 1: Clone the Repository

```bash
git clone https://github.com/surajnaikwade-cmyk/-CollegeGrievanceSystem.git
```

Navigate to the project directory:

```bash
cd CollegeGrievanceSystem
```

### Step 2: Configure the Database

Start MySQL Server and open MySQL Workbench or a MySQL terminal.

Create the database:

```sql
CREATE DATABASE college_grievance
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Create an application database user:

```sql
CREATE USER 'grievance_app'@'localhost'
IDENTIFIED BY 'YOUR_MYSQL_PASSWORD';

GRANT ALL PRIVILEGES ON college_grievance.*
TO 'grievance_app'@'localhost';

FLUSH PRIVILEGES;
```

If the application user already exists, update its password using `ALTER USER` rather than creating it again.

### Step 3: Configure Backend Environment Variables

The backend reads database credentials and the JWT signing secret through environment variables.

On Windows PowerShell:

```powershell
$env:DB_HOST="localhost"
$env:DB_PORT="3306"
$env:DB_NAME="college_grievance"
$env:DB_USERNAME="grievance_app"
$env:DB_PASSWORD="YOUR_MYSQL_PASSWORD"
$env:JWT_SECRET="YOUR_STRONG_SECRET"
```

On Linux or macOS:

```bash
export DB_HOST=localhost
export DB_PORT=3306
export DB_NAME=college_grievance
export DB_USERNAME=grievance_app
export DB_PASSWORD=YOUR_MYSQL_PASSWORD
export JWT_SECRET=YOUR_STRONG_SECRET
```

Use a strong, sufficiently long JWT secret appropriate for the application's signing configuration.

Make sure these environment variables are configured in the same terminal session used to start the backend.

Never commit actual database passwords or JWT secrets to GitHub.

### Step 4: Start the Spring Boot Backend

Open a terminal at the project root:

```bash
cd grievance
```

Run the backend.

**Windows:**

```powershell
.\mvnw.cmd spring-boot:run
```

**Linux or macOS:**

```bash
./mvnw spring-boot:run
```

The backend normally starts at:

```text
http://localhost:8080
```

### Step 5: Configure and Start the Frontend

Open another terminal at the project root:

```bash
cd frontend
```

Install the frontend dependencies:

```bash
npm install
```

Configure the frontend API base URL using the environment variable or configuration mechanism supported by the project. For local development, it must point to:

```text
http://localhost:8080
```

For deployment, it must point to the active Render backend URL.

Start the Vite development server:

```bash
npm run dev
```

Open the local frontend URL:

```text
http://localhost:5173
```

The frontend and backend should both be running for the application to function correctly.

---

## 9. Demo Login Credentials

The development environment initializes demo accounts when they do not already exist.

| Role | Username | Password |
|---|---|---|
| Student | `student01` | `student123` |
| Staff | `staff01` | `staff123` |
| Administrator | `admin` | `admin123` |

**Important:**

These credentials are intended only for development and demonstration purposes.

- Do not use these credentials in a production environment.
- Change or disable default accounts before public deployment.
- Never expose administrator credentials in a publicly accessible repository.
- Use secure passwords for all real accounts.

---

## 10. API Overview

The Spring Boot backend exposes RESTful APIs under the `/api` base path.

| Module | Endpoint | Description |
|---|---|---|
| Authentication | `POST /api/auth/register` | Student registration |
| Authentication | `POST /api/auth/login` | User login |
| Student Dashboard | `/api/student/dashboard/**` | Student dashboard operations |
| Staff Dashboard | `/api/staff/dashboard/**` | Staff dashboard operations |
| Admin Dashboard | `/api/admin/dashboard/**` | Administrator dashboard operations |
| Complaints | `/api/complaints/**` | Complaint management |
| Departments | `/api/departments/**` | Department management |
| Users | `/api/users/**` | User management |
| Assignments | `/api/assignments/**` | Complaint assignment operations |

### Important Assignment APIs

**Assign a complaint to a staff member:**

```http
POST /api/assignments/{complaintId}/staff/{staffId}
```

This administrator-protected endpoint assigns a complaint to a selected staff member.

**Retrieve assignments:**

```http
GET /api/assignments
```

This endpoint provides assignment information for authorized administrators.

**Update complaint status as assigned staff:**

```http
PUT /api/staff/dashboard/complaints/{complaintId}/status
```

This endpoint allows authorized staff members to update the status of complaints assigned to them.

### Authentication

Protected endpoints require a valid JWT bearer token.

Example authorization header:

```http
Authorization: Bearer YOUR_JWT_TOKEN
```

The backend validates the token and checks the user's authorization before allowing access to protected operations.

Student registration is publicly accessible, while staff registration and administrative operations are restricted according to the application's role-based authorization rules.

---

## 11. Security Implementation

CampusCare incorporates security mechanisms to protect application resources and user information.

### JWT Authentication

- Users authenticate through the login API.
- The backend issues a JWT after successful authentication.
- The frontend uses the token when accessing protected APIs.
- Protected backend endpoints validate authentication.

### Password Security

- Passwords are hashed using BCrypt.
- Plain-text passwords are not stored in the database.

### Role-Based Authorization

The application supports three primary roles:

- `ROLE_STUDENT`
- `ROLE_STAFF`
- `ROLE_ADMIN`

Each role has access to the operations permitted for that role.

### Staff Assignment Security

- Only authorized administrators can assign complaints.
- The backend validates that the selected user has the staff role.
- Duplicate assignments are prevented.
- Staff members can update only their own assigned complaints.

### Environment-Based Configuration

- Database credentials are managed through environment variables.
- JWT signing secrets are configured separately from application source code.
- Production CORS settings restrict browser access to approved frontend origins.

---

## 12. Deployment Architecture

CampusCare is deployed using the following cloud services.

### Frontend — Cloudflare Pages

The React and Vite frontend is hosted on Cloudflare Pages.

- Connected to the GitHub repository.
- Uses the `main` branch for production deployments.
- Supports automatic deployments after GitHub updates.
- Serves the application through HTTPS.

Live URL:

https://campuscare-mob.pages.dev

### Backend — Render

The Spring Boot backend is hosted on Render.

- Runs the Java-based REST API.
- Handles authentication and authorization.
- Processes complaint submissions and assignments.
- Communicates with the TiDB Cloud database.
- Uses environment variables for production configuration.

The frontend must use the active Render service URL as its API base URL.

### Database — TiDB Cloud

TiDB Cloud provides the cloud-hosted MySQL-compatible database.

- Stores application users and complaint information.
- Maintains assignment and department records.
- Supports database connectivity from the deployed backend.
- Uses secure database connection configuration.

### Production Environment Variables

The backend requires the following environment variables:

| Variable | Purpose |
|---|---|
| `DB_HOST` | Database hostname |
| `DB_PORT` | Database port |
| `DB_NAME` | Database name |
| `DB_USERNAME` | Database username |
| `DB_PASSWORD` | Database password |
| `JWT_SECRET` | JWT signing secret |
| `PORT` | Backend service port |

Configure these values through the hosting provider's environment-variable settings. Do not place real credentials in the repository.

---

## 13. Testing and Build Verification

The project has been tested through local execution, API testing, frontend production builds, and backend Maven builds.

### Frontend Build

Run:

```bash
cd frontend
npm run build
```

This command generates an optimized production build using Vite.

### Backend Build and Tests

Run:

```bash
cd grievance
```

Then:

```powershell
.\mvnw clean package
```

The backend build was successfully verified with:

- Java 17 compilation.
- 36 source files compiled.
- 1 automated test executed.
- 0 test failures.
- 0 test errors.
- Executable Spring Boot JAR generated.

### API Testing

Postman can be used to test:

- User registration and login.
- JWT authentication.
- Complaint submission.
- Complaint retrieval.
- Staff assignment.
- Complaint status updates.
- Role-based access restrictions.

### Functional Testing

The following major workflows have been verified during development:

- Student complaint submission.
- Administrator complaint management.
- Staff selection and complaint assignment.
- Assignment confirmation.
- Complaint status transition from `SUBMITTED` to `ASSIGNED`.
- Frontend production build.
- Backend Maven build and test execution.

---

## 14. Production Considerations

Before using CampusCare in a production environment:

- Use strong database credentials.
- Replace development JWT secrets with secure production secrets.
- Change or disable default demo accounts.
- Configure the production frontend API URL.
- Restrict CORS to the intended frontend domain.
- Use HTTPS for all application communication.
- Review database permissions.
- Configure appropriate database backups.
- Review file upload restrictions and storage configuration.
- Disable unnecessary development settings and SQL logging.
- Review database schema management before production upgrades.
- Monitor backend availability and application logs.

Free hosting services may have resource limits, sleep behavior, or temporary availability constraints. These should be considered when using the deployed application for demonstrations.

---

## 15. Future Enhancements

Potential future improvements include:

- Email and SMS notifications for complaint updates.
- Real-time complaint status notifications.
- Advanced complaint filtering and search.
- Improved analytics and reporting dashboards.
- Complaint priority and escalation management.
- More detailed staff performance reports.
- Improved image and document management.
- Mobile-friendly enhancements.
- Additional administrative reporting capabilities.

---

## 16. Version Control

The project uses Git and GitHub for source code management.

**GitHub Repository:**

https://github.com/surajnaikwade-cmyk/-CollegeGrievanceSystem

To retrieve the latest version:

```bash
git pull origin main
```

To upload future changes:

```bash
git add .
git commit -m "Describe your changes"
git push origin main
```

The connected Cloudflare Pages deployment can automatically publish frontend changes pushed to the configured production branch.

---

## 17. License

No license has been added to this repository yet.

All rights are reserved by default unless a license is added. Add a suitable `LICENSE` file if you intend to permit reuse, modification, or distribution.

---

## 18. Project Summary

**College Grievance System (CampusCare)** is a centralized web application designed to improve campus communication and grievance management.

By connecting students, staff members, and administrators through a structured digital workflow, the platform makes complaint submission, staff assignment, progress monitoring, and resolution more organized and transparent.

The project demonstrates practical implementation of full-stack web development using React, Spring Boot, REST APIs, Spring Security, JWT authentication, relational database management, and cloud deployment.

**CampusCare — Better Campus Communication. Transparent Grievance Management. Efficient Resolution.**
