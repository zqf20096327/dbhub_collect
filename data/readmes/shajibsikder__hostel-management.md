
## Smart Hostel Management System

A web-based Hostel Management System developed using **PHP, MySQL, HTML5, CSS3, and JavaScript**. The application helps educational institutions and hostel administrators manage student records, room allocations, fee payments, complaints, leave requests, visitors, staff, and announcements through a centralized platform.

### Key Features

#### Admin Panel
- Dashboard with hostel statistics and operational overview.
- Manage student registrations, approvals, profiles, and records.
- Create, update, and manage hostel rooms.
- Allocate rooms and track room occupancy.
- Monitor room assignments and roommate information.
- Manage hostel fees and payment records.
- Review and respond to student complaints.
- Approve or reject student leave requests.
- Record and manage hostel incidents.
- Manage hostel staff and visitor records.
- Publish, pin, and manage hostel notices and announcements.

#### Student Panel
- Personalized student dashboard.
- View and update profile information.
- Check assigned room and roommate details.
- Submit complaints and track their status.
- Submit leave requests and monitor approval status.
- View hostel notices and announcements.
- Access relevant hostel information.

### Technology Stack

| Category | Technologies |
|---|---|
| Backend | PHP (MySQLi) |
| Database | MySQL / MariaDB |
| Frontend | HTML5, CSS3 |
| Programming | JavaScript |
| Email Service | PHPMailer, SMTP |
| Development Environment | XAMPP, Apache, MySQL |

### Project Architecture

The application follows a structured PHP-based architecture with separate administrative and student interfaces.

- **Admin Panel:** Handles hostel administration and management operations.
- **Student Panel:** Provides students with access to their hostel information and services.
- **Database:** Stores student, room, payment, complaint, leave, visitor, staff, and notice records.

### Installation & Setup

#### Prerequisites

- PHP (compatible with the project code).
- MySQL or MariaDB.
- Apache Web Server.
- XAMPP, WAMP, or another compatible PHP environment.
- phpMyAdmin for database management.

#### 1. Clone the Repository

```bash
git clone https://github.com/shajibsikder/hostel-management.git
```

#### 2. Move the Project

Place the project folder inside your web server's document root.

For XAMPP:

```text
C:\xampp\htdocs\hostel-management
```

#### 3. Create the Database

1. Start Apache and MySQL.
2. Open phpMyAdmin.
3. Create a new MySQL database.
4. Import the following SQL file:

```text
database/smart_hostel_management.sql
```

#### 4. Configure Database Connection

Open the database configuration file:

```text
config/db.php
```

Update the database credentials according to your local environment:

```php
$host = "localhost";
$user = "root";
$password = "";
$database = "your_database_name";
$port = 3306;
```

> Make sure the configuration matches the actual variables and database setup used in your project.

#### 5. Run the Application

Start Apache and MySQL, then open the following URL in your browser:

```text
http://localhost/hostel-management/
```

The application should now be accessible in your local development environment.

### Database

The project includes an SQL database file containing the database structure and, if provided, sample records.

```text
database/smart_hostel_management.sql
```

Import this file into MySQL or MariaDB before running the application.

## License

This project is intended for educational and learning purposes. No specific open-source license has been assigned. Please contact the developer before redistributing or using the project commercially.
