# TeraLeads AI Appointment Chatbot

> A three-service, LLM-powered chatbot that books appointments through natural conversation.

![Next.js](https://img.shields.io/badge/Next.js-14-000000?logo=nextdotjs&logoColor=white)
![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![Express](https://img.shields.io/badge/Express-000000?logo=express&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?logo=nodedotjs&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?logo=tailwindcss&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)

## Overview

TeraLeads is a multi-service appointment-booking system. Users sign in through a Next.js frontend and chat with an AI assistant that guides them through scheduling an appointment, rather than filling in a form.

The Express backend owns authentication, appointments, and rate limiting, and forwards chat messages to a Python FastAPI service. That service uses LangChain with a swappable OpenAI or Anthropic provider, a guided booking flow, and per-session memory. The three services are cleanly separated, each has its own tests, and Docker Compose orchestrates the whole stack.

## Features

**Conversational booking**
- **Guided appointment flow:** the AI service runs a structured booking flow on top of an LLM and tracks conversation state per session.
- **Per-session memory:** conversation history and state are managed independently for each chat session.
- **Swappable LLM provider:** a LangChain abstraction selects OpenAI or Anthropic through the `LLM_PROVIDER` variable.

**Authentication and security**
- **JWT authentication:** signup and login with bcrypt password hashing, token issuance, and auth middleware. The frontend has login/signup forms and protected routes.
- **Hardened API:** rate limiting, request validation, centralized error handling, and request logging.

**Appointments and data**
- **Appointment REST API:** create, list, fetch, update, and cancel appointments, plus an availability lookup, backed by PostgreSQL models and services.
- **Schema and migrations:** SQL schema, indexes, seed data, and a node-pg-migrate migration.
- **Service-to-service integration:** the backend relays chat messages to the AI service, which calls back through a backend client to create real appointments.

**Frontend**
- **Chat UI:** a Next.js interface with message list, input, appointment confirmation card, and Redux Toolkit slices.
- **Initial WebSocket support:** a frontend WebSocket utility exists, but the backend has no WebSocket server yet, so chat currently runs over REST.

**Developer experience**
- **API docs:** Swagger UI on the Express backend and FastAPI's auto-generated docs.
- **Multi-layer tests:** Jest/Supertest (backend), Jest/Testing Library and Playwright (frontend), and pytest (AI service).
- **Dockerized:** per-service Dockerfiles and a Compose file with Postgres, health checks, and a shared network.

## Architecture

The system is a set of microservices behind Docker Compose. The Next.js frontend talks only to the Express backend over REST with JWT auth. The backend owns users, appointments, and chat sessions in PostgreSQL, and delegates conversation handling to the FastAPI service.

```mermaid
flowchart LR
    n_user(["User"])
    subgraph sg1["Client"]
        n_frontend["Next.js Frontend"]
    end
    subgraph sg2["Backend"]
        n_backend["Express Backend API"]
        n_ai["FastAPI AI Service"]
    end
    subgraph sg3["Data"]
        n_postgres[("PostgreSQL")]
        n_filestore[("AI service file storage (appointments, logs)")]
    end
    subgraph sg5["External services"]
        n_llm{{"OpenAI / Anthropic LLM"}}
    end
    n_user -->|chats and signs in| n_frontend
    n_frontend -->|REST + JWT| n_backend
    n_backend -->|users, appointments, sessions| n_postgres
    n_backend -->|forwards chat messages| n_ai
    n_ai -->|LangChain prompts| n_llm
    n_ai -->|creates appointments via backend| n_backend
    n_ai -->|appointment and log records| n_filestore
```

**How it works**

1. The user signs in and chats in the Next.js app, which calls the Express API with a JWT.
2. The backend validates the token, applies rate limits, and forwards the chat message to the FastAPI service.
3. The AI service loads the session's state and memory, runs the guided appointment flow, and prompts the configured LLM through LangChain.
4. When the booking details are complete, the AI service calls back into the backend to create the appointment in PostgreSQL. It also keeps local appointment and log records in its own data directory.
5. The reply returns through the backend to the UI, which can render an appointment confirmation card.

## Tech Stack

| Layer | Technology |
| --- | --- |
| Frontend | Next.js 14, React 18, TypeScript, Redux Toolkit, Tailwind CSS, Axios |
| Backend | Node.js, Express, JWT, bcryptjs, Swagger (swagger-jsdoc, swagger-ui-express) |
| Database | PostgreSQL, node-pg-migrate |
| AI service | Python, FastAPI, LangChain, Pydantic |
| LLM providers | OpenAI, Anthropic |
| Testing | Jest, Supertest, Testing Library, Playwright, pytest |
| Infrastructure | Docker, Docker Compose |
| Tooling | ESLint, Prettier, Pylint |

## Project Structure

```
TeraLeads/
├── docker-compose.yml
├── .env.example
├── chatbot-frontend/        # Next.js app
│   ├── src/components/      # Auth, Chat
│   ├── src/state/slices/    # Redux slices
│   ├── src/utils/
│   └── e2e/                 # Playwright tests
├── chatbot-backend/         # Express API
│   └── src/
│       ├── routes/          # auth, chatbot, appointments
│       ├── services/
│       ├── middlewares/
│       ├── models/
│       ├── database/        # schema, indexes, migrations
│       └── __tests__/
└── chatbot-ai/              # FastAPI service
    ├── src/
    │   ├── main.py
    │   ├── flows/           # appointment_flow.py
    │   ├── conversation/    # state_manager.py, memory.py
    │   ├── llm/             # provider.py, chain.py
    │   └── services/        # backend_client.py
    └── tests/
```

## Getting Started

### Prerequisites

- Docker and Docker Compose (or Node.js 18+, Python 3.11+, and PostgreSQL 14+ for manual setup)
- An OpenAI or Anthropic API key

### Installation

```bash
git clone https://github.com/zain-mirza-1060/ai-appointment-booking-assistant.git
cd ai-appointment-booking-assistant/TeraLeads
cp .env.example .env
```

Edit `.env` to set `JWT_SECRET` and your LLM API key.

### Environment Variables

| Variable | Description | Required |
| --- | --- | --- |
| `JWT_SECRET` | JWT signing secret, at least 32 characters | Yes |
| `OPENAI_API_KEY` | OpenAI API key | Yes |
| `LLM_PROVIDER` | `openai` or `anthropic` | No |
| `OPENAI_MODEL` | OpenAI model name | No |
| `ANTHROPIC_API_KEY` | Anthropic API key when using `anthropic` | No |
| `ANTHROPIC_MODEL` | Anthropic model name | No |
| `DB_HOST` | PostgreSQL host | Yes |
| `DB_PORT` | PostgreSQL port | No |
| `DB_NAME` | PostgreSQL database name | Yes |
| `DB_USER` | PostgreSQL user | Yes |
| `DB_PASSWORD` | PostgreSQL password | Yes |
| `DATABASE_URL` | Optional full Postgres connection string | No |
| `NODE_ENV` | Node environment | No |
| `PORT` | Service port | No |
| `HOST` | Bind host for the AI service | No |
| `CORS_ORIGIN` | Allowed origin for backend CORS | No |
| `CORS_ORIGINS` | Comma-separated allowed origins for the AI service | No |
| `AI_SERVICE_URL` | URL of the AI service used by the backend | No |
| `BACKEND_API_URL` | Backend URL used by the AI service | No |
| `BACKEND_TIMEOUT` | Timeout for AI service calls to the backend | No |
| `NEXT_PUBLIC_API_URL` | Backend URL for the frontend | Yes |
| `NEXT_PUBLIC_WS_URL` | WebSocket URL for the frontend | No |
| `SWAGGER_ENABLED` | Toggle Swagger docs | No |
| `LOG_LEVEL` | Logging level | No |
| `LOG_DIR` | Log directory | No |
| `DATA_DIR` | AI service data directory | No |
| `ENVIRONMENT` | AI service environment name | No |

### Running locally

```bash
docker-compose up -d --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:3001
- AI service docs: http://localhost:8000/docs

For manual setup, create the `chatbot_db` database and run `src/database/schema.sql` and `indexing.sql` (or `npm run migrate:up` in the backend). Run the AI service with:

```bash
cd chatbot-ai && pip install -r requirements.txt && python src/main.py
```

### Running tests

```bash
cd TeraLeads/chatbot-backend && npm test
cd TeraLeads/chatbot-frontend && npm test
cd TeraLeads/chatbot-frontend && npm run test:e2e
cd TeraLeads/chatbot-ai && pytest
```

### Building / Deployment

```bash
cd TeraLeads/chatbot-frontend && npm run build
cd TeraLeads && docker-compose build
```

## Usage

Open http://localhost:3000, sign up, and start chatting to book an appointment.

The backend exposes its REST API under `/api`:

| Route | Purpose |
| --- | --- |
| `POST /api/auth/signup`, `POST /api/auth/login` | Register and authenticate |
| `POST /api/chatbot/token`, `POST /api/chatbot/message` | Chat session token and message relay to the AI service |
| `GET/POST /api/appointments` | List and create appointments (JWT required) |
| `GET /api/appointments/availability` | Availability lookup |
| `GET/PUT/DELETE /api/appointments/:id` | Fetch, update, cancel |

Interactive docs are served at `http://localhost:3001/api-docs` when Swagger is enabled. The AI service exposes `GET /health` and `POST /chat`, with docs at `http://localhost:8000/docs`.

## Roadmap

- [ ] Backend WebSocket server to complete real-time chat end to end

## License

Released under the MIT License, see [LICENSE](LICENSE).
