# Autonomous Email Intelligence Agent

A TypeScript/Node.js email triage agent that reads unread Gmail messages, uses Google Gemini to classify and summarize them, validates AI output with Zod, deduplicates processed messages in MySQL/TiDB, and sends priority alerts to Telegram.

This project demonstrates AI integration, structured output validation, email automation, database deduplication, scheduled jobs, and secure environment-based configuration.

## What the agent does

1. Connects to Gmail through IMAP.
2. Fetches the newest unread messages.
3. Filters automated bank noise.
4. Sends email metadata and a short body preview to Gemini.
5. Validates the response against a strict Zod schema.
6. Stores processed message IDs in MySQL/TiDB.
7. Sends recruiter, interview, assessment, security, and urgent alerts to Telegram.
8. Runs daily at 8:00 AM IST or on demand through the HTTP `/run` endpoint.

## Architecture

```text
Gmail Inbox
    |
    | IMAP
    v
Email parsing and filtering
    |
    v
Google Gemini analysis
    |
    | Zod schema validation
    v
MySQL/TiDB deduplication
    |
    v
Priority filtering
    |
    v
Telegram notification
```

## Key features

- Fetches unread Gmail messages using IMAP.
- Processes the newest messages first.
- Handles calendar invite attachments.
- Uses Google Gemini for classification and summarization.
- Enforces structured AI responses with Zod.
- Categorizes recruiter, interview, assessment, security, routine, and marketing emails.
- Processes emails in batches of 25.
- Stores processed message IDs to prevent duplicate analysis.
- Runs daily through `node-cron`.
- Supports manual execution through `/run` and `/cron-run`.
- Uses environment variables for credentials and deployment settings.

## Technology stack

- TypeScript
- Node.js
- `imapflow` and `mailparser`
- Google Gemini through the Vercel AI SDK
- Zod
- MySQL/TiDB with `mysql2`
- `node-cron`
- Telegram Bot API
- Axios
- dotenv

## Project structure

```text
src/
├── agent.ts         # Gemini prompt, schema, and structured analysis
├── db.ts            # MySQL/TiDB pool and processed-email deduplication
├── gmailService.ts  # Gmail IMAP connection and email parsing
├── index.ts         # Scheduler, HTTP server, and pipeline orchestration
└── notifier.ts      # Telegram notification helper
```

## Prerequisites

- Node.js 20 or newer
- A Gmail account with IMAP enabled
- A Gmail App Password
- A Google Gemini API key
- A MySQL-compatible database such as MySQL or TiDB
- A Telegram bot and target chat ID

## Environment configuration

Copy `.env.example` to `.env` and fill in your own values:

```bash
cp .env.example .env
```

| Variable | Purpose |
|---|---|
| `GMAIL_USER` | Gmail address used for IMAP login |
| `GMAIL_APP_PASSWORD` | Gmail App Password without spaces |
| `GEMINI_API_KEY` | Google Gemini API key |
| `DATABASE_URL` | MySQL/TiDB connection URL, including username, password, host, port, and database |
| `TELEGRAM_BOT_TOKEN` | Telegram bot token |
| `TELEGRAM_CHAT_ID` | Destination Telegram chat ID |
| `CRON_SECRET` | Secret header value required to trigger `/run` or `/cron-run` |
| `PORT` | HTTP health-check port; defaults to `3000` |

Never commit `.env` or any real credential.

## Database setup

Create a `processed_emails` table in your database:

```sql
CREATE TABLE processed_emails (
  id VARCHAR(255) PRIMARY KEY,
  subject VARCHAR(500) NOT NULL,
  sender VARCHAR(255) NOT NULL,
  category VARCHAR(100) NOT NULL,
  urgency_score TINYINT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

The table prevents the same email from being analyzed more than once.

## Installation

```bash
npm install
npm run build
```

## Running locally

```bash
npm run dev
```

The process starts:

- an HTTP server for health checks
- a daily cron job at 8:00 AM IST
- a manual trigger at `http://localhost:3000/run`

For a production build:

```bash
npm run build
npm start
```

The repository also includes `ecosystem.config.cjs` for running the compiled application with PM2.

## Render deployment

The application can be deployed as a Node.js web service on Render:

1. Create a new Render web service from this repository.
2. Set the build command to `npm install && npm run build`.
3. Set the start command to `npm start`.
4. Add every variable from `.env.example` to the Render environment settings.
5. Ensure the database URL uses a TLS-enabled TiDB Cloud or MySQL endpoint.
6. Keep the service reachable through its public health-check URL.

The process binds to `PORT`, so Render can provide that value automatically.

## Scheduled execution

The application contains an internal cron schedule for 8:00 AM IST. For an external keepalive or trigger, configure cron-job.org to request the deployed `/run` endpoint at the desired interval.

The `/run` and `/cron-run` routes trigger the same triage pipeline. Send `x-cron-secret` with the value of `CRON_SECRET` when invoking either route:

```bash
curl -H "x-cron-secret: YOUR_CRON_SECRET" https://YOUR_SERVICE_URL/run
```

The routes return `401 Unauthorized` when the secret is missing or incorrect.

## Security notes

- No credentials or personal account identifiers are stored in source code.
- `.env`, credentials, tokens, build output, and dependencies are excluded by `.gitignore`.
- Database and Gmail credentials are required at runtime.
- Use a dedicated Gmail account or a restricted App Password for production.
- Rotate credentials immediately if they were ever committed to an older repository or shared publicly.
- Restrict database access to the minimum required network and account permissions.
- Protect externally triggered runs with `CRON_SECRET` and rotate it if it is exposed.

## Limitations

- Gmail access is implemented through IMAP and a Gmail App Password.
- The application currently reads unread messages and does not mark them as read.
- Email body content is truncated before AI analysis.
- Telegram delivery is best-effort and logs delivery failures.
- The project is designed for a single Gmail account and one notification destination.

## Future improvements

- Add automated unit and integration tests.
- Add OAuth 2.0 support for Gmail.
- Add retry and backoff policies for external APIs.
- Add structured application logging and metrics.
- Add configurable classification rules.
- Add support for multiple Gmail accounts and Telegram destinations.

## License

MIT
