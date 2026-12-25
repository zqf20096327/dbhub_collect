<img src=".github/banner.jpg" alt="NeruTalk Backend, a FastAPI chat server, as WebSocket events crossing between client and server" width="100%">

# NeruTalk Backend

The server for a chat app, in FastAPI and PostgreSQL: accounts, one-to-one and group chats, files, stickers and GIFs, call signalling, push and live location. The Flutter app is [nerutalk](https://github.com/nerufuyo/nerutalk).

> **Not production ready.** Some routes still use a placeholder login check. Finish the auth in `app/api/v1` before you put it online.

Open `/ws?token=<jwt>` and this is the conversation:

```
server  connection_established
client  join_chat          { chat_id }
server  chat_joined
client  typing_indicator
server  new_message        when someone else writes
client  message_read
client  ping
server  pong
```

## Everything else on the socket

- Messages themselves go in over HTTP, `POST /chats/{chat_id}/messages`. The socket tells everyone else
- You can also send `leave_chat`, `location_update`, `call_initiated`, `call_answered`, `call_declined` and `call_ended`
- You can also get `message_updated`, `message_deleted`, `incoming_call` and more. The full list is in `app/websocket/websocket_handler.py`

## Everything over HTTP

All under `/api/v1`, with interactive docs at `/docs` and `/redoc`.

| Path | What it does |
|---|---|
| `/auth` | register, login, refresh, logout, change password, verify email, own profile |
| `/chats` | chats, roles, participants, messages, mark as read |
| `/files` | upload, upload-multiple, upload-avatar, delete, validate. Goes to S3 or local disk, with thumbnails |
| `/media` | sticker packs, sticker search, GIFs from Giphy and Tenor, send |
| `/video-calls` | initiate, token (Agora), answer, end, participants, history, statistics |
| `/notifications` | device tokens, send, broadcast, stats (Firebase) |
| `/languages`, `/language/current` | replies come in English, Indonesian, Japanese, Korean or Chinese, picked from `Accept-Language` or `X-Language` |
| `/update`, `/current`, `/history`, `/nearby`, `/shares`, `/geofences` | location. These have no `/location` prefix |

## Starting the server

Python 3.11 and PostgreSQL 15.

```bash
cp .env.example .env
pip install -r requirements.txt
alembic upgrade head
python main.py
```

With Docker, keep the `.env` and run `docker compose up -d`, then `docker compose exec app alembic upgrade head`. Health check at `/health`.

| For | Variables |
|---|---|
| Required | `DATABASE_URL`, `SECRET_KEY`, `JWT_SECRET_KEY` |
| S3 | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_S3_BUCKET`, `AWS_REGION` |
| Push | `FCM_SERVER_KEY`, `FCM_PROJECT_ID` |
| Calls | `AGORA_APP_ID`, `AGORA_APP_CERTIFICATE` |
| GIFs | `GIPHY_API_KEY`, `TENOR_API_KEY` |

## Still open

- Local uploads return an `/uploads/...` link, but nothing serves that folder
- Push uses the old FCM server-key API
- CORS allows every origin
- Redis and Celery are in the requirements, but the code doesn't use them
- No tests
- The NeruTalk app does not log in or chat through it yet

This project is proprietary and confidential.
