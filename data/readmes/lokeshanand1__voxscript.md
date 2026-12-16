# VoxScript — Real-Time Multilingual Speech-to-Text

VoxScript is a functional Python web application for **real-time multilingual speech-to-text** (with first-class support for Hindi, English, and Hindi-English code-switched **Hinglish**), backed by **Google's Gemini Live API** (`gemini-3.5-transcribe-live`) and **TiDB Cloud Starter** (MySQL-compatible cloud database with TLS verification).

---

## 1. Project Overview

VoxScript demonstrates practical real-time audio streaming, asynchronous WebSocket transcription, secure cloud database persistence, and complete CRUD history management in clean, beginner-friendly Python.

End-to-end data flow in simple terms:

> **Microphone → Audio capture (`streamlit-webrtc`) → 16 kHz Mono PCM conversion (`PyAV` + `NumPy`) → Gemini Live API (`gemini-3.5-transcribe-live`) → Live & finalized transcribed text → TiDB Cloud Starter database (`mysql-connector-python` over TLS) → Transcription Dashboard (View, Edit, Search, Delete, Download TXT).**

---

## 2. Features

- **Live Browser Microphone Streaming**: Captures audio directly in the browser via WebRTC (`streamlit-webrtc`) without custom JavaScript or Node.js.
- **Real-Time Multilingual & Hinglish Transcription**: Uses `gemini-3.5-transcribe-live` in `VERBATIM` mode with automatic language detection (`language_codes=[]`), preserving mixed Hindi (Devanagari) and English script without unwanted translation or rewriting.
- **Interim + Finalized Display**: Shows speculative partial words (`interim_input_transcription`) in a live preview box as you speak and commits finalized utterances (`input_transcription`) in sequence without duplication.
- **Audio Activity & Session Timer**: Live microphone volume meter, waveform bar visualizer, and a 10-minute Gemini Live session countdown warning with seamless automatic reconnection (`SessionResumptionConfig` + preserved finalized transcript).
- **Review, Edit & Download**: Edit completed transcriptions before saving or export directly as UTF-8 `.txt` files.
- **TiDB Cloud CRUD Dashboard**: View total record counts, search across titles/transcripts/languages, inspect full transcripts, edit and save changes, delete with confirmation, and download any saved record.

---

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.11+ |
| Frontend | Streamlit |
| Audio capture | `streamlit-webrtc` |
| Audio processing | PyAV (`av`) and NumPy |
| Speech recognition | Gemini Live API (`v1beta`) |
| AI model | `gemini-3.5-transcribe-live` |
| Gemini SDK | `google-genai` |
| Database | TiDB Cloud Starter (MySQL-compatible, TLS required) |
| Database driver | `mysql-connector-python` |
| Configuration | `python-dotenv` & Streamlit Secrets (`st.secrets`) |
| Testing | `pytest` |
| Hosting target | Streamlit Community Cloud |

---

## 4. Architecture Diagram

```mermaid
flowchart LR
    Mic["Browser Microphone"] -->|WebRTC Audio| WebRTC["streamlit-webrtc (audio_capture.py)"]
    WebRTC -->|PyAV Resample: 16kHz Mono s16le 100ms PCM| Queue["Thread-Safe Queue"]
    Queue -->|Async WebSocket Sender| Gemini["Gemini Live API (gemini-3.5-transcribe-live)"]
    Gemini -->|interim_input_transcription & input_transcription| Acc["TranscriptAccumulator (gemini_live.py)"]
    Acc -->|Live Fragment Updates| UI["Streamlit Page A: Speech to Text (app.py)"]
    UI -->|Save / Edit / Search / Delete| DB["database.py (TLS + Parameterized SQL)"]
    DB <-->|Port 4000 / MySQL + TLS| TiDB[("TiDB Cloud Starter")]
    TiDB --> Dash["Streamlit Page B: Transcription Dashboard"]
```

---

## 5. Project Folder Structure

```text
voxscript/
│
├── app.py                 # Streamlit UI (Page A: Speech to Text, Page B: Dashboard)
├── gemini_live.py         # Gemini Live API async WebSocket session & transcript state
├── audio_capture.py       # PyAV audio resampling to 16 kHz mono PCM & 100 ms chunking
├── database.py            # TiDB Cloud Starter TLS connection & parameterized CRUD
├── config.py              # Environment variable & Streamlit Secrets configuration loader
├── requirements.txt       # Python dependencies
├── .env.example           # Template for required environment variables
├── .gitignore             # Excludes .env, secrets, virtual environments, caches
├── README.md              # Project documentation
│
└── tests/
    ├── test_database.py       # Unit tests for config, TLS connection, and mocked CRUD
    └── test_transcription.py  # Unit tests for PCM audio, Gemini Live events, & UI flow
```

