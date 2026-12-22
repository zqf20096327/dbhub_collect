# XVD — X/Twitter Video Downloader

<p align="center">
  <img src="og-image/Twitter2.PNG" alt="XVD — download X/Twitter videos instantly in free, fast, HD quality">
</p>

<p align="center">
  <a href="https://xvid.unaux.com/"><img src="https://img.shields.io/badge/Live%20Demo-Open%20Website-2563EB?style=for-the-badge" alt="Open the live demo"></a>
  <a href="https://t.me/x2mate_bot"><img src="https://img.shields.io/badge/Telegram-Open%20Bot-26A5E4?style=for-the-badge&logo=telegram&logoColor=white" alt="Open the X2Mate Telegram bot"></a>
</p>

<p align="center"><strong>Fast, simple video downloads from the web or directly in Telegram.</strong></p>

**English:** XVD helps you get available video quality options from public X/Twitter posts through a clean, mobile-friendly website or the Telegram bot.

**বাংলা:** XVD দিয়ে public X/Twitter post-এর ভিডিও available quality-তে ডাউনলোড করুন—সহজ, mobile-friendly ওয়েবসাইটে অথবা সরাসরি Telegram bot থেকে।

> **License:** All Rights Reserved. See [LICENSE](LICENSE).  
> **লাইসেন্স:** সর্বস্বত্ব সংরক্ষিত। বিস্তারিত [LICENSE](LICENSE) ফাইলে দেখুন।

## Contents

