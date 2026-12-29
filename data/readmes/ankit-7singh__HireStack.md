# HireStack

Secure Role-Based Job Recruitment Management System with Explainable ATS-Based Candidate Matching.

## Stack
Java 21, Spring Boot 4.1.1, Spring Security 7, Spring Data JPA/Hibernate, MySQL 8.4, Flyway, PDFBox 3.0.3, Mailpit, Bootstrap 5.3.3, vanilla JavaScript.

## Current authentication
Local email/password only. Microsoft Entra App Registration is a future integration and is intentionally not wired into this local build. No SCIM or cloud identity provider is used.

## Run on Windows
1. Install Temurin JDK 21 and Docker Desktop.
2. Install VS Code with Extension Pack for Java and Spring Boot Extension Pack.
3. Open this folder (the folder containing `pom.xml`).
4. Start services: `docker compose up -d`.
5. Copy `.env.example` to `.env` and replace each `replace_me` value with local settings. Spring Boot does not automatically load a plain `.env` file, so export the required values in the VS Code PowerShell terminal before starting the app.
6. In VS Code terminal run `mvn clean spring-boot:run`.
7. Open `http://localhost:8080` and Mailpit at `http://localhost:8025`.

If Maven is not available as `mvn`, install Maven separately or use the Maven support in VS Code; the project intentionally has no Maven wrapper per the specification.

## Container deployment
The root Dockerfile builds with Java 21 and runs Flyway migrations at startup. Configure `PORT=8080`, `DB_URL`, `DB_USERNAME`, `DB_PASSWORD`, `HIRESTACK_ADMIN_PASSWORD`, `MAIL_HOST`, `MAIL_USERNAME`, `MAIL_PASSWORD`, `MAIL_FROM`, and `APP_BASE_URL` in the deployment environment. Set `SESSION_COOKIE_SECURE=true` behind Vercel HTTPS. JDBC-backed sessions persist in MySQL, and the browser uses same-origin relative `/api` requests, so no cross-origin CORS setup is needed.

CV files are stored under `CV_STORAGE_DIR`, defaulting to `/tmp/hirestack-cvs` in containers. Container filesystems can be replaced between invocations; use persistent object storage for CV bytes in production. CV metadata and extracted text remain in MySQL. If the host blocks outbound SMTP or delivery is unreliable, use an HTTPS mail API provider; the current application is configured for SMTP.

## Database
Docker Compose creates the MySQL database and user using `DB_USERNAME` and `DB_PASSWORD`; set `DB_ROOT_PASSWORD` separately for the MySQL root account. Set `DB_URL` to the JDBC URL for that database. Flyway owns the schema and applies V1 through V5 on startup.

## Future Entra settings
See `docs/ENTRA-FUTURE-CONFIG.md` and `docs/PROJECT-REQUIREMENTS.md`. The variables in `.env.example` are placeholders for the future OIDC phase only; they are not used by the current application.
Register `HireStack` as a Web app in Microsoft Entra, OIDC/Authorization Code, with a configurable callback such as `http://localhost:8080/login/oauth2/code/azure`. Do not put client secrets in source code. This is documentation only until the future authentication phase.
