<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/datadam-dark.svg">
  <img src="assets/datadam.svg" alt="DataDam" width="260">
</picture>

# DataDam MCP by DBeaver

[DataDam](https://datadam.com) is a companion to DBeaver that connects AI tools to local and remote databases. A single Model Context Protocol (MCP) configuration supports multiple database types. Users choose which database connections and data to share with their AI tools.

## DBeaver integration

[Link DBeaver Desktop to DataDam](https://docs.datadam.com/Dams/) to use your existing database connections with AI assistants.
You need DBeaver [Community](https://dbeaver.io) or [Professional](https://dbeaver.com) 26.3.1 or newer.

You choose which DBeaver connections to share. On those connections, your AI assistant can:

- Explore database schemas, tables, and columns.
- Run SQL queries through DBeaver.

## Connect a client

Enable MCP in DataDam and bring a Dam online with the database connections you want to use.
Choose a client, review the server address, and sign in to DataDam when prompted.

[Add to Claude](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=DataDam&connectorUrl=https%3A%2F%2Fmcp.datadam.com%2Fmcp) ·
[Install in Cursor](https://cursor.com/en/install-mcp?name=DataDam&config=eyJ1cmwiOiJodHRwczovL21jcC5kYXRhZGFtLmNvbS9tY3AifQ%3D%3D) ·
[Install in VS Code](https://insiders.vscode.dev/redirect/mcp/install?name=DataDam&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.datadam.com%2Fmcp%22%7D)

**ChatGPT:** Open [Plugins](https://chatgpt.com/plugins), select **+** → **Add custom MCP server**, and enter `DataDam` as the name.
Paste the URL below, choose OAuth, and select **Create as a plugin**. Install the plugin and select it with `@` in a new chat.

**Google Gemini:** Open [Connected Apps](https://gemini.google.com/apps) on your computer. Under **Custom apps**, paste the URL below, select **Next**, and follow the sign-in prompts.
If you don't see **Custom apps**, check [Google's availability requirements](https://support.google.com/gemini/answer/17209137).

**Gemini CLI:** [Install the DataDam extension](docs/clients.md#gemini-cli) with one command.

### Server URL

```text
https://mcp.datadam.com/mcp
```

Use Streamable HTTP with OAuth. This URL lets you choose among the Dams available to your account.
To connect to just one Dam, copy its **MCP server URL** from DataDam and use it in [manual setup](docs/clients.md).

## Try it

Start with “List my online Dams.” Then choose a Dam and ask:

- “Which database connections are available on this Dam?”
- “Show me the tables in the sales schema.”
- “Draft a query for monthly revenue and explain it before running it.”

[Client setup and CLI commands](docs/clients.md) · [Troubleshooting](docs/troubleshooting.md)
