# Bangladesh Community Volunteers Qatar

<p align="center">
  <a href="https://www.php.net/"><img src="https://img.shields.io/badge/PHP-8.0%2B-777BB4?style=for-the-badge&logo=php&logoColor=white" alt="PHP 8.0+"></a>
  <a href="https://www.mysql.com/"><img src="https://img.shields.io/badge/MySQL-MariaDB-4479A1?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL and MariaDB"></a>
  <img src="https://img.shields.io/badge/Version-2.0.0-1877F2?style=for-the-badge" alt="Version 2.0.0">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License: MIT"></a>
</p>

<p align="center">
  <a href="https://bcvq.rf.gd/"><img src="https://img.shields.io/badge/Live%20Demo-bcvq.rf.gd-1877F2?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Live Demo - bcvq.rf.gd"></a>
</p>

BCVQ is a web-based volunteer management platform for the Bangladeshi community in Qatar. It provides a public-facing website, a self-service volunteer portal, and an administrative workspace for coordinating members, events, attendance, service hours, certificates, and community content.

The application is designed to support the volunteer lifecycle: people can learn about the organization, apply to join, participate in events, record service, and follow their contributions. Authorized staff can manage the related programs and information from the administration area.

## Platform overview

| Area | Intended users | Main responsibilities |
| --- | --- | --- |
| Public website | Community members and visitors | Learn about BCVQ, browse events and community content, contact the organization, and apply to volunteer |
| Volunteer portal | Registered volunteers | Maintain a profile, find and join events, review service history, and access member resources |
| Administration | Administrators and event managers | Review members, coordinate events, manage attendance and hours, publish content, issue certificates, and view reports |
| Embassy access | Embassy users | Access the application according to the permissions assigned to the account |

## Public website

The public website is the main information and discovery area for BCVQ. Visitors can learn about the organization and its community work, find upcoming activities, and access registration and contact options.

- Organization information, mission, and community impact.
- Public event listings and event details.
- Photo gallery and published announcements.
- Frequently asked questions, contact page, privacy information, and terms.
- Public volunteer reviews and review details.
- Responsive layouts for desktop and mobile screens.
- Site-wide branding, SEO metadata, contact information, and selected public content can be managed through administration settings.

![BCVQ public homepage](assets/screenshots/homepage.png)

## Volunteer registration and sign-in

Community members can apply to join through the online registration flow. Registration behavior can be configured to accept applications and, when required, hold new member accounts for administrative review.

- Volunteer registration form for member and contact details.
- Configurable registration availability and approval requirements.
- Email notifications when mail delivery is configured.
- Optional Google sign-in and account creation.
- Standard email/password sign-in, password recovery, and account access controls.
- Optional reCAPTCHA protection when provider keys are configured.

![Volunteer registration page](assets/screenshots/registration-page.png)

The sign-in page provides access to volunteer services and links to account registration and recovery.

![Volunteer sign-in page](assets/screenshots/login-page.png)

## Volunteer portal

After signing in, volunteers can use a dedicated portal to manage their participation and view information associated with their account.

### Dashboard and profile

- Personal dashboard with volunteer and participation information.
- Profile management for contact and volunteer details.
- Volunteer tier and service information surfaced in the portal.
- Access to the public site and other member tools.

![Volunteer dashboard](assets/screenshots/volunteer-dashboard.png)

### Member ID card

Volunteers can access a member ID card from their account. The card provides a convenient representation of their BCVQ member identity.

![Volunteer member ID card](assets/screenshots/id-card.png)

### Events and participation

- Browse events available to volunteers.
- Sign up for events and review personal event history.
- View event participation and assigned volunteer duties where available.
- Submit an event review through the volunteer portal.

### Service hours and recognition

- Review credited service hours and participation history.
- View monthly service-hour information and tier progress.
- Tier progression is based on configured volunteer-hour thresholds.
- Access certificates issued by the organization.

The configured default tier thresholds are Bronze at 1 hour, Silver at 50 hours, Gold at 150 hours, and Platinum at 300 hours. Administrators should confirm the values in `config/config.php` before deployment.

### Community updates

- Read announcements from the organization.
- View notifications and relevant member updates.
- Share feedback through the review workflow when eligible.

## Administration

The administration area provides tools for operating the volunteer program and maintaining public-facing content. Access to administrative routes depends on the signed-in account role and application permissions.

![BCVQ administration dashboard](assets/screenshots/admin-dashboard.png)

