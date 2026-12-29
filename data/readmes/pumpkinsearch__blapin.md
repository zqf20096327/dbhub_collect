# <img src="frontend/public/blapin.png" width="38" alt=""> blapin — The AI agent and database that manages memory for your agents

![Blapin connects agents and people with documents, files, memories and skills](docs/blapin-memory-agent.png)

Blapin gives your AI agents a shared place to remember decisions and find the context behind them. When one agent records an update, Blapin asks for missing details, files it and makes it available to other agents with access.

[Website](https://blapin.com) · [Quick start](#quick-start) · [Documentation](docs/guide.md)

## Key capabilities

- **Index memories and deliver relevant context.** Blapin’s AI agent indexes memories so they can be found later and selects the context each connected agent needs for its task, within its access permissions. Connect your agents through MCP.
- **Organize knowledge as it arrives.** Classify updates, ask follow-up questions and flag conflicting information for review.
- **Find answers with sources.** Search by keyword or meaning, ask questions about documents and follow citations to the original records.
- **Keep decisions, files and skills together.** Explore related memories in the graph and review proposed moves before applying them.
- **Self-host with your choice of models.** Run Ollama locally or connect a supported provider.

## How does it work?

1. **Connect your AI provider.** Add your LLM API key so Blapin’s built-in agent can analyze incoming memories and answer questions.
2. **Connect your agents.** Use MCP to connect Grokbot, Dots, Duets, Hermes Nous Agent or any other MCP-compatible agent.
3. **Send memories, skills and files to Blapin.** Its built-in agent analyzes incoming memories, asks follow-up questions when context is missing and helps classify, file and index them. Blapin also stores reusable skills and extracts searchable text from supported files.
4. **Manage knowledge from the dashboard.** Ask Blapin’s agent to find content or propose memory moves for your approval. Use Explorer to edit memories, skills and files.
5. **Set access for each agent.** Configure what each agent can read or change within its authorized scope.
6. **Explore and edit relationships.** Use Explorer and Graph to inspect related memories and manage the links between them.

## Quick start

> Before deploying, read the [legal and deployment notices](LEGAL.md) and the [Community License](LICENSE.md). Keep the dashboard private until you create the first administrator.

Choose an installation mode and run the command from the repository root with Docker Compose v2. All modes use the same `docker-compose.yml`.

| Mode | What's included | How to start |
| --- | --- | --- |
| **Standard** | Blapin and PostgreSQL with pgvector. Connect a supported AI provider or skip AI setup. | `docker compose up -d --build` |
| **With local Ollama** | Standard installation plus Ollama for local AI models. | `docker compose --profile ollama up -d --build` |
| **With external PostgreSQL** | Blapin uses your existing PostgreSQL server with pgvector. | [Configure the database](docs/installation.md#external-postgresql), then run `docker compose up -d --build`. You can also enable the Ollama profile. |

Open [localhost:8787](http://localhost:8787) and create your administrator account. If you enabled Ollama, select **Ollama (Local)** during setup.

On **Coolify**, deploy the default `/docker-compose.yml` and route your HTTPS domain to the `app` service on port 8000. For local Ollama, set `COMPOSE_PROFILES=ollama`. [Coolify setup](docs/guide.md#coolify)

## Resources

- [Connect your first agent](docs/guide.md#connect-an-agent)
- [Advanced installation and upgrades](docs/installation.md)
- [Development and tests](docs/guide.md#development-and-tests)
- [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [License](LICENSE.md)
