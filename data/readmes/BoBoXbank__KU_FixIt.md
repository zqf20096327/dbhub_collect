# KU FixIt: campus repair reporting web app

Students at Kasetsart University Sriracha report broken air conditioners, lights, plumbing, furniture or Wi-Fi in the dorms. Technicians in each department pick up the jobs, and administrators manage users and reports.

**Live demo:** https://ku-fixit.onrender.com/ (free hosting, so the first load can take about 30 seconds while the server wakes up)

Team project, February to March 2026. Work was shared across the team through branches and pull requests.

![Home page](docs/screenshots/home.png)

## What it does

| Role | What they can do |
|---|---|
| User | Sign up with a `@ku.th` email (confirmed by a one-time code sent by email), report a problem with location, type, details and a photo, follow the status, edit their own reports |
| Technician | See only their department's jobs (air conditioning, wood, Wi-Fi, plumbing, electrical), claim a job, update its status |
| Admin | See every report, change status, manage users and roles, ban or unban an IP address |

![Admin user management (one name blurred)](docs/screenshots/admin-users.png)

## Security features

- Passwords and security-question answers are stored as salted hashes (Werkzeug).
- Ten wrong passwords lock the account for 2 minutes.
- Sign-up checks Google reCAPTCHA and accepts only `@ku.th` addresses.
- Admins can block an IP address; blocked IPs get HTTP 403.
- The database connection uses TLS with a CA certificate.
- All keys and passwords are read from environment variables, never from the code.
- The team kept a [test report](TEST_REPORT.md) (bugs found and fixed) and a [security report](Security_Report.md) (scan findings).

## Built with

| Part | Tools |
|---|---|
| Backend | Python 3.10+, Flask (blueprints for user, technician and admin) |
| Database | TiDB Cloud (MySQL-compatible), PyMySQL |
| Email OTP | SendGrid API |
| Images | Pillow (resize and compress), ImgBB for storage |
| Frontend | Jinja2 templates, HTML, CSS, JavaScript |
| Hosting | Render (gunicorn) |

## Run it locally

```bash
git clone https://github.com/BoBoXbank/KU_FixIt.git
cd KU_FixIt
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project folder (it is ignored by git):

```
SECRET_KEY=any-long-random-string
DB_HOST=...
DB_PORT=4000
DB_USER=...
DB_PASSWORD=...
DB_NAME=...
DB_CA=isrgrootx1.pem
SENDGRID_API_KEY=...
IMGBB_API_KEY=...
RECAPTCHA_SECRET_KEY=...
# FLASK_DEBUG=1   only while developing
```

Then run `python app.py` and open http://127.0.0.1:5002

## สรุปภาษาไทย

เว็บแจ้งซ่อมในหอพักมหาวิทยาลัยเกษตรศาสตร์ ศรีราชา ผู้ใช้สมัครด้วยอีเมล @ku.th ยืนยันด้วยรหัส OTP แล้วแจ้งปัญหาพร้อมรูปได้ ช่างแต่ละแผนกรับงานและอัปเดตสถานะ แอดมินจัดการผู้ใช้และแบน IP ได้ เป็นงานกลุ่ม
