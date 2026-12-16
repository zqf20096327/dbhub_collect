# 📋 Student Attendance System (Dynamic QR & Geofence)

![Java](https://img.shields.io/badge/Java-17-orange?logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.3.5-brightgreen?logo=springboot&logoColor=white)
![Database](https://img.shields.io/badge/Database-TiDB%20Cloud%20%2F%20MySQL-blue?logo=mysql&logoColor=white)
![Frontend](https://img.shields.io/badge/Frontend-JSP%20%7C%20Bootstrap%205-purple?logo=bootstrap&logoColor=white)
![Build](https://img.shields.io/badge/Build-Maven-red?logo=apachemaven&logoColor=white)

A secure, role-based web application built with **Advanced Java (Spring Boot, Spring MVC, JSP, JDBC, Spring AOP)** to automate classroom attendance. Developed as an **F.Y. M.C.A. (Semester I)** Advanced Java Mini Project at **Guru Nanak Institute of Management Studies (GNIMS), Mumbai**.

---

## 📖 Overview

Traditional attendance methods—calling roll numbers or passing around paper signature sheets—consume valuable lecture time, invite proxy attendance, and require tedious manual percentage calculations. 

The **Student Attendance System** replaces manual roll calls with a **stateless, time-limited rotating QR code** combined with **GPS geofencing** and **single-device enforcement**. Teachers project a live QR code that refreshes every **5 seconds**, and students scan it using their smartphones to mark their presence instantly.

---

## ✨ Key Features

### 🔐 Role-Based Access Control (RBAC)
* **Coordinator:** Full administrative control over students, teachers, subjects, teacher-subject mappings, active user sessions, and system-wide reports.
* **Teacher:** Start/close/delete lectures for assigned subjects, display live rotating QR codes, mark attendance manually as a backup, and view subject-wise attendance and defaulter lists.
* **Student:** Scan live QR codes via native phone camera or in-app scanner, track real-time subject-wise attendance percentages, and view exact lectures needed to maintain the **75% threshold**.

### 📲 Dynamic QR & Anti-Proxy Engine
* **5-Second Rotating Tokens:** Generated using `HMAC-SHA256(secret, lectureId:timeSlot)`. Tokens expire within 5–10 seconds, preventing screenshot sharing.
* **One-Phone-Per-Student Rule:** Browser device identifiers prevent multiple students from marking attendance using the same smartphone during a single lecture.
* **GPS Geofencing (Haversine Formula):** Verifies that the student's physical coordinates fall within the configured campus radius (default: `150m`, accounting for GPS accuracy).
* **Live Classroom Dashboard:** Displays real-time present counts, latest check-ins, and a full-screen mode optimized for classroom projectors.

### 📊 Automated Analytics & Defaulter Tracking
* **75% Rule Enforcement:** Automatically computes attendance percentages (rounded down to 1 decimal place to prevent false passes) and highlights defaulters (`< 65%` in red, `65%–74.9%` in amber, `≥ 75%` in green).
* **Recovery Calculator:** Calculates the exact number of consecutive lectures a student must attend to reach 75% using the formula:
  $$n = \lceil (75t - 100p) \div 25 \rceil = 3t - 4p$$

### 🛡️ Enterprise Security & Platform Architecture
* **Password Security:** BCrypt hashing (`spring-security-crypto`), strict password strength validation, and automatic **15-minute account lockouts** after 5 failed student login attempts.
* **Spring AOP Audit Trail:** Custom `@Audited` annotation and `AuditAspect` log critical actions (and failed/rolled-back attempts) into the database without exposing sensitive credentials.
* **RESTful API:** Standardized JSON endpoints under `/api/v1/` wrapped in a unified `ApiResponse<T>` envelope.
* **Responsive UI:** Built with JSP, JSTL, and Bootstrap 5 featuring persistent **Dark & Light themes**.

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Language** | Java 17 (JDK 17) |
| **Framework** | Spring Boot 3.3.5 (Spring MVC, Spring JDBC / `JdbcTemplate`, Spring AOP, Bean Validation) |
| **Frontend** | JSP, JSTL, HTML5, CSS3, JavaScript, Bootstrap 5 |
| **Database** | TiDB Cloud (MySQL-compatible) / Local MySQL, HikariCP Connection Pool |
| **QR & Geolocation** | ZXing 3.5.3 (QR generation), jsQR 1.4.0 (Browser scanning), HTML5 Geolocation API |
| **Security** | `spring-security-crypto` (BCrypt), `javax.crypto.Mac` (HMAC-SHA256), Custom Servlet Interceptors |
| **Build & Deployment** | Apache Maven, Git/GitHub, Cloudflare Tunnel (HTTPS for mobile camera/GPS access) |

---

## 🏗️ Project Structure

```text
Student_Attendance_System/
├── pom.xml                                      # Maven dependencies and build configuration
└── src/main/
    ├── java/com/group5/attendance/
    │   ├── AttendanceApplication.java           # Spring Boot entry point
    │   ├── api/                                 # REST API controllers (/api/v1/*) & ApiResponse<T>
    │   ├── audit/                               # @Audited annotation & Spring AOP AuditAspect
    │   ├── config/                              # WebConfig (Interceptor registration)
    │   ├── controller/                          # MVC web controllers (Login, QR, Sessions, Reports, CRUD)
    │   ├── dao/                                 # JDBC Data Access Objects & generic CrudDao<T, ID>
    │   ├── exception/                           # Global Web & REST exception handlers
    │   ├── interceptor/                         # AuthInterceptor, RoleInterceptor, SessionTrackerInterceptor
    │   ├── model/                               # Domain entities, DTOs, and validation forms
    │   ├── service/                             # Business logic, QrToken, GeoUtil (Haversine), ReportCalc
    │   └── session/                             # Active HTTP session registry and tracking
    ├── resources/
    │   ├── application.properties               # Shared app & geofence configuration
    │   ├── application-local.properties         # Local secrets & DB credentials (gitignored)
    │   └── schema.sql                           # Relational database schema (8 tables)
    └── webapp/WEB-INF/jsp/                      # JSP views, layouts, dashboards, and scanner UI
```

---

## 🗄️ Database Schema

The relational database (`attendance_db`) consists of **8 normalized tables** defined in `src/main/resources/schema.sql`:
1. `users` — Unified authentication table for Coordinators, Teachers, and Students (with BCrypt hashes, lockout counters, and soft-delete flags).
2. `student` — Student academic profiles (`student_code`, `roll_no`, `class_name`).
3. `subject` — Course subjects (`subject_code`, `subject_name`).
4. `teacher_subject` — Many-to-many mapping linking teachers to assigned subjects.
5. `attendance_session` — Lecture sessions (`OPEN` / `CLOSED`), timestamps, and geofence coordinates.
6. `attendance` — Individual attendance records (`PRESENT` / `ABSENT`), marking method (`QR` / `MANUAL` / `IMPORT`), device ID, and GPS telemetry (`latitude`, `longitude`, `accuracy_m`, `distance_m`).
7. `audit_log` — Immutable trail of system actions, actors, entity changes, and failure reasons.
8. `attendance_request` — Schema support for student attendance correction requests.

---

## 🚀 Getting Started

### Prerequisites
* **JDK 17** or higher
* **Apache Maven** 3.8+
* **TiDB Cloud** account or a local **MySQL 8.0+** instance
* **Cloudflare Tunnel (`cloudflared`)** *(Optional, required for testing camera & GPS on mobile devices over HTTPS)*

### 1. Clone the Repository
```bash
git clone https://github.com/UndefineBehaviour/Student_Attendance_System.git
cd Student_Attendance_System
```

### 2. Initialize the Database
Run the SQL script located at `src/main/resources/schema.sql` on your TiDB Cloud cluster or local MySQL server to create the `attendance_db` database and tables.

### 3. Configure Environment Secrets
Create `src/main/resources/application-local.properties` (this file is ignored by Git to protect credentials) and add your database and campus geofence settings:

```properties
# Database Configuration (TiDB Cloud / MySQL)
spring.datasource.url=jdbc:mysql://<YOUR_HOST>:4000/attendance_db?sslMode=VERIFY_IDENTITY&serverTimezone=Asia/Kolkata
spring.datasource.username=<YOUR_DB_USERNAME>
spring.datasource.password=<YOUR_DB_PASSWORD>
spring.datasource.hikari.connection-init-sql=SET time_zone = '+05:30'

# Reverse Proxy / HTTPS Header Support
server.forward-headers-strategy=framework

# Campus Geofence Configuration
app.geofence.enabled=true
app.geofence.lat=19.0258
app.geofence.lng=72.8563
app.geofence.radius-m=150
```

### 4. Build and Run
```bash
mvn spring-boot:run
```
Access the web interface locally at: **`http://localhost:8080/login`**

### 5. Expose via HTTPS for Mobile QR & GPS Testing
Modern mobile browsers restrict Camera and Geolocation APIs to secure contexts (`HTTPS`). To test on smartphones:
```bash
cloudflared tunnel --url http://localhost:8080
```
Open the generated `https://*.trycloudflare.com` URL on both the classroom projector PC and student mobile devices.

---

## 🔌 REST API Endpoints

All API endpoints are protected by session-based authentication and role interceptors, returning standardized `ApiResponse<T>` JSON payloads under `/api/v1/`:

| Method | Endpoint | Allowed Role(s) | Description |
| :--- | :--- | :--- | :--- |
| `GET`, `POST` | `/api/v1/students` | Coordinator, Teacher | List all students or create a new student |
| `GET`, `PUT`, `DELETE` | `/api/v1/students/{id}` | Coordinator, Teacher | Retrieve, update, or deactivate a student |
| `GET`, `POST` | `/api/v1/teachers` | Coordinator | List all teachers or register a new teacher |
| `GET`, `PUT`, `DELETE` | `/api/v1/teachers/{id}` | Coordinator | Manage teacher profiles and subject assignments |
| `GET`, `POST` | `/api/v1/subjects` | Coordinator, Teacher | List or create academic subjects |
| `GET` | `/api/v1/me` | Student | Retrieve the logged-in student's profile |
| `GET` | `/api/v1/me/attendance` | Student | Retrieve subject-wise attendance statistics |

---

## 👥 Team Members (Group 05 — F.Y. M.C.A.)

* **Parth Borkar** (`26MCA011`) — *Team Leader* | Module Integration, End-to-End Testing, HTTPS Deployment & Documentation
* **Chandrakant Jaiswar** (`26MCA042`) — Database Schema Design, JDBC DAOs, `RowMapper` & Batch Operations
* **Simran Behera** (`26MCA009`) — Frontend UI/UX (JSP, Bootstrap 5), Dark/Light Themes & In-App QR Scanner
* **Prachi Kharage** (`26MCA050`) — Core Attendance Engine, Rotating QR Token Logic, Geofencing & Analytics Reports
* **Mayuri Banewar** (`26MCA007`) — Role-Based Interceptors, BCrypt Security, Account Lockout, AOP Audit Log & REST API

**Project Mentor:** Prof. Ifrah Kampoo  
**Institution:** Guru Nanak Institute of Management Studies (GNIMS), Matunga, Mumbai

---

## 🔮 Future Enhancements

* **OCR / OMR Signature Sheet Cross-Check:** Scan physical university attendance sheets to cross-verify handwritten signatures against digital QR logs.
* **WebAuthn / Passkeys:** Bind student accounts to registered biometric passkeys to eliminate multi-device proxy attempts.
* **Excel Bulk Import:** Apache POI integration for batch importing student and teacher rosters.
* **Student Attendance Requests:** Complete UI workflow for submitting and approving medical/on-duty attendance requests.