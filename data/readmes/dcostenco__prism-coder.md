# Prism Coder

**Give your AI agent memory that lasts — and see the cloud tokens it never had to spend.** Persistent sessions, knowledge graphs, local tool-routing, and an auditable savings meter. Memory is fully local and free.

> **Current release: v20.24.2 — saved means saved, and your provider settings work again**
> When two windows wrote to the memory on your computer at the same moment, entries could be called saved and be
> missing later. That is repaired. The default models for your own Claude, OpenAI or Gemini key are current again, and
> the dashboard saves your provider settings. A Factory job now follows only the computer that started it: finish or
> stop running jobs before you update, then restart your agents.
> [What's new](#whats-new-in-v20242)

[![npm](https://img.shields.io/npm/v/prism-mcp-server?color=cb0000&label=npm)](https://www.npmjs.com/package/prism-mcp-server)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-listed-00ADD8)](https://github.com/modelcontextprotocol/servers)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Models on HuggingFace](https://img.shields.io/badge/🤗-prism--coder-yellow)](https://huggingface.co/dcostenco)

![Prism dashboard Test panel: an image test on Ollama passed, with the reference (a solid red square) shown next to the model's own answer](docs/screenshots/local-ai-ollama-test-image.png)

*A real run of the dashboard's own test on a local Ollama vision model, in the
v20.23.0 dashboard. The model name is replaced by a placeholder; everything else
is as captured. A passing test proves the model ran on your machine, not that its
answer is accurate.*

## Why developers use Prism

- **One memory for every agent you use.** Claude Code, Claude Desktop, Cursor,
  Gemini CLI and Codex share the same project memory: handoffs, a session ledger,
  a knowledge graph and search. `prism connect` sets them all up in one command.
- **Your own machine does the work first.** Prism picks a local Ollama or oMLX
  model from what is installed, your free memory and the request's context, and
  uses the cloud only when your plan and your settings allow it.
- **You can see what it saved.** `prism savings` shows how many tokens local
  models served instead of your cloud model: counted, not estimated in dollars.
- **Bring your own model (new in v20.23.0).** Choose an Ollama model and Prism
  runs it with its own context, for code, chat and images; on a plan with the
  top size class, at any size.
- **Checked before it answers.** Local requests run under the safety policy
  Synalux serves, applied on your device. A request it holds back goes to your
  plan's cloud only when your plan and settings allow it; otherwise it is refused
  or handed back to your agent. Image requests stay on your device. When Prism
  cannot decide, it hands the request back instead of guessing.
- **Skills arrive when they help.** Skills load from what your prompt is about,
  on the first turn and mid-session; in Claude Code, protected rules come back
  after the agent compacts its context.
- **Free on your machine.** Memory, the dashboard and direct use of local models
  need no account and no API key; managed local inference needs a free Synalux
  sign-in once.

## Try it in two minutes

```bash
npm install -g prism-mcp-server
prism connect      # sets up every agent host it finds
prism dashboard    # opens the dashboard in your browser
```

Then, in the dashboard:

1. **Account** → sign in to Synalux (free). Prism downloads its safety policy
   once and keeps it, so later requests also work offline.
2. **Account & Settings → Local AI → Models** → choose your Ollama model for
   coder and reviewer, then **Save coding preference**.
3. **3. Test** → Backend **Ollama**, Purpose **Coder** → **Test saved model**.

![Dashboard Ollama models box: the same 35B Ollama model saved for coder and reviewer, stored at 32.6 GiB, with a host RAM estimate of 19.1 GiB](docs/screenshots

[...截断...]

/local-ai-ollama-models.png)

![Dashboard Test panel: a coder test on Ollama passed and the model replied LOCAL_READY](docs/screenshots/local-ai-ollama-test-coder.png)

## How Prism compares

Prism is an MCP server: it adds memory, local model routing and skills to the
agents you already use (Claude Code, Codex, Cursor and others), so several of
the products below are hosts Prism works inside, not only alternatives.

| Product | Memory across sessions | Model routing | Skills or rules injection | Runs locally | MCP | Free / paid from |
|---|---|---|---|---|---|---|
| **Prism Coder** | Yes, shared by every connected agent | Automatic: local model by installed models, free RAM and context; cloud only if your plan and settings allow | Yes: by prompt, mid-session, and after compaction (Claude Code and Codex) | Yes; memory needs no account, local inference a free sign-in once | Yes | Free locally · Pro $9.99/mo · Team $14.99/mo for 2 seats |
| [GitHub Copilot](https://docs.github.com/en/copilot/get-started/plans) | Yes, paid plans | Automatic, among cloud models | Yes (agent skills) | — | Yes | Free tier · Pro $10/mo |
| [Kilo Code](https://kilo.ai/pricing) | Yes, opt-in per project | Automatic, among cloud models | Yes (marketplace) | Partly | Yes | Free, usage billed · Teams $15/user |
| [Claude Code](https://claude.com/pricing) | Yes (CLAUDE.md, auto memory) | You choose the model; fallback models | Yes (skills) | Partly | Yes | From Claude Pro $20/mo |
| [Letta Code](https://www.letta.com/pricing) | Yes (git-tracked memory) | You choose the model | Yes | Yes | Partly | Free · Pro $20/mo |
| [ByteRover CLI](https://github.com/campfirein/byterover-cli) | Yes (context tree) | You switch between providers | Yes | Yes | Yes | See project |
| [claude-mem](https://github.com/thedotmack/claude-mem) | Yes | — | Yes (session-start index) | Yes | Yes | Free · cloud sync $12/mo |
| [Mem0](https://mem0.ai/pricing) | Yes (memory API) | — | Partly | Partly (self-host) | Yes | Free tier · custom |
| [Supermemory](https://supermemory.ai/pricing/) | Yes (memory API) | — | Partly | Partly | Yes | $5 free credits/mo · Pro $19 |
| [Zep](https://www.getzep.com/pricing/) | Yes (knowledge graph) | — | Partly (Agent Skills) | Partly (Graphiti self-hosted) | Yes | 10,000 free credits/mo · Flex $125 |
| [Pieces](https://pieces.app/pricing) | Yes, on device | You choose per question | — | Partly | Yes | 7-day trial · Pro $18.99 |
| [MemPalace](https://github.com/MemPalace/mempalace) | Yes | — | Partly | Yes | Yes | Free (MIT) |

Checked on 2026-12-18 against each product's own documentation and pricing page.
"—" means we did not find the feature in those sources, not that the product
lacks it. Plans change often; follow the links for current terms. Prism uses
[Ollama](https://ollama.com) and oMLX to run local models; it does not replace them.

Prism Coder is an [MCP server](https://modelcontextprotocol.io) that gives Claude, Cursor, and other AI tools long-term memory that survives across sessions. It works with open-weight `prism-coder` models for fast local tool-routing. And it keeps score: every call served locally is metered, so `prism savings` shows the token volume that never reached your cloud model — [measured honestly, in tokens](#local_savings--what-local-serving-actually-displaced).

**Memory, the dashboard and direct use of local models need no account and no API keys, and work offline.**  
Managed local inference (`prism_infer`) also needs the safety and decision policy that Synalux serves: Prism downloads it after you sign in to Synalux in the Prism dashboard (`prism dashboard`, Account), verifies it and keeps it on disk, so later calls also work offline. See [Local inference and the Synalux policy](#local-inference-and-the-synalux-policy).  
Cloud sync, cloud answers and team features come with a Synalux account that includes them, through the [Synalux portal](https://synalux.ai).

---

## What Prism gives you

- **Session memory that survi