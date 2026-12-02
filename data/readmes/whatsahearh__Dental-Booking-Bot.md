
# 🦷 Dental Booking Bot

A Telegram bot designed to automate dental clinic
appointment management and patient communication.

## Features

### Patient Panel
- Online appointment booking
- Doctor profile with photo support
- Available dates and time slots
- Personal appointment dashboard
- Appointment cancellation
- Services and price list
- Automatic appointment reminders

### Admin Panel
- Multiple administrator support
- New appointment notifications
- Appointment confirmation and cancellation
- Schedule management
- Patient search
- Appointment statistics
- Dynamic price management
- Double-booking protection for confirmed appointments

## Tech Stack

- Python
- Aiogram 3
- SQLite
- Telegram Bot API
- Python-dotenv
- Asyncio

## Installation

1. Clone the repository.
2. Install dependencies:

       pip install -r requirements.txt

3. Copy `.env.example` to `.env`.
4. Configure your bot token and administrator IDs.
5. Run the application:

       python3 main.py

## Project Status

Portfolio project and functional business automation demo.

Demo Dental is fictional. The doctor profile and contact details are
placeholders. The example catalog is illustrative, not a live price list.
No real clinic is represented. Use a separate test bot and test data only.
This project has not been audited for production healthcare use.

Optional: add a locally owned `doctor1.jpg` to enable the profile photo.
Without a photo, the profile is shown as text.

The application can be adapted for dental clinics,
beauty salons, barbershops and other businesses
that require appointment management.

## Security

- Environment-based configuration
- Administrator access control
- Parameterized SQL queries
- Patient data ownership validation
- No credentials or patient databases in the repository

## Author

Python Developer | Telegram Bots | Business Automation

## 📸 Screenshots

### Patient Interface

| Main Menu | Doctor Profile |
|---|---|
| ![Main Menu](screenshots/01_main_menu.png) | ![Doctor Profile](screenshots/02_doctor.png) |

### Services & Appointment Booking

| Services | Booking |
|---|---|
| ![Services](screenshots/03_services.png) | ![Booking](screenshots/04_booking.png) |

### Appointment Confirmation

<img src="screenshots/05_confirmation.png" width="450">

### Admin Dashboard

| Admin Panel | Management Tools |
|---|---|
| ![Admin Panel](screenshots/06_admin_top.png) | ![Management Tools](screenshots/06_admin_bottom.png) |

### Dynamic Price Management

| Service Selection | Price Editor |
|---|---|
| ![Services](screenshots/07_price_services.png) | ![Price Editor](screenshots/07_price_editor.png) |

### Schedule Management

| Available Hours | Blocked Hours |
|---|---|
| ![Schedule](screenshots/08_schedule_hours.png) | ![Blocked Hours](screenshots/08_schedule_blocked.png) |

### Appointment Statistics

<img src="screenshots/09_statistics.png" width="600">

*All screenshots use demonstration data. Personal contact details are redacted.*