### Member management

- Search and review member records.
- Approve or manage volunteer applications.
- Maintain member profiles, membership status, volunteer tier, and service-hour totals.
- Manage account status and access according to staff permissions.

### Event coordination

- Create, edit, publish, and manage events.
- Set event details such as schedule, location, capacity, and participation information.
- Review signups and coordinate assigned volunteer duties.
- Record attendance and credit service hours for completed participation.

### Content and communications

- Publish and manage announcements.
- Maintain the public photo gallery.
- Review, publish, or moderate volunteer reviews.
- Configure organization details and public site settings.
- Manage SEO metadata and email settings.

### Certificates, analytics, and oversight

- Issue and manage volunteer certificates.
- Review volunteer, event, attendance, and service information through reports.
- Record administrative activity for operational oversight.
- Send account and program-related email notifications when SMTP is configured.

## Core workflows

### Volunteer lifecycle

1. A visitor submits a volunteer application.
2. The application is handled according to the configured registration and approval settings.
3. An approved volunteer signs in and completes or updates their profile.
4. The volunteer browses events and signs up for suitable activities.
5. Staff record attendance and credit service hours.
6. The volunteer reviews their service record, tier progress, announcements, and certificates.

### Event lifecycle

1. An authorized staff member creates an event with its schedule and participation details.
2. The event is published for discovery where applicable.
3. Volunteers register their interest or sign up.
4. Staff coordinate attendance and assigned duties.
5. Attendance and service hours are recorded against participation.
6. Volunteers can review their event history and submit feedback.

## Technology and requirements

- PHP 8.0 or newer.
- MySQL 8.0 or a compatible MariaDB release.
- PHP extensions: `pdo_mysql`, `mbstring`, `fileinfo`, and `gd`.
- `curl` for Google OAuth and reCAPTCHA integrations.
- Apache with `mod_rewrite`; `mod_headers`, `mod_expires`, and `mod_deflate` are used when available.
- Writable application directories for uploads and private storage.
- PHPMailer is bundled under `libs/PHPMailer`.
- Front end uses HTML, CSS, and JavaScript.

## Installation

### 1. Prepare the web server

- Install a supported PHP runtime, MySQL-compatible database, and Apache.
- Enable `pdo_mysql`, `mbstring`, `fileinfo`, and `gd`. Enable `curl` when using Google OAuth or reCAPTCHA.
- Enable Apache `mod_rewrite` and allow `.htaccess` overrides for the application directory.
- Configure PHP upload limits to match the requirements of the deployment.
- Ensure that the PHP/web-server user can write to the required `uploads/` and `storage/` directories.

### 2. Create and initialize the database

Create a new database with the `utf8mb4` character set and collation:

```sql
CREATE DATABASE bcvq_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
```

Import the base schema from the project root:

```bash
mysql -u YOUR_DB_USER -p bcvq_db < migrations/database.sql
```

The base schema includes the tables and seed data used by the application. It contains `DROP TABLE` statements and must only be imported into a new or intentionally reset database. Back up any existing database before running schema changes.

The base schema already contains the current event and volunteer-assignment columns. Dated SQL files in `migrations/` are for applicable older database versions; read their comments and compare the existing schema before applying them. Do not reapply a migration whose changes are already present.

### 3. Configure the application

Update `config/config.php` for the target environment:

- Set the production application URL and timezone.
- Set the database host, database name, username, and password.
- Configure SMTP host, port, sender identity, and credentials if email is required.
- Configure Google OAuth client details and the matching redirect URI if Google sign-in is enabled.
- Configure optional reCAPTCHA and analytics settings as required.
- Review registration, approval, upload, and volunteer-tier settings.

For a root-domain deployment, the application URL should point to the domain root. Do not retain local development paths in production configuration.

### 4. Create the initial administrator

- Do not use the bundled seed accounts in production.
- Before public distribution, remove or replace the seed-user records and documented default credentials in `migrations/database.sql`.
- If using the temporary `setup.php` utility, set a unique, high-entropy `SETUP_ADMIN_KEY`, use the utility over HTTPS, and create or verify the administrator account.
- Remove `setup.php` from the production server immediately after the initial setup. Do not leave account-creation utilities publicly accessible.

### 5. Verify the deployment

