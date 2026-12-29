<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-lockup-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-lockup-light.svg" />
    <img src="assets/logo-lockup-dark.svg" alt="Muninn — 24/7 AI Cybersecurity Job Scout" width="440" />
  </picture>

  <p>
    <em>Named after Odin's raven of memory and intelligence — scouting 30+ direct ATS &amp; remote job boards every 15 minutes, enforcing strict remote rules, and pinging Discord with verified apply links and human-sounding cover notes.</em>
  </p>

  <p>
    <a href="https://github.com/Muhammad-Iqbal-Latif/muninn/actions/workflows/ci.yml">
      <img src="https://github.com/Muhammad-Iqbal-Latif/muninn/actions/workflows/ci.yml/badge.svg" alt="CI" />
    </a>
    <a href="https://github.com/Muhammad-Iqbal-Latif/muninn/actions/workflows/hunt.yml">
      <img src="https://github.com/Muhammad-Iqbal-Latif/muninn/actions/workflows/hunt.yml/badge.svg" alt="Muninn 15-min Scout" />
    </a>
    <img src="https://img.shields.io/badge/python-3.11%2B-111318?logo=python&logoColor=D99B38" alt="Python 3.11+" />
    <img src="https://img.shields.io/badge/schedule-every%2015m-111318?labelColor=111318&color=D99B38" alt="Runs every 15m" />
    <a href="LICENSE">
      <img src="https://img.shields.io/badge/license-MIT-111318" alt="MIT License" />
    </a>
  </p>

  <br />

  <img src="assets/demo.gif" alt="Muninn live terminal pipeline scouting 30+ boards and sending Discord job alerts" width="900" />
</div>

---

## Why Muninn?

Most job-alert bots dump noisy keyword matches, leak foreign hybrid/onsite roles, or write robotic cover letters. **Muninn** is engineered as a two-stage retrieval + reranking pipeline:

1. **Strict Geography & Work-Mode Guard:** Allows **onsite, hybrid, or remote inside Pakistan**, and **strictly 100% remote outside Pakistan** — blocking foreign hybrid/onsite postings, US/UK security clearances, and single-country residency locks in both Stage-1 and full-description Stage-2 review (up to 14,000 chars).
2. **Persistent SQLite Memory & Drip Queue:** Deduplicates across boards by canonical URL and normalized `(company, title)` hash, queues candidates by priority, and drips top matches on a steady **15-minute 24/7 cadence** without spamming.
3. **Structured LLM Matching (Zero Paid Subscriptions):** Uses **Gemini (`gemini-3.1-flash-lite`)** with automatic fallback models and strict **Pydantic** schema validation — or swap to **Groq**, **OpenRouter**, or local **Ollama** via one env var.
4. **Casual, Human Cover Notes + Direct Apply Links:** Drafts short, conversational 3–4 sentence notes tailored to each company (explicitly banning AI clichés) and sends rich Discord cards using the Muninn avatar with clickable direct job-posting URLs.

## Quick start

```bash
git clone https://github.com/Muhammad-Iqbal-Latif/muninn.git
cd muninn
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
cp .env.example .env   # add GEMINI_API_KEY, DISCORD_WEBHOOK_URL, and your CV path
muninn test-discord
muninn run
```

## Architecture

```mermaid
flowchart LR
    A["30+ Async Sources<br/>Greenhouse (21), Ashby (8),<br/>Lever, SmartRecruiters, Jobicy UK/US,<br/>Working Nomads, Remotive, RemoteOK,<br/>Himalayas, Arbeitnow, WWR RSS,<br/>+ Optional Adzuna/Reed/JSearch/Gmail"] --> B["SQLite Memory<br/>& Priority Queue"]
    B --> C["Stage-1 Prefilter<br/>(Cyber Domain, Seniority,<br/>Foreign Hybrid/Geo-Lock Guard)"]
    C --> D["Stage-2 LLM Consumer<br/>(Full-Description Review via<br/>Gemini 3.1 Flash Lite + Fallback)"]
    D --> E["Drip Notification Queue<br/>(15-Min 24/7 Cadence)"]
    E --> F["Discord Webhook Alert<br/>(Clickable Title + Direct Apply Link<br/>+ @Ping + Casual Cover Note)"]
```

