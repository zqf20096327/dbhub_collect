# thunderbase

The open source clients of [thunderbase.io](https://thunderbase.io): one project with Postgres and vectors,
auth, storage, realtime, deploys and workflows, for one flat price with no overage bill.

| Package | What it is | Install |
|---|---|---|
| [`@thunderbase/js`](packages/js) | The JavaScript SDK: auth, data, Realtime and Storage. Typed, no dependencies. | `npm install @thunderbase/js` |
| [`@thunderbase/cli`](packages/cli) | `tb`, the command line tool, and an MCP server with 21 tools for AI coding agents. | `npm install -g @thunderbase/cli` |

The platform itself is a hosted service and is not in this repository.

## Start

```sh
npm install -g @thunderbase/cli
tb login
tb init --name my-app
tb env pull
```

```ts
import { createClient } from "@thunderbase/js";

const tb = createClient({ url: process.env.THUNDERBASE_URL, publicKey: process.env.THUNDERBASE_PUBLIC_KEY });
await tb.auth.signIn({ email, password });
const todos = await tb.from("todos").select("id, title").eq("done", false);
```

## For AI coding agents

`tb mcp` is an MCP server: an agent can create a project, run SQL, set environment values, deploy and read
logs. Sign in once with `tb login`, then add it to your agent.

Claude Code:

```sh
claude mcp add thunderbase -- tb mcp
```

Cursor and others (`mcp.json`):

```json
{ "mcpServers": { "thunderbase": { "command": "tb", "args": ["mcp"] } } }
```

Docs as plain text for agents: https://thunderbase.io/llms.txt

## Docs

https://thunderbase.io/docs

## Work on it

```sh
npm install
npm test
npm run build
```

Node.js 20 or later. See [CONTRIBUTING.md](CONTRIBUTING.md). Security reports: [SECURITY.md](SECURITY.md).

## License

MIT, Zesxai LLC.
