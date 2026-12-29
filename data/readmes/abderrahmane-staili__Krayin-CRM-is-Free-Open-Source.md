
<p align="center">
  <img src="Docs/images/bg.png" alt="Northstar CRM AI Automation" width="500" />
</p>


<p align="center">
  <img src="https://img.shields.io/badge/React-2026-61DAFB?style=for-the-badge&logo=react&logoColor=black" />
  <img src="https://img.shields.io/badge/TypeScript-Frontend-3178C6?style=for-the-badge&logo=typescript&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-Backend-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/n8n-Automation-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" />
</p>

# Northstar CRM – AI-Powered CRM & Automation Platform

<p align="center">
  **A modern CRM platform designed to integrate AI Agents, intelligent customer support, and workflow automation.**
</p>

---

## Overview

Northstar CRM is an AI-focused Customer Relationship Management platform designed to centralize customer data, manage sales activities, and provide a foundation for intelligent automation.

The project is built with the goal of integrating **n8n workflows, AI Agents, LLMs, and backend APIs** to automate customer interactions and reduce repetitive manual tasks.

The long-term vision is to transform a traditional CRM into an intelligent system capable of handling customer conversations, managing leads, automating follow-ups, and assisting sales and support teams.

## Features

### CRM Management
- Dashboard with business metrics and analytics.
- Lead management and tracking.
- Contact management.
- Company management.
- Deal and sales pipeline management.
- Task and activity management.
- Conversation management.
- Reports and analytics.
- User profile and settings.

### Dashboard & Analytics
- Sales performance visualization.
- Lead source distribution.
- Sales pipeline tracking.
- Revenue and deal statistics.
- Interactive charts and metrics.

### Conversations
- Centralized customer conversations.
- Conversation search and filtering.
- Read/unread message management.
- Customer contact information.
- Messaging interface designed for future AI integration.

### AI & Automation – Project Vision

The platform is designed to support future AI-powered capabilities:

- AI Agents for automated customer support.
- Automatic replies to customer messages.
- Intelligent lead qualification.
- Automated customer follow-ups.
- AI-powered email assistance.
- CRM workflow automation using n8n.
- LLM integrations for natural language understanding.
- RAG-based customer support using business knowledge.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| React | Frontend development |
| TypeScript | Type-safe frontend development |
| Vite | Frontend tooling and build |
| FastAPI | Backend API |
| Python | Backend and AI development |
| n8n | Workflow automation |
| LLMs | AI-powered customer interactions |
| PostgreSQL | Planned database integration |

## Project Architecture

```text
                 Customer Channels
                         |
          +--------------+--------------+
          |              |              |
        Email         Website        Telegram
          |              |              |
          +--------------+--------------+
                         |
                    n8n Workflows
                         |
                  AI Agent System
                         |
          +--------------+--------------+
          |              |              |
       Support         Sales          Email
        Agent          Agent          Agent
          |              |              |
          +--------------+--------------+
                         |
                    FastAPI Backend
                         |
                     Northstar CRM
                         |
                  Database Layer
```

*Note: This represents the planned AI automation architecture, not a claim that every integration is already implemented.*

## Project Structure

```text
northstar-crm/
│
├── frontend/
│   └── furst crm automation project/
│       ├── src/
│       ├── public/
│       ├── package.json
│       └── vite.config.ts
│
├── backend/
│   └── app/
│       ├── main.py
│       ├── store.py
│       ├── routers/
│       └── schemas/
│
└── README.md
```

## Getting Started

### Prerequisites

- Node.js
- Python 3.11+
- Git

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-powered-crm
```

### 2. Run the Frontend

```bash
cd "Krayin-CRM-is-Free-Open-Source"
npm install
npm run dev
```

Frontend:

```text
http://localhost:5173
```

### 3. Run the Backend

Open another terminal:

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install fastapi uvicorn
```

Start the API:

```bash
uvicorn app.main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

*Install any additional dependencies required by the project before running it.*

---

## AI Automation Roadmap

The next development phase focuses on connecting Northstar CRM to an intelligent automation ecosystem.

| Component | Objective |
|---|---|
| n8n | Automate CRM workflows |
| AI Support Agent | Respond to customer questions |
| AI Sales Agent | Qualify and manage leads |
| FastAPI | Connect AI agents with CRM data |
| LLM Integration | Understand and generate responses |
| RAG | Retrieve answers from business knowledge |
| PostgreSQL | Store and manage CRM data |

### Planned Automation Workflow

1. A customer sends a message through an integrated communication channel.
2. n8n receives and processes the incoming message.
3. The AI Agent analyzes the customer's request.
4. The Agent retrieves relevant information when needed.
5. The Agent generates an appropriate response.
6. FastAPI connects the automation system with Northstar CRM.
7. The conversation and customer information are updated in the CRM.

---

## Project Goals

- Build an intelligent CRM platform.
- Integrate AI Agents into customer communication.
- Automate repetitive sales and support operations.
- Connect external services through APIs.
- Develop scalable AI automation workflows.
- Create a centralized environment for customer relationship management.

## Current Development Status

Northstar CRM is under active development.

The CRM frontend and FastAPI backend have been developed as the foundation for the upcoming AI automation and agent integration phase.

Some advanced integrations described above are planned features and are not necessarily implemented yet.

## Author

**Abderrahmane Staili**

AI Automation & AI Agent Developer

Morocco

- GitHub: [@abderrahmane-staili](https://github.com/abderrahmane-staili)

---

<p align="center">
  **Northstar CRM**
  <br/>
  Building the foundation for intelligent customer relationship management.
</p>
