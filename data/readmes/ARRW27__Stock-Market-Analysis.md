# Stock Market Analysis

SmartStock Vision is an existing PHP application for learning about stock markets and tracking a personal list of ticker symbols. It uses PHP, MySQL, and browser-side JavaScript; it has not been converted to a framework.

> **Market data notice:** quotes and daily history come from Alpha Vantage and may be delayed, rate-limited, or unavailable. The application does not fabricate quotes. Pages labelled as demos use illustrative or random values and do not run AI/ML models, trade securities, or save example orders.

## Features

- A long, responsive SmartStock Vision landing page with clear provider-data and demo states.
- Account registration, login, and logout using PHP sessions and password hashing.
- A user-specific watchlist stored in MySQL.
- Provider-sourced stock quotes, daily history, and charts on the dashboard.
- A shared responsive navigation, premium light visual system, and redesigned account/dashboard pages.
- Stock-market learning and interactive educational examples.
- Purchase-order and discrepancy pages are simulations only.
- Contact email is sent only when mail delivery is configured; the newsletter form is a non-persistent demo.

## Technology and architecture

- PHP 8.3 with Apache.
- MySQL with `mysqli`/mysqlnd.
- JavaScript and Chart.js for browser interactions and provider-backed historical charts.
- `style.css`, `nav.php`, `footer.php`, and `site.js` provide shared visual components and responsive navigation.
- `config.php` starts secure sessions, provides CSRF/escaping helpers, and reads database settings from environment variables.
- `api/` contains authenticated JSON endpoints for watchlists and Alpha Vantage data.
- `stock_market.sql` documents the current `users` and `watchlist` tables.
- `Dockerfile` builds the Apache/PHP service used by Render.

The current schema stores watchlist ticker symbols only. Company names, currencies, and historical quotes are not stored in the database.

## Preview

The project includes this existing decorative visual asset:

![SmartStock Vision visual asset](./dashimg.jfif)

It is a decorative preview, not a screenshot of live market data.

## Requirements

- PHP 8.1+ with `mysqli`, mysqlnd, `curl`, JSON, and sessions (the Docker image uses PHP 8.3).
- MySQL 8 recommended.
- A browser with JavaScript enabled.
- An Alpha Vantage API key for provider quotes/history. The rest of the site can load without it; stock data will be marked unavailable.

## Local setup on macOS

Install PHP and MySQL with Homebrew if they are not already installed:

```sh
brew install php mysql
brew services start mysql
php -v
php -m | grep -E 'mysqli|curl|mysqlnd'
find . -type f -name '*.php' -print0 | xargs -0 -n1 php -l
```

Check whether a local database with the project name already exists:

```sh
mysql -u root -p -e "SHOW DATABASES LIKE 'stock_market';"
```

Only if that query returns no database, create a **new development database** from the supplied schema:

```sh
mysql -u root -p < stock_market.sql
```

`stock_market.sql` is a one-time initializer, not an idempotent migration. Do not run it against an existing database; it contains `CREATE DATABASE` and `CREATE TABLE` statements. The application repair does not require changing the existing tables.

For a new local database, create an app user with only the permissions the app needs. Do not create the user again if it already exists:

```sh
mysql -u root -p
```

At the MySQL prompt:

```sql
CREATE USER 'stock_app'@'localhost' IDENTIFIED BY 'choose-a-local-password';
GRANT SELECT, INSERT, DELETE ON stock_market.* TO 'stock_app'@'localhost';
QUIT;
```

Set environment variables in the same terminal. Use that dedicated local MySQL account rather than placing credentials in source files:

```sh
export APP_ENV=local
export DB_HOST=127.0.0.1
export DB_PORT=3306
export DB_NAME=stock_market
export DB_USER=stock_app
export DB_PASSWORD='choose-a-local-password'
export ALPHA_VANTAGE_API_KEY=''
```

Start the development server and open `http://127.0.0.1:8000`:

```sh
php -S 127.0.0.1:8000 -t .
```

Use the browser to test registration, login, sign-out, watchlist add/remove, quote refresh, history/chart, learning pages, and the contact form. The PHP built-in server does not apply `.htaccess`; do not expose it to the public internet. If no Alpha Vantage key is set, the dashboard should show a clear unavailable-data message rather than sample prices.

To run the Docker image locally, first create a private `.env` file using `.env.example` as a reference and fill it with local credentials. Do not commit that file. For a database running on the Mac host, use `DB_HOST=host.docker.internal` in that local Docker environment:

```sh
docker build -t stock-market-analysis .
docker run --rm --env-file .env -p 10000:10000 stock-market-analysis
```

## Environment variables

| Variable | Required | Purpose |
| --- | --- | --- |
| `APP_ENV` | No | Set to `production` to disable browser-visible PHP errors and enable production session-cookie settings. |
| `DB_HOST` | Yes for database features | MySQL hostname or Render private-service hostname. |
| `DB_PORT` | No | MySQL port; defaults to `3306`. |
| `DB_NAME` | Yes for database features | Existing database name. |
| `DB_USER` | Yes for database features | Application database user. |
| `DB_PASSWORD` | Yes for database features | Application database password. |
| `DB_SSL_ENABLED` | No | Set to `true` for TiDB Cloud or another SSL-required MySQL provider. Leave `false` for ordinary local MySQL. |
| `DB_SSL_CA` | No | CA bundle path used when SSL is enabled. The Docker image defaults to `/etc/ssl/certs/ca-certificates.crt`. |
| `ALPHA_VANTAGE_API_KEY` | No | Server-side key for quotes and daily history. Never expose it in browser JavaScript. |
| `CONTACT_EMAIL_TO` | No | Destination address for contact messages. |
| `CONTACT_FROM_EMAIL` | No | Verified sender address for contact mail. The host must also have a working PHP mail transport. |

