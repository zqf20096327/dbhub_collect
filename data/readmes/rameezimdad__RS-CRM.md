<p align="center">
  <img src="public/rs/rs-mark.svg" width="72" alt="RS CRM logo">
</p>

<h1 align="center">RS CRM: Free & Open Source Laravel CRM</h1>

<p align="center">
  Self-hosted <b>CRM software</b> built with <b>PHP Laravel 12</b> and <b>MySQL</b>.<br>
  Lead management, Kanban sales pipeline, quotations, email inbox, activities, contacts and products in one clean dashboard.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/PHP-8.3%2B-777BB4?logo=php&logoColor=white" alt="PHP 8.3+">
  <img src="https://img.shields.io/badge/Laravel-12-FF2D20?logo=laravel&logoColor=white" alt="Laravel 12">
  <img src="https://img.shields.io/badge/MySQL-8-4479A1?logo=mysql&logoColor=white" alt="MySQL 8">
  <img src="https://img.shields.io/badge/License-MIT-22C55E" alt="MIT License">
  <img src="https://img.shields.io/github/stars/rameezimdad/RS-CRM?style=social" alt="GitHub stars">
</p>

<p align="center">
  <a href="#install-on-a-vps-ubuntu-2404--nginx--mysql--ssl"><b>VPS setup guide</b></a> ·
  <a href="#quick-start-local"><b>Quick start</b></a> ·
  <a href="#features"><b>Features</b></a> ·
  <a href="#faq"><b>FAQ</b></a> ·
  <a href="https://wa.me/923435347417"><b>Get help</b></a>
</p>

---

**RS CRM** is a free, open source **customer relationship management (CRM)** system for small and growing businesses. It is a complete **Laravel CRM** you install on your own server: track every lead from first contact to a won deal, send quotations, manage contacts and companies, plan calls and meetings, and see your sales on one dashboard. No monthly fee, no user limits, your data stays on your server.

**Good for:** sales teams, agencies, real estate, IT services, distributors, consultants, and developers who want a **PHP CRM script** to customise.

## Table of contents