---

## 6. Gemini API Key Setup

1. Visit **Google AI Studio**: <https://aistudio.google.com/api-keys>
2. Sign in and click **Create API Key**.
3. Copy the generated key and set it as `GEMINI_API_KEY` in `.env` (for local runs) or Streamlit Secrets (for cloud deployment).
4. Ensure your API key is never committed to Git or exposed in browser-side code. VoxScript connects to Gemini exclusively from server-side Python.

---

## 7. TiDB Cloud Starter Setup

1. Create a free account at **TiDB Cloud**: <https://tidbcloud.com/> (docs: <https://docs.pingcap.com/tidbcloud/>).
2. Create a **TiDB Cloud Starter** cluster (MySQL-compatible free tier):
   - Free quota includes **5 GiB** row-based storage, **5 GiB** columnar storage, and **50 million Request Units (RUs)** per month.
   - Keep the **spending limit at `$0`** so no paid consumption-based billing is ever enabled.
3. Click **Connect** in your cluster dashboard and copy:
   - **Host** (`TIDB_HOST`, e.g., `gateway01.<region>.prod.aws.tidbcloud.com`)
   - **Port** (`TIDB_PORT=4000`)
   - **Username** (`TIDB_USER`) — **important:** TiDB Cloud Starter generates a unique prefix (for example `2abcXYZ.root`). Always use the full prefixed username exactly as shown; never assume `root`.
   - **Password** (`TIDB_PASSWORD`)
4. **Automatic vs. Manual Database Creation**:
   - On startup/first database action, `database.init_database()` runs `CREATE DATABASE IF NOT EXISTS voxscript` and creates the `transcriptions` table automatically if your TiDB user has permission.
   - If your TiDB user lacks `CREATE DATABASE` permission, open the **TiDB Cloud SQL Editor** and run:
     ```sql
     CREATE DATABASE IF NOT EXISTS `voxscript`
       CHARACTER SET utf8mb4
       COLLATE utf8mb4_unicode_ci;
     ```

---

## 8. Database Connection Configuration

TiDB Cloud Starter requires **MySQL protocol over port 4000 with TLS certificate verification**:

- `database.py` calls `mysql.connector.connect()` with `ssl_verify_cert=True`, `ssl_verify_identity=True`, `ssl_ca=...`, and `charset="utf8mb4"`.
- SSL verification is **never disabled**, and VoxScript **never falls back to SQLite** if TiDB fails.
- Leave `TIDB_SSL_CA` blank on macOS or Linux (including Streamlit Community Cloud) to automatically use the OS trust bundle (`/etc/ssl/certs/ca-certificates.crt`, `/etc/ssl/cert.pem`) or `certifi.where()`.
- On Windows or custom environments, download the TiDB Cloud CA root certificate (`ISRG Root X1`) from the **Connect** dialog and set `TIDB_SSL_CA` to its file path.

---

## 9. Environment Variables

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Fill in your credentials:

```env
GEMINI_API_KEY=your_gemini_api_key

TIDB_HOST=your_tidb_host
TIDB_PORT=4000
TIDB_USER=your_prefixed_username
TIDB_PASSWORD=your_tidb_password
TIDB_DATABASE=voxscript
TIDB_SSL_CA=

# Optional WebRTC ICE server settings (for restrictive corporate/NAT networks)
WEBRTC_STUN_URL=stun:stun.l.google.com:19302
WEBRTC_TURN_URL=
WEBRTC_TURN_USERNAME=
WEBRTC_TURN_CREDENTIAL=
```

---

## 10. Local Execution Instructions

1. **Prerequisites**: Python 3.11 or newer installed.
2. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate   # On Windows: .venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure `.env`**:
   ```bash
   cp .env.example .env
   # Edit .env with your GEMINI_API_KEY and TiDB Cloud Starter credentials
   ```
5. **Run automated tests**:
   ```bash
   pytest -v
   ```
6. **Start the Streamlit application**:
   ```bash
   streamlit run app.py
   ```
7. Open `http://localhost:8501` in Chrome, Edge, or Firefox, allow microphone access, and click **Start Recording**.

---

## 11. Database Schema

Database name: `voxscript` (UTF-8 `utf8mb4` for Hindi Devanagari and multilingual text).

Table: `transcriptions`

| Column | Type | Notes |
|---|---|---|
| `id` | `BIGINT AUTO_INCREMENT PRIMARY KEY` | Unique record ID |
| `title` | `VARCHAR(150) NOT NULL` | User-supplied or auto-generated title |
| `transcript` | `LONGTEXT NOT NULL` | Finalized transcription text (no raw audio stored) |
| `language_mode` | `VARCHAR(40) NOT NULL` | Defaults to `Auto (Multilingual)` |
| `duration_seconds` | `FLOAT NOT NULL` | Recording duration in seconds |
| `created_at` | `TIMESTAMP NOT NULL` | Defaults to `CURRENT_TIMESTAMP` |
| `updated_at` | `TIMESTAMP NOT NULL` | Auto-updates via `ON UPDATE CURRENT_TIMESTAMP` |