Keep actual values in your shell or hosting provider's secret environment-variable settings. `.env.example` contains placeholders only.

## Database setup

The existing schema contains:

- `users`: account ID, unique username, password hash, email, and creation timestamp.
- `watchlist`: user ID and ticker symbol, linked to `users`.

The existing schema does not enforce unique email addresses or unique `(user_id, stock_symbol)` pairs. The application checks for duplicate watchlist entries, but changing those constraints safely may require a separately approved database migration. Do not delete or reset existing data.

### TiDB Cloud Starter setup

This application is compatible with TiDB Cloud Starter's public MySQL endpoint because it uses MySQL's TCP protocol and ordinary `mysqli` statements. TiDB requires TLS for standard/public connections. The following setup does not create or pay for any TiDB or Render resource:

1. Create a TiDB Cloud account.
2. Create one **Starter** cluster/instance and note the assigned region and public endpoint.
3. Open **Connect**, choose the **General** connection option for the public MySQL-compatible endpoint, and use TLS.
4. Generate or reset the database password only if it is not already saved.
5. Copy the host, port, username, and password into Render environment variables; TiDB prefixes the SQL username with your cluster prefix.
6. Create the database from the TiDB SQL editor or a MySQL client:

```sql
CREATE DATABASE IF NOT EXISTS stock_market;
USE stock_market;
```

Run [stock_market.sql](./stock_market.sql) once in that database. Do not run it against data you need to preserve. It creates the `users` and `watchlist` tables, so importing it over a non-empty database requires review.

Configure these Render variables after creating the Web Service:

```text
APP_ENV=production
DB_HOST=<TiDB public host>
DB_PORT=<normally 4000>
DB_NAME=stock_market
DB_USER=<TiDB username including its cluster prefix>
DB_PASSWORD=<TiDB database password>
DB_SSL_ENABLED=true
DB_SSL_CA=/etc/ssl/certs/ca-certificates.crt
ALPHA_VANTAGE_API_KEY=<your own key>
```

TiDB public endpoints commonly use port `4000`. Verify the exact host and port in TiDB's generated connection dialog rather than assuming those values.

The Dockerfile includes Debian's CA bundle and verifies the TiDB TLS certificate. TiDB public endpoints require TLS; local MySQL can keep `DB_SSL_ENABLED=false`.

TiDB Starter's current free allowance is the free instance/quota for the first eligible instances, with 5 GiB row storage, 5 GiB columnar storage, and 50 million RUs per instance; organizations have a combined 25 GiB row, 25 GiB columnar, and 250 million RUs. A free instance can be throttled when its quota is exhausted. Usage beyond the free quota or paid Scalable options may require a spending limit and credit card; confirm the current account limits in the TiDB console before enabling any paid setting. Do not add a payment method unless you decide to accept costs later.

Records saved in TiDB persist independently of Render redeployments and restarts. Render Free web-service filesystem changes do not persist, but this application stores users/watchlists in TiDB. TiDB itself owns database persistence and quota.

## Alpha Vantage

Create an Alpha Vantage account and obtain an API key if you want stock data. Configure it as `ALPHA_VANTAGE_API_KEY` in your local environment or Render service settings. The key stays on the server. Provider plan limits apply; the dashboard spaces requests and displays provider errors and cached/unavailable states. Provider quotes and historical daily values should not be treated as guaranteed real-time prices or investment advice.

## Render deployment (not yet deployed)

1. Publish the repository to GitHub only after reviewing the files and `.gitignore`.
2. In Render, create a Web Service connected to that repository and select **Docker**.
3. Use the root `Dockerfile`; set the health-check path to `/health.php`.
4. Configure the `DB_*`, `APP_ENV=production`, and optional API/contact variables in Render's environment settings.
5. Connect an existing MySQL provider or separately provision a private Render MySQL service. The PHP service expects the database's host, port, name, user, and password as environment variables.
6. Deploy and inspect build/runtime logs. Verify account registration, login, watchlist persistence, quote/history status, navigation, and responsive pages.

Render does not offer managed MySQL. A separate managed MySQL provider is the recommended production choice when you want the provider to handle database maintenance and backup features; its cost depends on provider and region. Render's alternative is a self-managed MySQL private service with a persistent disk mounted at `/var/lib/mysql`. That option requires you to manage MySQL upgrades and logical backups. Render's current listed disk rate is $0.25/GB/month (10 GB is about $2.50/month), in addition to compute; the smallest listed paid compute is $7/month per service. A paid PHP web service plus a separate paid MySQL service and 10 GB disk would therefore start around $16.50/month before other charges. Render creates disk snapshots, but recommends logical database backups for custom MySQL rather than restoring a disk snapshot. Free web services sleep after 15 minutes without traffic, and free services cannot use persistent disks, so they are suitable for demos rather than a durable production app. Prices and plan limits can change; confirm them in Render's dashboard.

No database infrastructure has been provisioned and this project has not been published or deployed. A live URL will be added after a separately approved deployment.

## Current limitations and future work

- No trained forecasting model, computer-vision system, brokerage/trading integration, or saved purchase-order workflow exists.
- Contact messages require a working mail transport and configured sender/destination. Newsletter subscriptions are not stored.
- Only ticker symbols persist; the current schema has no company metadata or quote-history tables.
- Alpha Vantage availability and limits depend on its service plan.
- Add automated integration tests, screenshot captures, accessibility checks, and an email-delivery provider after deployment requirements are confirmed.