- [Screenshots](#screenshots)
- [Features](#features)
- [Requirements](#requirements)
- [Quick start (local)](#quick-start-local)
- [Install on a VPS (Ubuntu 24.04 + Nginx + MySQL + SSL)](#install-on-a-vps-ubuntu-2404--nginx--mysql--ssl)
- [Updating](#updating)
- [Troubleshooting](#troubleshooting)
- [FAQ](#faq)
- [Let's Work Together](#-lets-work-together)
- [License](#license)

## Screenshots

| Login | Sales dashboard |
|---|---|
| ![RS CRM login page](screenshots/login.png) | ![RS CRM sales dashboard with revenue, KPI cards and charts](screenshots/dashboard.png) |
| **Leads pipeline (Kanban)** | **Settings** |
| ![RS CRM Kanban sales pipeline with lead cards per stage](screenshots/leads.png) | ![RS CRM settings for users, roles, pipelines and automation](screenshots/settings.png) |

---

## Features

- **Dashboard**: won and lost revenue, KPI cards, leads over time, open leads by stage, revenue by source and type, top products and persons, date range filter, PDF export.
- **Leads**: drag-and-drop pipeline board (New → Follow Up → Prospect → Negotiation → Won / Lost) or a table view, stage colours, totals per stage, rotten-lead flags, close dates, tags.
- **Quotes**: quotes with product lines, quantity, discount and tax, linked to a lead and a person, print and PDF.
- **Mail**: inbox, drafts, outbox, sent and trash inside the CRM, emails linked to leads and persons (IMAP for incoming mail).
- **Activities**: calls, meetings and lunches with participants, list and calendar view, mark as done.
- **Contacts**: persons and organizations, each with all their leads, quotes, emails and activities.
- **Products**: SKU, price and stock across warehouses.
- **Automation**: workflows, webhooks, email templates, events and campaigns, web forms that create leads from your website, CSV import.
- **Team**: users, groups and roles with page-level permissions (view / create / edit / delete) and global, group or individual data access.
- **Custom fields**: add your own attributes to leads, persons, organizations, products and quotes.
- **User Guide** page built in, light and dark mode, collapsible sidebar with page search (`/`), quick create (`+`) and global search (`Ctrl + K`), phone friendly.

---

## Requirements

| | |
|---|---|
| PHP | 8.3 or newer |
| PHP extensions | `bcmath` `ctype` `curl` `dom` `fileinfo` `gd` `intl` `mbstring` `openssl` `pdo_mysql` `tokenizer` `xml` `zip` |
| Database | MySQL 8 or MariaDB 10.6+ |
| Composer | 2.x |
| Web server | Nginx or Apache (document root = `public/`) |

Node.js is **not** needed: the CSS and JS come already built inside `public/`.

---

## Quick start (local)

```bash
git clone https://github.com/rameezimdad/RS-CRM.git rs-crm
cd rs-crm
composer install
cp .env.example .env
```

Create an empty database (for example `rs_crm`) and put its details in `.env`:

```env
APP_URL=http://localhost:8000
DB_DATABASE=rs_crm
DB_USERNAME=root
DB_PASSWORD=
```

Then install and run:

```bash
php artisan rs-crm:install --skip-env-check
php artisan serve
```

Open **http://localhost:8000/admin/login** and sign in with the admin email and password you gave the installer.

> The installer builds every table from scratch (`migrate:fresh`). Run it **once**, on an empty database only.

---

## Install on a VPS (Ubuntu 24.04 + Nginx + MySQL + SSL)

This guide uses a fresh Ubuntu 24.04 server, the domain `crm.example.com` and the folder `/var/www/rs-crm`. Replace them with your own.

### 1. Point your domain to the server

In your domain's DNS add an **A record**: `crm` → your VPS IP address. Wait until it resolves (`ping crm.example.com`).

### 2. Install Nginx, PHP 8.3, MySQL and tools

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y nginx mysql-server git unzip curl \
  php8.3-fpm php8.3-cli php8.3-mysql php8.3-mbstring php8.3-xml php8.3-curl \
  php8.3-zip php8.3-gd php8.3-intl php8.3-bcmath
```

Install Composer:

```bash
curl -sS https://getcomposer.org/installer | php
sudo mv composer.phar /usr/local/bin/composer
```

### 3. Create the database

```bash
sudo mysql
```

```sql
CREATE DATABASE rs_crm CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'rs_crm'@'localhost' IDENTIFIED BY 'ChangeThisStrongPassword';
GRANT ALL PRIVILEGES ON rs_crm.* TO 'rs_crm'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### 4. Get the code

```bash
sudo mkdir -p /var/www && cd /var/www
sudo git clone https://github.com/rameezimdad/RS-CRM.git rs-crm
sudo chown -R $USER:www-data rs-crm
cd rs-crm
composer install --no-dev --optimize-autoloader
cp .env.example .env
```

### 5. Edit `.env`

```bash
nano .env
```

```env
APP_NAME='RS CRM'
APP_ENV=production
APP_DEBUG=false
APP_URL=https://crm.example.com
APP_TIMEZONE=Asia/Karachi

DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=rs_crm
DB_USERNAME=rs_crm
DB_PASSWORD=ChangeThisStrongPassword

QUEUE_CONNECTION=database

MAIL_MAILER=smtp
MAIL_HOST=smtp.your-provider.com
MAIL_PORT=587
MAIL_USERNAME=you@your-domain.com
MAIL_PASSWORD=your-mail-password
MAIL_ENCRYPTION=tls
MAIL_FROM_ADDRESS=you@your-domain.com
```

### 6. Install RS CRM

```bash
php artisan rs-crm:install --skip-env-check
```

It creates the app key and all tables, loads the starting data, links storage, and asks for the **admin name, email and password**.

Then set folder permissions and cache the config:

```bash
sudo chown -R $USER:www-data storage bootstrap/cache
sudo chmod -R 775 storage bootstrap/cache
php artisan config:cache
php artisan view:cache
```

### 7. Nginx site

```bash
sudo nano /etc/nginx/sites-available/rs-crm
```

```nginx
server {
    listen 80;
    server_name crm.example.com;
    root /var/www/rs-crm/public;
    index index.php;

    client_max_body_size 25M;

    add_header X-Frame-Options "SAMEORIGIN";
    add_header X-Content-Type-Options "nosniff";

    location / {
        try_files $uri $uri/ /index.php?$query_string;
    }

    location ~ \.php$ {
        include snippets/fastcgi-php.conf;
        fastcgi_pass unix:/run/php/php8.3-fpm.sock;
    }

    location ~ /\.(?!well-known).* {
        deny all;
    }
}
```

Turn it on:

```bash
sudo ln -s /etc/nginx/sites-available/rs-crm /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl reload nginx
```

Allow bigger uploads in PHP (`/etc/php/8.3/fpm/php.ini`):

```ini
upload_max_filesize = 20M
post_max_size = 25M
memory_limit = 256M
```

```bash
sudo systemctl restart php8.3-fpm
```

### 8. Free SSL (HTTPS)

```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d crm.example.com
```

Certbot renews the certificate by itself.

### 9. Firewall

```bash
sudo ufw allow OpenSSH
sudo ufw allow 'Nginx Full'
sudo ufw enable
```

### 10. Scheduler (cron)

RS CRM reads incoming mail every 5 minutes and runs campaigns daily. Add the Laravel scheduler:

```bash
sudo crontab -u www-data -e
```

```cron
* * * * * cd /var/www/rs-crm && php artisan schedule:run >> /dev/null 2>&1
```

### 11. Queue worker (imports and background jobs)

```bash
sudo apt install -y supervisor
sudo nano /etc/supervisor/conf.d/rs-crm-worker.conf
```

```ini
[program:rs-crm-worker]
command=php /var/www/rs-crm/artisan queue:work --sleep=3 --tries=3 --max-time=3600
user=www-data
autostart=true
autorestart=true
numprocs=1
redirect_stderr=true
stdout_logfile=/var/www/rs-crm/storage/logs/worker.log
stopwaitsecs=3600
```

```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start rs-crm-worker
```

Open **https://crm.example.com/admin/login** and sign in.

### 12. Incoming mail (optional)

Sending mail uses the `MAIL_*` lines in `.env`. To receive mail inside the CRM, open **Configuration › Email › IMAP Settings** and add your mailbox.

---

## Updating

```bash
cd /var/www/rs-crm
git pull
composer install --no-dev --optimize-autoloader
php artisan migrate --force
php artisan optimize:clear
php artisan config:cache
php artisan view:cache
sudo supervisorctl restart rs-crm-worker
```

Back up the database before every update:

```bash
mysqldump -u rs_crm -p rs_crm > ~/rs_crm-$(date +%F).sql
```

---

## Troubleshooting

| Problem | Fix |
|---|---|
| **500 error** | Read `storage/logs/laravel.log`. Most of the time it is folder permissions: run the `chown` / `chmod` lines from step 6 again. |
| **Page has no styles / broken links** | `APP_URL` in `.env` must match your real address (with `https://`), then `php artisan config:cache`. |
| **Changes in `.env` do nothing** | Run `php artisan config:cache` after every `.env` change. |
| **"Class NumberFormatter not found"** | The `intl` PHP extension is missing: `sudo apt install php8.3-intl && sudo systemctl restart php8.3-fpm`. |
| **Uploads fail** | Raise `upload_max_filesize` / `post_max_size` in `php.ini` and `client_max_body_size` in Nginx. |
| **Mail is not read** | Check the cron line from step 10 and the IMAP settings. |

---

## FAQ

**Is RS CRM free?**
Yes. RS CRM is free and open source under the MIT License. You can use it for your own business or your clients, and change the code.

**Which technology does it use?**
PHP 8.3, Laravel 12, MySQL 8 (or MariaDB) and Vue.js. The front-end comes pre-built, so you only need PHP, Composer and a database.

**Can I host it on a VPS?**
Yes. Follow the [VPS setup guide](#install-on-a-vps-ubuntu-2404--nginx--mysql--ssl) above: Ubuntu 24.04, Nginx, PHP 8.3, MySQL and free SSL.

**Can I host it on shared hosting?**
It works on shared hosting that gives you PHP 8.3, SSH access and Composer, with the domain pointed to the `public/` folder. A VPS is recommended.

**Does it support multiple users and permissions?**
Yes. Add unlimited users, put them in groups and give each role its own page rights (view, create, edit, delete) and data access (all records, group records or own records only).

**Can I add my own fields?**
Yes. Settings › Attributes lets you add custom fields to leads, persons, organizations, products and quotes without writing code.

**Can website visitors become leads automatically?**
Yes. Settings › Web Forms creates a form you can put on your website; every submission becomes a lead.

**Can you install it or customise it for me?**
Yes. Message on [WhatsApp](https://wa.me/923435347417) or email Contact@rameezscripts.com for setup, hosting or custom modules.

---

## 📩 Let's Work Together

Need setup on your server, hosting, a custom module or a CRM built for your business?

- 💬 **WhatsApp:** https://wa.me/923435347417
- 📧 **Email:** Contact@rameezscripts.com
- 🌐 **Website:** https://rameezscripts.com
- ▶️ **YouTube:** https://www.youtube.com/@RameezScripts (PHP & Laravel projects)

---

## License

RS CRM is released under the [MIT License](LICENSE). Copyright (c) 2026 Rameez Scripts.
