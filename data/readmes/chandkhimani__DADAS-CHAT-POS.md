# 🥙 DADAS CHAT POS

### Smart Food Ordering & Restaurant Management System

<p align="center">
  <img src="assets/brand/01_main_logo_reference.png" alt="DADAS CHAT POS Logo" width="220"/>
</p>

<p align="center">
  <strong>A modern Android-based food ordering and restaurant management application.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Android-brightgreen?style=for-the-badge&logo=android" alt="Android"/>
  <img src="https://img.shields.io/badge/Backend-Kotlin-blue?style=for-the-badge&logo=kotlin" alt="Kotlin Backend"/>
  <img src="https://img.shields.io/badge/Database-TiDB-orange?style=for-the-badge" alt="TiDB Database"/>
  <img src="https://img.shields.io/badge/Deployment-Render-purple?style=for-the-badge&logo=render" alt="Render Deployment"/>
</p>

---

## 📌 About the Project

**DADAS CHAT POS** is a food ordering and restaurant management system designed to simplify digital food ordering and restaurant operations.

The project combines an Android application, a backend service, and a database to support customer ordering, menu management, order processing, and administrative operations.

The application provides separate experiences for customers and administrators, helping manage the complete food ordering workflow.

## ✨ Key Features

### 👤 Customer Features
- Customer Registration & Login
- Interactive Food Menu
- Food Categories
- Food Search & Filtering
- Food Item Details
- Cart Management
- Quantity Management
- Checkout & Demo Payment
- Order Placement
- Order History
- Order Status Tracking
- Customer Profile Management
- Saved Addresses
- Favorites
- Spending Limit
- Application Settings

### 🛠️ Admin Features
- Admin Authentication
- Admin Dashboard
- Menu Item Management
- Add, Edit & Manage Categories
- Order Management
- Order Status Updates
- Analytics Dashboard
- Sales and Order Overview

### ⚙️ Technical Features
- Android Application Architecture
- Kotlin-Based Development
- REST API Backend
- Database Integration
- Remote Backend Deployment
- Structured Database Scripts
- Modular Project Organization

## 🧰 Tech Stack

| Category | Technologies |
|---|---|
| Mobile Application | Android, Kotlin |
| Build System | Gradle |
| Backend | Kotlin, Ktor |
| Database | TiDB Cloud / MySQL |
| Authentication | JWT-based Authentication |
| API | REST API |
| Deployment | Render |
| Documentation | Markdown, PDF, PowerPoint |
| Database Scripts | SQL |

## 🏗️ System Architecture

<p align="center">
  <img src="presentation/assets/diagrams/diag_system_arch.png" alt="DADAS CHAT POS System Architecture" width="850"/>
</p>

The system is organized into three primary layers:

1. **Android Application** — Customer and admin interfaces.
2. **Backend Service** — API endpoints, authentication, business logic, and order processing.
3. **Database** — Persistent storage for users, menu items, orders, and application data.

## 📂 Repository Structure

```text
DADAS-CHAT-POS/
│
├── frontend/
│   └── android-app/
│       ├── app/
│       ├── gradle/
│       ├── build.gradle.kts
│       └── settings.gradle.kts
│
├── backend/
│   ├── src/
│   ├── sql/
│   ├── gradle/
│   ├── Dockerfile
│   ├── render.yaml
│   └── build.gradle.kts
│
├── database/
│   ├── scripts/
│   └── README.md
│
├── assets/
│   ├── brand/
│   ├── food-images/
│   └── screenshots/
│
├── documentation/
│   └── android/
│
├── presentation/
│   ├── assets/
│   │   ├── diagrams/
│   │   └── screens/
│   ├── DADAS_CHAT_POS_Advanced_Presentation.pdf
│   └── DADAS_CHAT_POS_Advanced_Presentation.pptx
│
├── .gitignore
└── README.md
```

## 📱 Android Application Documentation

The Android application documentation includes screenshots, workflows, and feature descriptions.

| Module | Documentation |
|---|---|
| 01 | App Launch & Onboarding |
| 02 | Authentication |
| 03 | Customer User Side |
| 04 | Menu & Categories |
| 05 | Cart & Checkout |
| 06 | Order Management |
| 07 | Admin Dashboard |
| 08 | Admin Management |
| 09 | Profile & Settings |
| 10 | Error Handling |
| 11 | Complete User Workflow |
| 12 | Complete Admin Workflow |

Explore the complete documentation in [`documentation/android/`](documentation/android/).

## 🗄️ Database

The project includes SQL scripts for database setup, compatibility checks, seed data, order tables, and schema updates.

Database scripts are available in:

- [`database/scripts/`](database/scripts/)
- [`backend/sql/`](backend/sql/)

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/chandkhimani/DADAS-CHAT-POS.git
cd DADAS-CHAT-POS
```

### 2. Android Application

1. Open the `frontend/android-app` folder in Android Studio.
2. Configure the Android SDK on your local machine.
3. Sync the Gradle project.
4. Configure the required backend API URL.
5. Build and run the application.

### 3. Backend Setup

1. Open the `backend` folder.
2. Configure the required environment variables using the provided example templates.
3. Configure the database connection.
4. Build and run the backend service using Gradle.

### 4. Database Setup

1. Create a compatible MySQL/TiDB database.
2. Review the SQL scripts.
3. Execute the required schema and migration scripts.
4. Configure the backend database connection.

> **Important:** Never commit real credentials, database passwords, JWT secrets, or private environment files.

## 📊 Project Presentation

The project presentation contains the system architecture, database diagrams, workflows, and application screenshots.

- [PowerPoint Presentation](presentation/DADAS_CHAT_POS_Advanced_Presentation.pptx)
- [PDF Presentation](presentation/DADAS_CHAT_POS_Advanced_Presentation.pdf)

## 🖼️ Brand Assets

The repository contains the project logo, Android app icon, splash screen reference, and food image assets.

Explore [`assets/brand/`](assets/brand/).

## 🔐 Security

- Sensitive environment files are excluded from the repository.
- Credentials must be configured locally or through deployment environment variables.
- Database backup files and live exported data should not be uploaded publicly.
- Production credentials must never be included in source code.

## 🎯 Project Objectives

- Digitize food ordering operations.
- Improve the customer ordering experience.
- Simplify restaurant menu management.
- Provide centralized order management.
- Integrate mobile application and backend services.
- Demonstrate full-stack Android application development.

## 👩‍💻 Developer

**Chand Khimani**

BCA Student | Android & Web Application Development | Data Analytics Enthusiast

---

<p align="center">
  <strong>DADAS CHAT POS</strong><br/>
  Smart Ordering. Simple Management. Digital Experience.
</p>
