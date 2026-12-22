## Hospital24 - Hospital Management System

A web-based Hospital Management System built with PHP (MVC), MySQL, Bootstrap 5, and JavaScript. It helps hospitals and clinics manage patients, doctors, appointments, medical records, prescriptions, departments, and staff operations in one place.

## Demo Credentials

| Role | Email / Username | Password |
|---|---|---|
| Admin | `admin@hospital.com` | `password123` |
| Doctor | `doctor@hospital.com` | `password123` |
| Patient | `patient@hospital.com` | `password123` |
| Receptionist | `receptionist@hospital.com` | `password123` |

> **Note:** These credentials are provided for demonstration purposes only. Please change them before using in production.

### Key Features

#### Authentication & Security
- Role-based login for Admin, Doctor, Patient, and Receptionist.
- Patient self-registration.
- Session management, CSRF protection, bcrypt password hashing, and PDO prepared statements.

#### Admin Panel
- Dashboard with hospital statistics and audit logs.
- Manage departments, doctors, and patients.
- View reports and system activity.

#### Doctor Panel
- View assigned appointments and patient list.
- Access patient medical history.
- Create medical records and prescriptions.

#### Patient Panel
- Book and track appointments.
- View medical records and printable prescriptions.
- Manage personal profile.

#### Receptionist Panel
- Register and manage patients.
- Schedule and manage appointments.

### Technology Stack

| Category | Technologies |
|---|---|
| Backend | PHP (MVC, PDO) |
| Database | MySQL / MariaDB |
| Frontend | HTML5, CSS3 |
| CSS Framework | Bootstrap 5 |
| JavaScript | JavaScript |
| Development Environment | XAMPP / Apache / MySQL |

### Project Structure

```text
hospital-management/
│
├── index.php               # Entry point
├── login.php               # Login redirect
├── app/
│   ├── config/             # App constants and database config
│   ├── controllers/        # Auth, Admin, Doctor, Patient, Receptionist, Report
│   ├── helpers/            # Database, Security, Session, Validator
│   ├── middleware/         # Auth, CSRF, Role middleware
│   ├── models/             # User, Doctor, Patient, Appointment, MedicalRecord
│   └── views/              # Role-based views and layouts
├── admin/                  # Admin entry point
├── doctor/                 # Doctor entry point
├── patient/                # Patient entry point
├── receptionist/           # Receptionist entry point
├── public/                 # Public assets (CSS, JS)
└── database/               # SQL schema and demo data
```

### Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shajibsikder/hospital-management.git
```

#### 2. Move the Project

Place the project folder inside your web server's document root (`htdocs` or `public_html`).

#### 3. Create the Database

- Open phpMyAdmin and create a new MySQL database.
- Import `database/hospital_management.sql` into the database.

#### 4. Configure Database Connection

Open `app/config/constants.php` and update `DB_HOST`, `DB_NAME`, `DB_USER`, and `DB_PASS` for your environment.

#### 5. Run the Application

Start Apache and MySQL, then open `http://localhost/hospital-management/` in your browser.

### License

This project is intended for educational and learning purposes. Please contact the developer before redistributing or using it commercially.