- [Project overview](#project-overview)
- [Features](#features)
- [Project layout](#project-layout)
- [Requirements](#requirements)
- [Run the website locally with XAMPP](#run-the-website-locally-with-xampp)
- [Deploy the website to hosting](#deploy-the-website-to-hosting)
- [Telegram bot setup](#telegram-bot-setup)
- [Bot webhook and large-video flow](#bot-webhook-and-large-video-flow)
- [Troubleshooting](#troubleshooting)
- [Production notes](#production-notes)
- [Legacy bot snapshots](#legacy-bot-snapshots)
- [License and third-party services](#license-and-third-party-services)

## Project overview

The project has two primary parts:

1. **Website:** the root `index.php` frontend calls `api/download.php`. The extractor tries third-party X/Twitter video metadata services (FxTwitter, VxTwitter, and the X syndication API); their availability and response format can change independently of this project.
2. **Telegram bot:** `Telegram-Bot/bot.php` receives Telegram webhook updates and delegates URL extraction, quality selection, sending, rate limiting, and logging to classes in `Telegram-Bot/includes/`.

**বাংলা:** মূল website-এর entry point `index.php`; download request যায় `api/download.php`-তে। Video তথ্য পেতে FxTwitter, VxTwitter ও X syndication API চেষ্টা করা হয়—এগুলো third-party service, তাই তাদের availability/code পরিবর্তন হতে পারে। Telegram bot-এর webhook entry point `Telegram-Bot/bot.php`।

## Features

### Website

- Accepts public X/Twitter status URLs and displays available video options.
- Supports multiple videos and individual quality/download options when returned by the extractor.
- Responsive desktop and mobile layouts, plus alternate page templates under `home/`, `mobile/`, and `pages/`.
- Admin pages for analytics, SEO, site branding, custom CSS, maintenance mode, custom media ads, paid ad placements, and Popunder code.
- Large-file landing page at `web-download.php`, used by the bot fallback.

**বাংলা:** Website-এ public X/Twitter URL, একাধিক video ও available quality option, mobile-friendly layout, admin analytics/settings/ads এবং বড় video-এর জন্য `web-download.php` landing page রয়েছে।

### Telegram bot

- Commands: `/start`, `/help`, `/about`, and `/donate`.
- Replies to a video post with available quality buttons.
- Uses Telegram's webhook API; it does not need a continuously running polling process.
- Routes videos larger than the Telegram upload threshold to the configured website download page.
- Stores bot analytics and operational logs in the configured database and `logs/` directory.

**বাংলা:** বটে `/start`, `/help`, `/about`, `/donate` command, quality button, webhook, বড় video-এর website fallback এবং database/log analytics আছে।

## Project layout

```text
XVD/
├── index.php                 # Main website
├── api/download.php          # Website video extraction API
├── web-download.php          # Browser download page for large bot videos
├── admin/                    # Website administration
├── includes/
│   ├── config.php            # Website database/site configuration
│   ├── db.php                # Website PDO database wrapper
│   ├── analytics.php         # Website visitor/download analytics
│   ├── embeds.php            # Validated media embed helpers
│   └── paid-ads.php          # Site-wide Popunder renderer
├── database/
│   ├── install.php           # Initializes website tables and defaults
│   ├── init_db.php           # Alternate database initializer
│   └── schema.sql            # SQL dump; inspect/sanitize before reuse
├── uploads/                  # Uploaded logos, ads, favicons, and popups
└── Telegram-Bot/
    ├── bot.php               # Telegram webhook endpoint
    ├── setup.php             # CLI webhook set/info/delete utility
    ├── includes/
    │   ├── config.php        # Bot token, webhook, DB, and limit settings
    │   ├── BotHandler.php    # Bot commands, downloads, fallback, and logs
    │   ├── TelegramAPI.php   # Telegram Bot API client
    │   ├── TwitterVideoExtractor.php
    │   └── db.php            # Bot PDO connection/table helpers
    ├── admin/                # Bot administration and DB setup
    ├── logs/                 # Runtime logs/cache; keep private
    └── tmp/                  # Temporary video files; keep private
```

**বাংলা:** এই tree-তে মূল website ও primary `Telegram-Bot/` দেখানো হয়েছে। `Telegram-Bot/Claude`, `Claude1` এবং nested `XVid-TG-Botv0` আলাদা পুরোনো/পরীক্ষামূলক snapshot—নতুন deployment-এর জন্য primary bot হিসেবে `Telegram-Bot/` ব্যবহার করুন।

## Requirements

| Component | Recommended requirements |
|---|---|
| Complete website + bot | PHP 8.0 or newer |
| Database | MySQL or MariaDB, with separate databases or credentials as appropriate |
| PHP extensions | cURL, PDO, PDO MySQL (`pdo_mysql`), fileinfo, JSON, and OpenSSL/TLS support |
| Web server | Apache is used by the XAMPP setup and `.htaccess`; HTTPS is required for a public Telegram webhook |
| Writable paths | Website `uploads/`; bot `Telegram-Bot/logs/` and `Telegram-Bot/tmp/` |
| Network access | Outbound HTTPS from PHP to Telegram and the video metadata/download services |

**বাংলা:** পুরো website ও bot একসঙ্গে চালাতে PHP 8.0+, MySQL/MariaDB, `curl`, `PDO MySQL`, `fileinfo`, JSON, HTTPS এবং writable upload/log/temp directory দরকার। Public Telegram webhook-এর জন্য HTTPS বাধ্যতামূলক।

The bot uses PHP 8 features such as union types and `str_starts_with()`. No Composer install is currently required by the primary website or bot.

**বাংলা:** Primary bot-এ PHP 8-এর feature ব্যবহৃত হয়েছে। বর্তমানে website বা primary bot-এর জন্য Composer dependency install করার দরকার নেই।

## Run the website locally with XAMPP

### 1. Start XAMPP and place the project

1. Install XAMPP with PHP 8.0+ and MySQL/MariaDB.
2. Put the project folder at `C:\xampp\htdocs\XVD`.
3. Start **Apache** and **MySQL** from the XAMPP Control Panel.

**বাংলা:** PHP 8.0+ সমর্থিত XAMPP install করে project-টি `C:\xampp\htdocs\XVD`-এ রাখুন, তারপর Apache ও MySQL চালু করুন।

### 2. Create and configure the website database

1. In phpMyAdmin, create an empty database (for example, `XVD`) and a database user with only the permissions the app needs.
2. Edit `includes/config.php` and set the website's database host, database name, user, password, and canonical site URL.

**বাংলা:** phpMyAdmin-এ empty database ও সীমিত permission-সহ user তৈরি করুন। `includes/config.php`-তে database তথ্য ও canonical site URL বসান।

### 3. Initialize the website tables

From PowerShell:

```powershell
Set-Location C:\xampp\htdocs\XVD
C:\xampp\php\php.exe .\database\install.php
```

The installer creates the core website tables and default settings. The paid ad table is also created by the website ad-settings page when it is first opened and the database is available.

**বাংলা:** উপরের command একবার চালালে core website table ও default setting তৈরি হবে। Database চালু থাকা অবস্থায় website-এর ad-settings page প্রথমবার খুললে paid ads table-ও তৈরি হয়।

`database/schema.sql` is a phpMyAdmin export. For a fresh installation, use the installer above; import the SQL file only when its contents match the target database.

**বাংলা:** `database/schema.sql` হলো phpMyAdmin export। নতুন installation-এর জন্য উপরের installer ব্যবহার করুন; SQL file import করার আগে target database-এর সঙ্গে এর contents মিলিয়ে নিন।

### 4. Open and test the website

- Website: `http://localhost/XVD/`
- Website admin login: `http://localhost/XVD/admin/login.php`
- Main download API: `http://localhost/XVD/api/download.php`

Sign in with the admin account configured for your installation.

**বাংলা:** Website খুলুন `http://localhost/XVD/` থেকে এবং admin login করুন `http://localhost/XVD/admin/login.php`-এ। Installation-এর জন্য configure করা admin account ব্যবহার করুন।

### Website database tables

The website installer initializes the core tables for admin users, downloads, visitors, SEO settings, site settings, system settings, and custom media ads. `paid_ads` is provisioned by the admin ad settings page.

**বাংলা:** Website installer admin user, downloads, visitors, SEO/site/system settings এবং custom ads-এর core table তৈরি করে। `paid_ads` table admin ad settings page থেকে provision হয়।

## Deploy the website to hosting

1. Choose hosting with PHP 8.0+, MySQL/MariaDB, cURL, PDO MySQL, and a valid HTTPS certificate.
2. Upload the website files to the hosting document root (for example, `public_html/`). Keep the expected folder structure so `includes/`, `api/`, `admin/`, and `assets/` resolve correctly.
3. Create a database and update `includes/config.php` with the production connection details and correct public site URL.
4. Run `database/install.php` using the host's PHP CLI/SSH. If CLI is unavailable, use a secure database setup process supplied by the host; do not leave setup utilities publicly accessible.
5. Ensure the web server can write to the required `uploads/` subdirectories. Use the narrowest suitable permissions; do not use `777`.
6. Log in to the website admin and verify the site name/logo, SEO values, ads, and maintenance settings.
7. Test a public X/Twitter URL and verify the output on desktop and mobile.

**বাংলা:** Hosting-এ PHP 8.0+, MySQL/MariaDB, cURL/PDO MySQL ও valid HTTPS থাকতে হবে। Site files document root-এ upload করে config/database ঠিক করুন, CLI দিয়ে installer চালান, শুধু প্রয়োজনীয় upload folder writable করুন (কখনও `777` নয়), তারপর admin ও download flow পরীক্ষা করুন।

## Telegram bot setup

The supported primary bot is in `Telegram-Bot/`. It is a webhook-based PHP bot.

**বাংলা:** Primary bot হলো `Telegram-Bot/`-এর bot; এটি PHP webhook ভিত্তিক।

### 1. Create a Telegram bot

Use [@BotFather](https://t.me/BotFather) to create the bot and obtain its token. Keep the token private.

**বাংলা:** [@BotFather](https://t.me/BotFather)-এ bot তৈরি করে token নিন; token গোপন রাখুন।

### 2. Configure the bot

Edit `Telegram-Bot/includes/config.php` on the server. Configure these values with your own private settings:

| Setting | Purpose |
|---|---|
| `BOT_TOKEN` | Token issued by BotFather |
| `BOT_USERNAME` | Bot username without `@` |
| `WEBHOOK_URL` | Public HTTPS URL ending in `/Telegram-Bot/bot.php` (adjust if deployed elsewhere) |
| `DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASS`, `DB_CHARSET` | Bot database connection |
| `WEB_DOWNLOAD` | Public URL to the deployed website's `web-download.php` |
| `MAX_TELEGRAM_VIDEO_SIZE_BYTES` | Telegram upload threshold; configured as 20 MiB in this bot |
| `MAX_VIDEO_SIZE_BYTES` | Legacy constant in the primary bot config; current send/fallback checks use `MAX_TELEGRAM_VIDEO_SIZE_BYTES` |
| `TMP_DIR`, `TMP_TTL` | Temporary download directory and cleanup age |
| `RATE_LIMIT_MAX`, `RATE_LIMIT_WINDOW` | Per-user rate limit values |
| `BOT_DEBUG` | Reserved config flag; the primary webhook currently writes update logs regardless of this value |

**বাংলা:** Server-এ `Telegram-Bot/includes/config.php`-তে BotFather token, bot username, HTTPS webhook URL, bot database, `WEB_DOWNLOAD`, size/rate limit ও temp settings configure করুন। `MAX_VIDEO_SIZE_BYTES` ও `BOT_DEBUG` primary bot-এ বর্তমানে কার্যকর setting নয়।

The website and bot use separate configuration files and may use separate databases. Configure both independently.

**বাংলা:** Website ও bot-এর config আলাদা; চাইলে database-ও আলাদা রাখুন এবং দুটোই আলাদাভাবে configure করুন।

### 3. Prepare the bot database and writable directories

1. Create a MySQL/MariaDB database and set the bot database values in `Telegram-Bot/includes/config.php`.
2. Create `Telegram-Bot/logs/` and `Telegram-Bot/tmp/` if they do not exist.
3. Grant the PHP/web-server user write access only to those required directories.
4. Log in to `Telegram-Bot/admin/` and use **DB Setup & Tools** to create/verify the bot tables (`users`, `pasted_links`, `downloads`, and `bot_commands`).

**বাংলা:** Bot-এর জন্য database তৈরি করে config দিন। `logs/` ও `tmp/` না থাকলে তৈরি করে web server-কে শুধু প্রয়োজনীয় write permission দিন। এরপর bot admin-এর **DB Setup & Tools** দিয়ে table তৈরি/যাচাই করুন।

Keep logs and cached URLs private; they can contain user messages, URLs, and operational details.

**বাংলা:** Log ও URL cache private রাখুন—এগুলোতে user message, URL এবং operational তথ্য থাকতে পারে।

### 4. Deploy and register the webhook

Upload the `Telegram-Bot/` directory so the configured webhook URL is publicly reachable over HTTPS. From the bot directory, use PHP CLI:

```powershell
Set-Location C:\xampp\htdocs\XVD\Telegram-Bot
C:\xampp\php\php.exe .\setup.php info
C:\xampp\php\php.exe .\setup.php set
C:\xampp\php\php.exe .\setup.php info
```

On Linux/shared hosting with SSH:

```sh
cd /path/to/public_html/Telegram-Bot
php setup.php info
php setup.php set
php setup.php info
```

To remove the webhook:

```sh
php setup.php delete
```

**বাংলা:** `Telegram-Bot/` HTTPS-এ public হওয়ার পর bot directory থেকে `setup.php set` চালিয়ে webhook register করুন। `info` দিয়ে URL ও pending update/error দেখুন; বন্ধ করতে `delete` চালান।

Test in Telegram with `/start`, `/help`, then send a public X/Twitter status URL.

**বাংলা:** Telegram-এ `/start`, `/help` চালিয়ে public X/Twitter status URL পাঠিয়ে পরীক্ষা করুন।

## Bot webhook and large-video flow

The bot extracts a post URL, requests video metadata, and shows quality buttons. It attempts to send the chosen video through Telegram. If the file is larger than the configured 20 MiB Telegram threshold, the bot directs the user to the configured `WEB_DOWNLOAD` page instead.

**বাংলা:** Bot post URL থেকে video metadata এনে quality button দেখায়। বেছে নেওয়া video Telegram দিয়ে পাঠানোর চেষ্টা করে; configured 20 MiB threshold-এর বেশি হলে `WEB_DOWNLOAD` page-এ পাঠায়।

For this fallback to work:

- Deploy the website's `web-download.php` and `api/download.php`.
- Set `WEB_DOWNLOAD` to the public `web-download.php` URL.
- Ensure that URL is reachable over HTTPS and can process the requested public post URL.
- Keep the website and bot deploys in sync when changing domains or paths.

**বাংলা:** Fallback-এর জন্য website-এর `web-download.php` ও `api/download.php` deploy থাকতে হবে। `WEB_DOWNLOAD`-এ public HTTPS URL দিন এবং domain/path বদলালে website ও bot—দুটো config-ই মিলিয়ে আপডেট করুন।

## Troubleshooting

| Problem | Checks |
|---|---|
| Website cannot connect to MySQL | Verify the website `includes/config.php` values, database exists, user permissions, and `pdo_mysql` is enabled. |
| Website cannot extract a video | Confirm the URL is a public X/Twitter status containing video; check PHP cURL/outbound HTTPS and remember third-party extractors can be unavailable. |
| Bot does not reply | Run `php setup.php info`; confirm `WEBHOOK_URL`, HTTPS certificate, public reachability of `bot.php`, `BOT_TOKEN`, and `logs/errors.log`. |
| Telegram webhook reports an error | Check the last error from `setup.php info`, server PHP logs, outbound HTTPS, and writable bot log directories. |
| Bot table/setup error | Verify bot DB settings, then use the bot admin's **DB Setup & Tools** page. |
| Large video opens an error page | Confirm `WEB_DOWNLOAD` points to the deployed `web-download.php`; also verify the website API is working and the post is public. |
| Upload or temp file fails | Check available disk space and permissions for the specific `uploads/`, `Telegram-Bot/logs/`, or `Telegram-Bot/tmp/` directory. |

**বাংলা:** Database error হলে config, permission ও `pdo_mysql` দেখুন; extraction error হলে URL public কিনা এবং cURL/outbound HTTPS দেখুন। Bot reply না দিলে `setup.php info`, webhook URL/certificate, token এবং `logs/errors.log` যাচাই করুন। বড় video fallback error দিলে `WEB_DOWNLOAD`, `web-download.php` ও website API পরীক্ষা করুন।

## Production notes

- Configure database credentials and the Telegram bot token for your own server environment.
- Keep bot `logs/` and `tmp/` inaccessible to direct web requests.
- Use HTTPS for the website and webhook. Grant write access only to the required upload, log, and temporary directories.
- Use trusted ad providers; paid ad code runs as JavaScript on public pages. Popunder placement is site-wide.
- Follow X/Twitter, Telegram, hosting-provider, and applicable copyright/privacy terms. Users must have rights to download and use the media.

**বাংলা:** নিজের server-এর জন্য database credential ও Telegram bot token configure করুন। `logs/` ও `tmp/` সরাসরি web access থেকে block করুন। Website ও webhook-এ HTTPS ব্যবহার করুন এবং প্রয়োজনীয় directory-তেই write permission দিন। Trusted ad provider ব্যবহার করুন; Popunder পুরো site-এ চলে। X/Twitter, Telegram, hosting provider এবং প্রযোজ্য copyright/privacy terms মেনে চলুন।


## License and third-party services

This project is **All Rights Reserved**. See [LICENSE](LICENSE); no reuse rights are granted without prior written permission, except as permitted by applicable law. Third-party software, assets, X/Twitter metadata providers, Telegram, CDN-hosted frontend libraries, and advertising providers remain subject to their own licenses or terms.

**বাংলা:** এই project **All Rights Reserved**। [LICENSE](LICENSE) দেখুন। প্রযোজ্য আইন অনুমতি না দিলে, copyright holder-এর লিখিত অনুমতি ছাড়া project-এর original code বা materials পুনর্ব্যবহার করা যাবে না। Third-party software, asset, X/Twitter provider, Telegram, CDN library ও advertising provider তাদের নিজস্ব license/terms-এর অধীন।
