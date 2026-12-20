<p align="center">
  <img src="packages/web/public/banner.svg" alt="WhatsApp Channel Observer — Single-core read-only observer for WhatsApp Channels & Groups" width="100%" />
</p>

# WhatsApp Channel Observer

A single-core, zero-redundancy **WhatsApp Channel & Group Observer** with SQLite WAL deduplication, local media downloading (tracked by `Downloaded Media ID`), selectable columns, and an N-to-N **Channels × Destinations** routing matrix.

One codebase powers **all three deployment modes**:

---

## 1. GitHub Pages (Static Browser Tab)

- **Zero separate build or duplicated UI:** [.github/workflows/pages.yml](.github/workflows/pages.yml) publishes `packages/web/public/` directly to GitHub Pages.
- **Browser Tab Mode (No Server Needed):** Keep the tab open (with built-in **Keep Tab Awake** Wake Lock), store posts and binary file attachments permanently in **Web Permanent Storage (IndexedDB Vault + `navigator.storage.persist()`)**, manage your N-to-N table and column selection, link local `.xlsx`/`.csv`/`.txt`/`.md`/`.jsonl` files via the File System Access API (or download anytime), and write directly to Google Sheets with a browser OAuth token.
- **Connect to Live WhatsApp:** Because browsers cannot open WhatsApp Web's native WebSocket directly (`Origin` header restrictions), open the **Connection Mode** bar at the top of the GitHub Pages tab and enter your **Desktop Tray** (`http://localhost:3000`) or **Cloud** URL + password to control a real WhatsApp QR session from the same UI.

---

## 2. Desktop Background Service + System Tray Icon

Download and run locally in the background with a system tray manager in your taskbar icon bar:

- **Windows (Zero Console Window):**
  ```powershell
  npm install
  npm run build
  ```
  Then double-click **`scripts\Start-Observer-Tray.vbs`** (or run `npm run tray`).
- **Tray Icon Controls:**
  - Live tooltip & status (`baileys (CONNECTED) | 12 posts`) + desktop balloon alerts on `401_LOGGED_OUT`
  - **Open Manager (Browser)** (`http://localhost:3000`)
  - **Open Exports Folder** (`data/exports/`)
  - **Start on Windows Login** toggle (`HKCU\...\Run`)
  - **Restart Engine** / **Quit Background Service**

---

## 3. 1-Click Cloud Deployment (Always-On Web App)

Deploy the exact same backend (`@wa-observer/web`) and `Dockerfile` with persistent storage, `/healthz` healthchecks, CORS, `ADMIN_PASSWORD` login protection, and one-click `.xlsx`/`.jsonl` export downloads:

- **Render:** Connect repo with [render.yaml](render.yaml) (includes 1GB persistent disk at `/app/data` and auto-generated `ADMIN_PASSWORD`).
- **Fly.io:** Run `fly launch` using [fly.toml](fly.toml) (configured with `auto_stop_machines = "off"` and `/app/data` volume).
- **Railway:** Deploy directly with [railway.json](railway.json) + `Dockerfile` (mount a volume at `/app/data` and set `ADMIN_PASSWORD`).
- **Docker Compose (Self-Hosted):**
  ```bash
  ADMIN_PASSWORD=choose-a-strong-password docker compose up -d --build
  # Or with WAHA sidecar:
  DRIVER=waha ADMIN_PASSWORD=choose-a-strong-password docker compose --profile waha up -d --build
  ```

---

## Versatile File Attachments & Output Formats

- **Every Attachment Kind Preserved:** `MediaManager` and the Browser Vault classify and preserve `.xlsx`, `.xls`, `.csv`, `.txt`, `.md`, `.json`, `.pdf`, `.docx`, `.pptx`, `.zip`, images, video, and audio with their real file extensions, MIME types, byte sizes, and `Downloaded Media ID` (`MED-...`).
- **Output Sinks:** Local Excel (`.xlsx`), CSV (`.csv` with selectable columns), Text / Markdown Logs (`.txt` / `.md` with optional attachment-kind filtering), JSONL (`.jsonl`), Web Permanent Storage (IndexedDB Vault), Google Sheets, Google Docs, and Webhooks.

---

## Full group history (re-link once)

WhatsApp gives a linked device only the history the phone sends at link time. The current link presents
itself as a web client (Mac OS, Chrome), so the phone sent a short recent sync and no older group messages,
and it answers on-demand history requests from its local copy only. Channels are kept on WhatsApp's servers
for about 30 days; older channel posts and older group messages exist only on the phone.

To get everything the phone holds, link once more as the desktop app (Mac OS, Desktop) with full history
sync. Stop the observer and start it with `FULL_HISTORY_BROWSER=1`, then in the observer page click
**Reset Session** and scan the new QR code (phone: Settings, Linked devices, Link a device). Keep the phone
online and unlocked until the history sync finishes (the log shows `History sync received (syncType=FULL ...`).
The identity is saved with the new credentials (`observer-browser.json` in the device auth folder under `data/auth/baileys`), so later restarts keep it;
the flag never changes an existing link (switching identity on an existing link is refused with 428).

Tested 2026-11-29: WhatsApp refused the Desktop identity with 428 even on a fresh pairing (the observer then
records `observer-browser.desktop-refused.json` and links as Mac OS Chrome). The fresh Chrome link with
`syncFullHistory` sent a RECENT sync (236 chats, 988 messages), an empty FULL sync, and only system events for
groups, so a re-link does not bring older group posts on this account.

## Safety & Read-Only Guarantee

All WhatsApp drivers (`BaileysDriver`, `WahaDriver`, `AndroidWebhookDriver`) operate in **strict read-only mode**—zero outbound WhatsApp `sendMessage` calls, `markOnlineOnConnect: false`, persistent auth volumes, and automatic `401_LOGGED_OUT` alerting via `SessionWatchdog`.