---

## 12. CRUD Operations Explanation

All SQL logic is isolated inside [`database.py`](database.py) using parameterized queries (`%s`), explicit transactions (`commit()` / `rollback()`), and guaranteed connection cleanup:

- **CREATE (`create_transcription`)**: Saves edited/finalized transcription text, title, detected language label, and duration from Page A to TiDB.
- **READ (`get_all_transcriptions`, `get_transcription_by_id`, `count_transcriptions`)**: Fetches total count, ordered history, single record lookups, and case-insensitive `LIKE` search across titles, transcripts, and language modes.
- **UPDATE (`update_transcription`)**: Updates an existing record's `title` and `transcript` from Page B's inline **Edit → Save Changes** workflow.
- **DELETE (`delete_transcription`)**: Removes a saved record from TiDB after an explicit **Delete → Confirm Delete** confirmation prompt.

---

## 13. Deployment Instructions (Streamlit Community Cloud)

1. Push this repository to GitHub (verify `.env` and `.streamlit/secrets.toml` are ignored by `.gitignore`).
2. Go to **Streamlit Community Cloud**: <https://share.streamlit.io/>
3. Click **New app**, select your repository, branch, and main file `app.py`.
4. Open **Advanced settings → Secrets** and paste your credentials in TOML format:
   ```toml
   GEMINI_API_KEY = "your_gemini_api_key"

   TIDB_HOST = "gateway01.us-east-1.prod.aws.tidbcloud.com"
   TIDB_PORT = 4000
   TIDB_USER = "your_prefixed_username"
   TIDB_PASSWORD = "your_tidb_password"
   TIDB_DATABASE = "voxscript"
   TIDB_SSL_CA = ""

   WEBRTC_STUN_URL = "stun:stun.l.google.com:19302"
   # Optional TURN server if deploying for users behind strict corporate NATs:
   # WEBRTC_TURN_URL = "turn:your-turn-host:3478"
   # WEBRTC_TURN_USERNAME = "your_turn_username"
   # WEBRTC_TURN_CREDENTIAL = "your_turn_password"
   ```
5. Deploy and open the generated `https://...streamlit.app` URL. (Browser microphone capture requires HTTPS, which Streamlit Community Cloud provides automatically.)

### WebRTC STUN / TURN & Restrictive Networks

- VoxScript defaults to Google's public STUN server (`stun:stun.l.google.com:19302`).
- Some corporate firewalls, symmetric NATs, or cloud container sandboxes block peer-to-peer UDP media unless a **TURN relay server** is configured via `WEBRTC_TURN_URL`, `WEBRTC_TURN_USERNAME`, and `WEBRTC_TURN_CREDENTIAL` (for example, using Metered/Twilio/coturn).
- If Streamlit Community Cloud's shared networking blocks WebRTC UDP/ICE media for your users even with TURN configured, you can deploy the exact same app unchanged on a container host with dedicated network/UDP or WebSocket support such as **Render**, **Fly.io**, or **Google Cloud Run**.

---

## 14. Screenshots

> _Add screenshots here after connecting your live `GEMINI_API_KEY` and TiDB Cloud Starter credentials:_
> - `docs/speech-to-text.png` — Page A: Live Recording, Audio Waveform, Interim Preview, and Editable Transcript
> - `docs/dashboard.png` — Page B: Transcription Dashboard with Search, Edit, Delete Confirmation, and TXT Download

---

## 15. Known Limitations & Test Scope

- **Gemini Live 10-Minute Session Limit**: Individual Gemini Live WebSocket sessions are capped at 10 minutes. VoxScript displays a session timer, warns at 9 minutes (and on `go_away` messages), and automatically opens a resumed/new session while preserving all finalized transcript segments.
- **Free-Tier Quotas**: Both Google Gemini API free tier and TiDB Cloud Starter free tier enforce rate and quota limits (50M RUs/month on TiDB). VoxScript surfaces clear error messages if a limit is hit.
- **No Raw Audio Storage**: Only finalized text and metadata are stored in TiDB (`transcriptions.transcript`).
- **Live Cloud Verification**: Automated unit tests in `tests/` verify audio resampling, PCM framing, Gemini Live event processing/reconnection, TiDB CRUD/TLS config, and Streamlit UI rendering using mocked Gemini/TiDB backends. End-to-end live microphone transcription and live TiDB Cloud connectivity must be verified after providing your own `.env` credentials.
