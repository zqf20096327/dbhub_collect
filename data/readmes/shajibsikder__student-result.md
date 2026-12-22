## Result24 - Student Result Management System

A web-based Student Result Management System built with PHP, MySQL, Bootstrap, and JavaScript. It helps colleges and educational institutions manage classes, subjects, student records, exam results, and notices in one place.

**Live Demo:** https://result24.42web.io/

### Demo Credentials

| Account | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |

> **Note:** These credentials are provided for demonstration purposes only. Please change them before using in production.

### Key Features

#### Public & Student Access
- Search and view examination results by roll number, class, and exam term.
- View published notices and announcements on the notice board.
- Responsive design for desktop and mobile devices.

#### Admin Panel
- Secure admin login with session management.
- Dashboard with overview of classes, subjects, students, and results.
- Add, edit, and manage classes and subjects.
- Add, edit, and manage student profiles and ID cards.
- Add, edit, and publish examination results.
- Bulk import students and results from CSV files.
- Publish and manage notices.
- Change admin password.

### Technology Stack

| Category | Technologies |
|---|---|
| Backend | PHP (PDO) |
| Database | MySQL / MariaDB |
| Frontend | HTML5, CSS3 |
| CSS Framework | Bootstrap 4 |
| JavaScript | JavaScript, jQuery |
| Development Environment | XAMPP / Apache / MySQL |

### Project Structure

```text
student-result/
│
├── index.php               # Home page
├── login.php               # Admin login page
├── logout.php              # Logout handler
├── dashboard.php           # Admin dashboard
├── find-result.php         # Student result search
├── notices.php             # Public notice board
├── manage_classes.php      # Class management
├── manage_subjects.php     # Subject management
├── manage_students.php     # Student management
├── add_result.php          # Add result
├── edit_result.php         # Edit result
├── manage_results.php      # Result management
├── manage_notices.php      # Notice management
├── import-students.php     # Bulk import students
├── import-results.php      # Bulk import results
├── student_card.php        # Student ID card view
├── change_password.php     # Admin password update
├── srms.sql                # MySQL database schema & sample data
├── css/                    # Stylesheets
├── js/                     # JavaScript files
├── includes/               # Database connection, navbar, helpers
└── import/                 # CSV import processors
```

### Installation & Setup

#### 1. Clone the Repository

```bash
git clone https://github.com/shajibsikder/student-result.git
```

#### 2. Move the Project

Place the project folder inside your web server's document root (`htdocs` or `public_html`).

#### 3. Create the Database

- Open phpMyAdmin and create a new MySQL database.
- Import `srms.sql` into the database.

#### 4. Configure Database Connection

Open `includes/db_connection.php` and update `$db_host`, `$db_name`, `$db_user`, and `$db_pass` for your environment.

#### 5. Run the Application

Start Apache and MySQL, then open `http://localhost/student-result/` in your browser.

### License

This project is intended for educational and learning purposes. Please contact the developer before redistributing or using it commercially.