## Built-In Niche Sources (Zero Keys Needed)
- **Direct US/UK/Global Cybersecurity ATS Boards (100% Direct Application URLs):**
  - **Greenhouse (21 firms):** Bishop Fox, Bugcrowd, Synack, Huntress, Tines (UK/IE/US), Recorded Future (UK/US), Veracode, Bitwarden, Cloudflare, Datadog, Elastic, Okta, Tailscale, Zscaler, Fireblocks, Fastly, Monzo (UK), Canonical (UK/Remote), GitLab, Stripe, Coinbase
  - **Ashby (8 firms):** Socket (npm Supply Chain), HackerOne, Snyk (UK/US), Semgrep, 1Password, Vanta, Drata, Deliveroo (UK)
  - **Lever:** Palantir (US & UK London)
  - **SmartRecruiters:** Wise (UK London)
- **Global / UK / US Remote Tech Aggregators:**
  - **Jobicy** (Global Security + dedicated `geo=uk` and `geo=usa` feeds)
  - **Working Nomads** (US, UK, EMEA, APAC remote)
  - **We Work Remotely** (full RSS feed)
  - **Remotive**, **RemoteOK**, **Himalayas**, **Arbeitnow**
- **Optional Plug-and-Play Adapters (Free Keys):**
  - **Reed.co.uk** (Official UK IT/Cyber API)
  - **Adzuna** (Official UK `gb` + US `us` API)
  - **JSearch** (Google Jobs — great for Islamabad local roles)
  - **Gmail IMAP Alerts** (Parses LinkedIn / Indeed / Rozee.pk alert emails safely with zero scraping)

---

## Running 24/7 (Every 15 Minutes)

### Option A: Cloud 24/7 on GitHub Actions (Runs Even When Your PC Is Off)
[`.github/workflows/hunt.yml`](.github/workflows/hunt.yml) runs automatically at **`*/15 * * * *` (every 15 minutes, 24/7)** with `actions/cache` persisting `data/jobs.db` between runs.
> **Note:** On a public GitHub repository, GitHub Actions provides **unlimited free minutes**. Your `.env`, `data/cv.pdf`, and `data/jobs.db` remain `.gitignore`d while credentials and `CV_TEXT` live safely in **GitHub Repository Secrets**.

Add these Secrets under **Settings → Secrets and variables → Actions**:
- `GEMINI_API_KEY`
- `DISCORD_WEBHOOK_URL`
- `DISCORD_USER_ID` *(optional — `@pings` your phone on matching alerts)*
- `CV_TEXT` *(plain text of your CV so your PDF never enters git)*
- *(Optional)* `DISCORD_LOGS_WEBHOOK_URL`, `ADZUNA_APP_ID`, `ADZUNA_APP_KEY`, `REED_API_KEY`, `JSEARCH_API_KEY`, `GMAIL_IMAP_USER`, `GMAIL_IMAP_APP_PASSWORD`

### Option B: Local 24/7 Daemon (Exact 15-Min Cadence)
```bash
# Run interactively every 15 minutes
.venv/bin/muninn watch --interval 15

# Or install as a background Linux systemd user service (auto-starts on login)
./scripts/install-systemd-service.sh 15
```

---

## Useful CLI Commands
```bash
muninn show-cv                         # Verify CV extraction, geo mode & sources
muninn test-discord                    # Send a test match card to Discord
muninn run --dry-run --limit 5         # Dry-run without DB writes or Discord posts
muninn run --limit 10 --notify-limit 3 # Run one live cycle
muninn watch --interval 15             # Run continuously every 15 minutes
muninn stats                           # View SQLite queue, run count & top matches
```

## Running with Docker / Podman
```bash
docker build -t muninn .
docker run --rm --env-file .env -v ./data:/app/data muninn run
```

## Brand Assets

| Asset | Purpose |
| :--- | :--- |
| [`assets/logo.svg`](assets/logo.svg) / [`assets/logo.png`](assets/logo.png) | Primary Muninn emblem & Discord webhook avatar (`512×512`) |
| [`assets/logo-dark.svg`](assets/logo-dark.svg) / [`assets/logo-light.svg`](assets/logo-light.svg) | Standalone adaptive dark/light marks |
| [`assets/logo-lockup-dark.svg`](assets/logo-lockup-dark.svg) / [`assets/logo-lockup-light.svg`](assets/logo-lockup-light.svg) | Horizontal README header lockups |
| [`assets/demo.gif`](assets/demo.gif) | Animated terminal-to-Discord pipeline demo |
| [`assets/social-preview.png`](assets/social-preview.png) | `1280×640` GitHub Social Preview banner |

## Development
```bash
ruff check src tests
pytest -v
```
