# Smart Library Management System

A web-based Library Management System developed to simplify library operations for colleges and educational institutions. The application provides separate Admin and Student panels for managing books, student accounts, borrowing requests, returns, fines, and communication.

**Live Demo:** https://library-manage.42web.io/

## Demo Credentials

| Account | Username | Password |
|---|---|---|
| Admin | `admin` | `Admin@2026` |
| Student | `student` | `Student@2026` |

> **Note:** These credentials are provided for demonstration purposes only. Please do not use them for production accounts.

## Key Features

### Authentication & Security
- Separate login system for Admin and Student roles.
- Student registration with email OTP verification.
- Real-time username, email, and roll number availability checks.
- Forgot password and email-based password recovery.
- Session management and CSRF token protection.
- Bcrypt password hashing and prepared SQL statements.

### Admin Panel
- Dashboard with library management information.
- Admin profile and profile picture management.
- Add, edit, delete, and search books.
- Manage book titles, authors, editions, ISBNs, categories, and quantities.
- View and manage registered students.
- Review and approve book requests.
- Issue books and manage return records.
- Track borrowing history and overdue books.
- Automatic late-return fine calculation.
- Fine payment tracking.
- Communicate with students through messaging.
- View and manage student feedback.

### Student Panel
- Browse and search books by title, author, or category.
- Check book availability.
- Submit online book requests.
- View currently borrowed books.
- Track due dates and overdue records.
- View borrowing history.
- Check pending fines.
- Update profile information and password.
- Communicate with the administrator.

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | PHP (Procedural) |
| Database | MySQL / MariaDB |
| Frontend | HTML5, CSS3 |
| CSS Framework | Bootstrap 3 |
| JavaScript | JavaScript, jQuery |
| Email Service | PHPMailer, SMTP |
| Security | Bcrypt, CSRF Protection, Prepared Statements |
| Development Environment | XAMPP / Apache / MySQL |

## Project Structure

```text
library-management/
│
├── index.php
├── login.php
├── register.php
├── books.php
├── contact.php
├── update_password.php
├── send_otp.php
├── config.php
├── connection.php
├── csrf.php
├── navbar.php
├── footer.php
├── styles.css
├── responsive.css
├── library.sql
│
├── admin/
│   ├── index.php
│   ├── profile.php
│   ├── books.php
│   ├── add.php
│   ├── request.php
│   ├── issue_info.php
│   ├── expired.php
│   ├── fine.php
│   ├── student.php
│   ├── message.php
│   ├── feedback.php
│   └── PHPMailer/
│
└── student/
    ├── index.php
    ├── profile.php
    ├── books.php
    ├── request.php
    ├── issue_info.php
    ├── expired.php
    ├── fine.php
    ├── message.php
    ├── verify_acc.php
    └── PHPMailer/
```

## Installation & Setup

### Prerequisites

- PHP (compatible with the project code).
- MySQL or MariaDB.
- Apache Web Server.
- XAMPP, WAMP, or another compatible PHP environment.
- phpMyAdmin (for database management).

### 1. Clone the Repository

```bash
git clone https://github.com/shajibsikder/library-management.git
```

### 2. Move the Project

Place the project folder inside your web server's document root.

For XAMPP:

```text
C:\xampp\htdocs\library-management
```

### 3. Create the Database

- Open phpMyAdmin.
- Create a new MySQL database.
- Import the `library.sql` file into the database.

### 4. Configure Database Connection

Open `config.php` and update the database credentials according to your environment.

### 5. Configure Email Service

Configure your SMTP credentials in the project's mail configuration file to enable email OTP verification and password recovery.

### 6. Run the Application

Start Apache and MySQL, then open:

```text
http://localhost/library-management/
```

You can now log in using the demo credentials provided above.

## Database

The project includes an SQL database file:

```text
library.sql
```

Import this file into MySQL or MariaDB to create the required database structure and sample records.

## Developer

**Md. Shajib Sikder**  
Full-Stack Web Developer

- **LinkedIn:** [linkedin.com/in/shajibsikder](https://www.linkedin.com/in/shajibsikder/)
- **Facebook:** [facebook.com/shajibno1](https://www.facebook.com/shajibno1)
- **Email:** shajibsikder11@gmail.com

## License

This project is intended for educational and learning purposes. No specific open-source license has been assigned yet. Please contact the developer before redistributing or using it commercially.
