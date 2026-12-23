# 🎓 STUDENTS ASSEMBLY: Student Management System

A Java Spring Boot web application for managing students, courses, and course enrollments. Built with Spring MVC, Spring Data JPA, Spring Security, Thymeleaf, and a MySQL-compatible database.

**Live Demo:** https://students-assembly.onrender.com

**Repository:** https://github.com/subhamkar-codes/student-management-system

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Features](#-features)
- [How This Project Was Built](#-how-this-project-was-built)
- [Tech Stack](#-tech-stack)
- [Project Architecture](#-project-architecture)
- [Authentication and Security](#-authentication-and-security)
- [Courses Module](#-courses-module)
- [Students Module](#-students-module)
- [Logging and Exception Handling](#-logging-and-exception-handling)
- [Database Configuration](#-database-configuration)
- [Getting Started](#-getting-started)
- [Deployment](#-deployment)
- [Future Improvements](#-future-improvements)
- [Author](#-author)

---

## 🚀 Project Overview

STUDENTS ASSEMBLY is a web-based Student Management System developed using Java and the Spring ecosystem.

The application provides a centralized platform for managing student records and course information, with authentication, database persistence, search, filtering, and pagination.

The project follows a layered architecture to separate controllers, services, repositories, entities, and DTOs.

### Project Status

**Completed**

Implemented functionality includes:

- Authentication with login and logout.
- User self-registration.
- BCrypt password hashing.
- Initial administrator seeding.
- Student management.
- Course management.
- Search and status filtering.
- Pagination.
- Centralized exception handling.
- Structured application logging.
- MySQL-compatible database integration.
- Docker-based deployment on Render.

## ✨ Features

### Authentication and Security

- Spring Security authentication.
- User registration and login.
- BCrypt password hashing.
- Duplicate username validation.
- CSRF protection.
- Environment-based initial admin account seeding.

### Student Management

- Add, view, update, and delete student records.
- Search students using keywords.
- Filter students by active/inactive status.
- Paginated student listings.
- Registration number and email uniqueness validation.
- Student profile and detail views.

### Course Management

- Create, view, update, and delete courses.
- Search courses by name or course code.
- Filter courses by active/inactive status.
- Paginated course listings.
- Duplicate course-code validation.
- Quick course lookup using course codes.

### Application Infrastructure

- Layered MVC architecture.
- Spring Data JPA persistence.
- DTO-based data transfer.
- Transactional service layer.
- Centralized exception handling.
- SLF4J and Logback logging.
- Responsive Thymeleaf interface.

## 🛠️ How This Project Was Built

This project combines independent development with guided learning.

- **Independent development:** Implementing features, connecting application layers, testing, debugging, and adapting the application to its requirements.
- **Tutorial-based learning:** Using YouTube tutorials to understand Spring Boot, Spring Data JPA, Spring Security, and Thymeleaf.
- **AI-assisted development:** Using AI tools for debugging assistance, code reviews, refactoring suggestions, and documentation.

Tutorials and AI tools are learning resources. I read, run, debug, and work to understand the code I commit.

## 💻 Tech Stack

| Category | Technologies |
|---|---|
| Language | Java 27 |
| Backend Framework | Spring Boot 4.1.2 |
| Web Framework | Spring MVC |
| Persistence | Spring Data JPA, Hibernate |
| Security | Spring Security |
| Validation | Jakarta Bean Validation |
| Object Mapping | ModelMapper |
| Logging | SLF4J, Logback |
| Database | MySQL, TiDB Cloud |
| Frontend | Thymeleaf, HTML, CSS, JavaScript |
| UI Framework | Bootstrap 5, Bootstrap Icons |
| Build Tool | Maven |
| Deployment | Docker, Render |

## 🏗️ Project Architecture

The application follows a layered MVC architecture.

| Layer | Responsibility |
|---|---|
| Controller | Handles HTTP requests and application navigation. |
| Service | Contains business logic and transactional operations. |
| Repository | Handles database operations using Spring Data JPA. |
| Entity | Represents persistent database objects. |
| DTO | Transfers validated application data between layers. |
| View | Renders the user interface using Thymeleaf. |
| Configuration | Handles application security and other configurations. |

This separation makes the application easier to maintain, test, and extend.

## 🔐 Authentication and Security

Authentication is implemented using Spring Security.

| Component | Responsibility |
|---|---|
| `Springconfig` | Configures the `SecurityFilterChain`, route permissions, form login, and password encoder. |
| `AuthController` | Handles login and registration endpoints. |
| `Users` | Represents application user accounts. |
| `UsersRepository` | Handles user persistence and username lookup. |
| `DataInitializer` | Creates the initial administrator account using an environment variable. |
| `BCryptPasswordEncoder` | Hashes passwords before persistence. |
| `login.html` | Login interface. |
| `register.html` | Registration interface. |

Security features include:

- BCrypt password hashing.
- CSRF protection.
- Duplicate username checks.
- Protected application routes.
- Environment-based administrator password configuration.

## 📚 Courses Module

The Courses module uses a layered architecture.

| Component | Responsibility |
|---|---|
| `CourseDTO` | Carries course data and validation constraints. |
| `CourseRepository` | Provides database queries, search, filtering, and pagination. |
| `CourseService` | Defines course-related business operations. |
| `CourseServiceImpl` | Implements transactional business logic. |
| `CourseController` | Handles course-related HTTP requests. |
| `GlobalExceptionHandler` | Handles application exceptions centrally. |

### Course Routes

| HTTP Method | Endpoint | Purpose |
|---|---|---|
| GET | `/courses` | List courses with search, filtering, and pagination. |
| GET | `/courses/new` | Display the course creation form. |
| POST | `/courses/save` | Create a course. |
| GET | `/courses/view/{id}` | View course details. |
| GET | `/courses/view/by-code` | Find a course by code. |
| GET | `/courses/edit/{id}` | Display the edit form. |
| POST | `/courses/update/{id}` | Update a course. |
| POST | `/courses/delete/{id}` | Delete a course. |

Course codes are normalized before processing, and duplicate course codes are prevented.

## 👨‍🎓 Students Module

The Students module follows the same layered MVC architecture.

| Component | Responsibility |
|---|---|
| `Students` | Represents student database records. |
| `StudentDTO` | Transfers and validates student data. |
| `StudentRepository` | Handles persistence, search, filtering, and pagination. |
| `StudentService` | Defines student-related business operations. |
| `StudentServiceImpl` | Implements transactional business logic. |
| `StudentController` | Handles student-related HTTP requests. |

### Student Data

Student records include:

- Student name.
- Registration number.
- Email.
- Phone number.
- Program.
- Semester.
- Address.
- Active status.
- Creation timestamp.

### Student Routes

| HTTP Method | Endpoint | Purpose |
|---|---|---|
| GET | `/students` | List students with search, filtering, and pagination. |
| GET | `/students/new` | Display the student creation form. |
| POST | `/students/save` | Create a student. |
| GET | `/students/view/{id}` | View student details. |
| GET | `/students/view/by-reg` | Find a student by registration number. |
| GET | `/students/edit/{id}` | Display the edit form. |
| POST | `/students/update/{id}` | Update a student. |
| POST | `/students/delete/{id}` | Delete a student. |

Registration numbers and email addresses are normalized and checked for duplicates before persistence.

## 🧾 Logging and Exception Handling

### Logging

Logging is configured using `logback-spring.xml`.

- Console logging.
- Daily rolling log files.
- DEBUG-level logging for the application package `com.project1.StudentManagement`.
- SLF4J integration across application components.

### Exception Handling

`GlobalExceptionHandler` centralizes application exception handling, helping maintain consistent error handling and user-facing feedback.

## 🗄️ Database Configuration

The application uses a MySQL-compatible relational database.

### Local Development

Local development uses MySQL with the database:

`student_mgmt_db`

The local datasource configuration is maintained in:

`src/main/resources/application.properties`

Example:

```properties
spring.application.name=StudentManagement

spring.datasource.url=jdbc:mysql://localhost:3306/student_mgmt_db?serverTimezone=UTC
spring.datasource.username=root
spring.datasource.password=YourNewStrongPassword

spring.jpa.hibernate.ddl-auto=update
```

Replace the example credentials with your own local database credentials.

### Production Database

The deployed application uses **TiDB Cloud**, a MySQL-compatible cloud database.

Production database configuration is supplied through environment variables rather than committing production credentials to the repository.

| Environment Variable | Purpose |
|---|---|
| `SPRING_DATASOURCE_URL` | Production database connection URL. |
| `SPRING_DATASOURCE_USERNAME` | Database username. |
| `SPRING_DATASOURCE_PASSWORD` | Database password. |
| `APP_SEED_ADMIN_PASSWORD` | Initial administrator password. |

Keep all production credentials private.

## ⚙️ Getting Started

### Prerequisites

- JDK 27.
- Git.
- MySQL Server.
- Maven Wrapper (included in the repository).

### 1. Clone the Repository

```bash
git clone https://github.com/subhamkar-codes/student-management-system.git
cd student-management-system
```

### 2. Create the Database

Create a local MySQL database:

```sql
CREATE DATABASE student_mgmt_db;
```

### 3. Configure Database Credentials

Open:

`src/main/resources/application.properties`

Configure your local MySQL username and password.

### 4. Configure the Admin Password

Set the `APP_SEED_ADMIN_PASSWORD` environment variable.

**Windows PowerShell:**

```powershell
$env:APP_SEED_ADMIN_PASSWORD="your_secure_password"
```

**Linux / macOS:**

```bash
export APP_SEED_ADMIN_PASSWORD=your_secure_password
```

### 5. Build the Application

**Windows:**

```powershell
.\mvnw.cmd clean package
```

**Linux / macOS:**

```bash
./mvnw clean package
```

### 6. Run the Application

**Windows:**

```powershell
.\mvnw.cmd spring-boot:run
```

**Linux / macOS:**

```bash
./mvnw spring-boot:run
```

Once the application starts, open:

**http://localhost:8080**

You can log in using the seeded administrator account or register a new user.

## ☁️ Deployment

STUDENTS ASSEMBLY is deployed using **Render** with a Dockerfile-based deployment.

### Production Architecture

| Component | Technology |
|---|---|
| Source Code | GitHub |
| Application Hosting | Render |
| Containerization | Docker |
| Database Hosting | TiDB Cloud |
| Backend | Java and Spring Boot |

### Deployment Configuration

The production deployment uses:

- A Dockerfile maintained in the repository.
- Render for application hosting.
- TiDB Cloud for database persistence.
- Environment variables for database credentials.
- `APP_SEED_ADMIN_PASSWORD` for initial administrator seeding.

The Docker configuration exposes port `8080` by default and uses Render's provided `PORT` environment variable when deployed.

**Live Application:** https://students-assembly.onrender.com

## 🔮 Future Improvements

Potential areas for further development:

- Role-based access control with additional user roles.
- Enrollment management enhancements.
- REST API development.
- Automated testing.
- Improved reporting and analytics.
- Additional administrative features.

## 👨‍💻 Author

**Subham Kar**

BCA Student | Java Backend Development | Spring Boot | DSA | SQL

- **GitHub:** https://github.com/subhamkar-codes
- **Portfolio:** https://subhamkar-codes.github.io

---

*Built with Java, Spring Boot, curiosity, and plenty of debugging.*