- Confirm that public pages load at the configured domain.
- Test database connectivity, sign-in, registration, and the approval workflow.
- Test event creation, signup, attendance recording, and service-hour totals with non-production test data.
- Verify that uploads work and that private `storage/` content cannot be fetched publicly.
- Test SMTP and optional OAuth/reCAPTCHA integrations after provider configuration.
- Review PHP and web-server logs, then remove test accounts and sample content before opening the site to the public.

## Configuration and security

- **Before publishing to a public GitHub repository, inspect `config/config.php` and remove or replace all real credentials, keys, and private configuration values.** Rotate credentials that may already have been exposed in source control.
- The database seed SQL includes demo-account references and documented default credentials. Remove or replace them before publishing the repository or using a production database.
- Do not commit production database dumps, uploaded personal data, session files, certificates, OAuth secrets, SMTP credentials, or private keys.
- Keep production configuration outside public source control wherever possible.
- Use HTTPS, secure passwords, least-privilege database access, regular backups, and appropriate upload limits.
- Disable public display of PHP errors in production and use protected server-side logs.
- Restrict temporary setup utilities and remove them after use.

## Project structure

```text
.
|-- admin/                         # Administration pages and modules
|   |-- announcements/
|   |-- attendance/
|   |-- certificates/
|   |-- events/
|   |-- gallery/
|   |-- members/
|   |-- reports/
|   |-- reviews/
|   |-- settings/
|   `-- dashboard.php
|-- api/                           # Application and AJAX endpoints
|   |-- announcements/
|   |-- attendance/
|   |-- auth/
|   |-- certificates/
|   |-- events/
|   |-- gallery/
|   |-- members/
|   |-- notifications/
|   |-- reports/
|   |-- reviews/
|   |-- signups/
|   |-- upload/
|   `-- contact.php
|-- assets/
|   |-- css/
|   |-- images/
|   |-- js/
|   `-- screenshots/
|-- classes/                       # Shared application services
|   |-- Auth.php
|   |-- Database.php
|   |-- Helpers.php
|   |-- Mailer.php
|   |-- Request.php
|   |-- Response.php
|   `-- Validator.php
|-- config/
|   `-- config.php
|-- errors/
|-- includes/                      # Shared layouts and view components
|   |-- admin-layout.php
|   |-- public-header.php
|   |-- public-footer.php
|   |-- volunteer-layout.php
|   `-- volunteer-footer.php
|-- libs/
|   `-- PHPMailer/
|-- migrations/
|   |-- database.sql
|   `-- YYYY-MM-DD_*.sql
|-- pages/                         # Public website pages
|   |-- about.php
|   |-- contact.php
|   |-- events.php
|   |-- faq.php
|   |-- gallery.php
|   |-- join.php
|   |-- review.php
|   `-- reviews.php
|-- storage/                       # Private runtime files; never publish user data
|-- uploads/
|   |-- branding/
|   |-- event-photos/
|   |-- gallery/
|   `-- profile-photos/
|-- volunteers/                    # Volunteer portal
|   |-- announcements/
|   |-- certificates/
|   |-- events/
|   |-- hours/
|   |-- my-events/
|   |-- profile/
|   `-- dashboard.php
|-- .htaccess
|-- CONTRIBUTING.md
|-- LICENSE
|-- README.md
|-- index.php
`-- setup.php                      # Temporary account setup utility
```

## Deployment notes

- The application detects its base path, allowing local subdirectory testing as well as root-domain deployment. Use the actual production domain in `APP_URL`.
- The included `.htaccess` provides URL rewrites, security headers, access restrictions, caching, compression, and error-page rules when supported by the Apache configuration.
- Verify directory ownership and permissions rather than granting broad write access to the whole project.
- Apply database migrations during a maintenance window and retain a tested backup before changing a live schema.

## Contributing

Bug reports, focused fixes, and feature proposals are welcome. Read the [contribution guidelines](CONTRIBUTING.md) before opening an issue or pull request.

## Credits

- **Author:** Saieed Rahman
- **Company:** SidMan Labs
- **Support:** [WhatsApp - Saieed Rahman](https://wa.me/97466489944)
- **Facebook:** [Saieed Rahman](https://www.facebook.com/SrMaassum/)
- **Portfolio:** [sidman.rf.gd](https://sidman.rf.gd/)
- **LinkedIn:** [Saieed Rahman](https://www.linkedin.com/in/srmassum)

## License

Original BCVQ project code is licensed under the MIT License. See [LICENSE](LICENSE) for details. Bundled third-party packages retain their own licenses; see [PHPMailer license](libs/PHPMailer/LICENSE).
