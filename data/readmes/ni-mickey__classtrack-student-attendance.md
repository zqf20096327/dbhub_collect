# ClassTrack — Student Class Attendance Management System

ClassTrack is a browser-based attendance management application for universities, TVET colleges and other higher-learning institutions. It combines a responsive lecturer interface with Supabase authentication and cloud-backed attendance records.

## Core capabilities

- **Supabase authentication** for lecturer and student accounts.
- **Role-based access** for administrators, lecturers and students.
- **Class and roster management** with admission-number normalization.
- **Attendance recording** for Present, Absent, Late and Excused statuses.
- **QR attendance sessions** with time-limited student check-in.
- **Automatic session finalization** through the Supabase expiry worker when its scheduled job is enabled.
- **Lecturer teaching sign-ins** and session activity records.
- **Institution-wide administrator audit views** with read-only access to attendance and teaching activity.
- **Attendance reports**, searchable registers, CSV export and JSON backup/restore.
- **Student identity linking** using verified email and admission-number matching.
- **Responsive lecturer and student interfaces** for desktop and mobile.

## Roles and access

| Role | Access |
|---|---|
| Administrator | Institution-wide audit and account administration; attendance and live lecturer activity are read-only. |
| Lecturer | Manage owned classes, student rosters, attendance sessions and class reports. |
| Student | Link a verified account to an existing roster record and check in through an active class QR session. |

Administrator privileges are assigned through trusted database/service-role operations. Public sign-up does not grant administrator access.

## Technology

- HTML5, CSS3 and vanilla JavaScript
- Supabase Auth
- Supabase Postgres and Row Level Security
- Supabase SQL functions and RPCs
- Browser localStorage for local workspace/cache state
- QRCode.js for QR rendering

## Data and deployment notes

ClassTrack uses Supabase for authenticated accounts and shared class, student, attendance, session, sign-in and audit data. The browser also keeps local workspace state for interface continuity; local browser storage is not the authoritative shared database.

The Supabase migrations in supabase/migrations define the database objects, access policies, role checks, student identity linking and attendance finalization logic. Apply migrations in their intended order and verify the scheduled expiry worker in the Supabase project before relying on automatic session closure.

The Supabase publishable key is used by the browser client. Never place a Supabase service-role key or other privileged credential in frontend code.

## Operational checks

- Confirm all migrations have been applied to the intended Supabase project.
- Verify Row Level Security and role-based access with separate administrator, lecturer and student accounts.
- Confirm administrator accounts are provisioned through a trusted process.
- Verify the expired-attendance worker is scheduled and that its execution is monitored.
- Use fictional data for public demonstrations and protect real student information.

## Supporting documentation

- [Global administrator portal setup](supabase/GLOBAL_ADMIN_PORTAL_SETUP.md)
- [Student identity and enrollment setup](supabase/STUDENT_IDENTITY_SETUP.md)

## Project status

The repository contains the ClassTrack browser application, Supabase migrations and setup documentation. Production readiness depends on the target Supabase project's migration state, secrets, role provisioning and live access-policy tests.

## Author

Developed by Mickoryn

© 2026 Mickoryn. All rights reserved.
