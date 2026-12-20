# Warden — Open-Source AI & LLM Security Gateway

> **A Gatehouse for Your AI. Every Prompt, Inspected.**

**Warden** is an open-source, OpenAI-compatible security gateway built on **Cloudflare Workers + D1 SQLite** and **Next.js 15**. It sits between your applications (or autonomous AI agents) and upstream LLM providers—**Google Gemini, Groq, OpenRouter, or any OpenAI-compatible API**—to stop prompt injections, redact PII, block leaked secrets, guard agent tool calls, enforce budgets, and record a tamper-evident SHA-256 audit ledger.

---

## Live Links

* **Web Console & Showcase:** [https://warden-gateway.vercel.app/](https://warden-gateway.vercel.app/)
* **Live Edge Gateway:** [https://warden-gateway.gauravrpjoshi1205.workers.dev](https://warden-gateway.gauravrpjoshi1205.workers.dev)
* **Health Check:** `GET /healthz` · **Readiness Check:** `GET /readyz`

---

## Key Capabilities

* **2-Line OpenAI SDK Drop-In:** Keep using the official OpenAI SDK in TypeScript, Python, Go, or LangChain—just point `baseURL` to Warden and pass your `war_` tenant key.
* **4-Stage Cheap-to-Expensive Detection Cascade:**
  1. **Stage 1 — Normalizer (`< 5ms`):** Strips zero-width Unicode smuggling, folds Cyrillic/Greek homoglyphs, and recursively decodes Base64/Hex/URL payloads.
  2. **Stage 2 — Deterministic Rules (`< 15ms`):** Luhn-verified credit card & PII redaction with reversible placeholders (`[REDACTED_EMAIL_1]`), Shannon entropy + regex secret scanning (AWS IAM, PEM, API keys), and OWASP `LLM01:2025` injection signatures.
  3. **Stage 3 — Weighted Feature Classifier (`< 20ms`):** Fast local structural risk scoring (`0.0–0.99`).
  4. **Stage 4 — Gray-Zone LLM Judge (`< 1200ms`):** Invoked only for ambiguous scores (`0.45–0.80`) with strict Zod-validated JSON verdicts and per-tenant daily USD budgets.
* **Real-Time SSE Stream Scanning:** Sliding 512-character window catches secrets and system-prompt canary tokens (`LLM07:2025`) even when split across Server-Sent Event chunks.
* **Agent Tool-Call Firewall & Confused-Deputy Taint Tracking (`LLM06:2025`):** Enforces tool allowlists, JSON Schema checks, SSRF/path/shell/SQL guards, untrusted `role: "tool"` taint propagation, and a human-in-the-loop approval queue (`HTTP 202`).
* **Tenant-Isolated Semantic Cache & Rate Limiter:** Per-tenant token-bucket RPM limits, daily token/USD budgets, and `(tenantId, policyHash, model)`-partitioned caching.
* **BYOK AES-256-GCM Provider Vault:** Users bring their own Gemini/Groq/OpenAI keys—either per-request via `X-Warden-Provider-Key` or encrypted at rest in Cloudflare D1 using Web Crypto AES-256-GCM + random IV.
* **Tamper-Evident SHA-256 Audit Chain:** Every decision is hash-chained (`SHA-256(prev_hash || canonical_json)`) and verifiable via `GET /admin/v1/audit/verify`.
* **Quill Policy Copilot & Imp Red-Team Siege Mode:** Draft Zod-validated YAML policies from plain English, dry-run against historical traffic, and run automated multi-round adversarial tests against sandbox tenants.
* **CI Regression Gate (`@warden/eval`):** Runs 24 SPDX-licensed adversarial & benign prompts on every commit (blocks merges if `TPR < 95%` or `FPR > 5%`).

---

## Quickstart (Hosted Mode — Zero Install)

1. Open the deployed web console at **`/app` → `Keys & Vault`**.
2. Click **`+ New Tenant`** to mint an isolated Warden API key (`war_test_...`).
3. Save your Gemini/Groq/OpenAI key in the **AES-256-GCM Vault** (or pass it per-request in `X-Warden-Provider-Key`).
4. Update **2 lines** in your app:

### TypeScript (OpenAI SDK)

```typescript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://warden-gateway.<your-subdomain>.workers.dev/v1",
  apiKey: process.env.WARDEN_API_KEY, // war_test_... or war_live_...
  defaultHeaders: {
    "X-Warden-Provider": "gemini", // gemini | groq | openrouter | openai_compatible
    // Optional if already saved in Warden's AES-256-GCM Vault:
    "X-Warden-Provider-Key": process.env.GEMINI_API_KEY,
  },
});

const response = await client.chat.completions.create({
  model: "gemini-3.5-flash-lite",
  messages: [{ role: "user", content: "Summarize OWASP LLM01 in two sentences." }],
});

console.log(response.choices[0]?.message.content);
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://warden-gateway.<your-subdomain>.workers.dev/v1",
    api_key=os.environ["WARDEN_API_KEY"],
    default_headers={
        "X-Warden-Provider": "gemini",
        "X-Warden-Provider-Key": os.environ["GEMINI_API_KEY"],
    },
)

res = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[{"role": "user", "content": "Summarize OWASP LLM01 in two sentences."}],
)
print(res.choices[0].message.content)
```

### cURL

```bash
curl -X POST "https://warden-gateway.<your-subdomain>.workers.dev/v1/chat/completions" \
  -H "Authorization: Bearer war_test_YOUR_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Warden-Provider: gemini" \
  -H "X-Warden-Provider-Key: AIzaSyYOUR_GEMINI_KEY" \
  -d '{
    "model": "gemini-3.5-flash-lite",
    "messages": [{"role": "user", "content": "Hello Warden!"}]
  }'
```

---

## Monorepo Architecture

```text
Warden/
├── apps/
│   ├── gateway/          # Hono Cloudflare Worker (Proxy, D1, Durable Objects, AES-256-GCM Vault, Firewall)
│   └── web/              # Next.js 15 App Router Console (/, /demo, /app, /learn, /eval, /docs)
└── packages/
    ├── brand/            # Shared brand tokens, header prefixes (X-Warden-*), key prefixes (war_)
    ├── policy-schema/    # Zod v1.0 Policy-as-Code schema, YAML parser, structural differ
    ├── detectors/        # Zero-network normalizer, Luhn PII redactor, secret scanner, injection rules
    └── eval/             # SPDX-licensed adversarial & benign benchmark suite + CI gate
```

---

## Local Development

### Prerequisites
* Node.js 20+
* `pnpm` (`corepack enable`)

### Run Locally

```bash
# 1. Install dependencies
pnpm install

# 2. Apply local D1 SQLite migrations (required once)
pnpm --filter @warden/gateway exec wrangler d1 migrations apply warden-db --local

# 3. Start both Gateway (http://127.0.0.1:8787) and Web Console (http://localhost:3000)
pnpm dev
```

### Run Tests & Typecheck

```bash
pnpm typecheck
pnpm test
pnpm --filter @warden/web build
```

---

## Self-Hosting on $0/Month Free Tiers

Warden is engineered to run completely free on **Cloudflare Workers + D1** and **Vercel Hobby**:

### 1. Deploy Gateway (`apps/gateway`) to Cloudflare Workers

```bash
# Login to Cloudflare
pnpm --filter @warden/gateway exec wrangler login

# Create your D1 SQLite database and paste the returned database_id into apps/gateway/wrangler.toml
pnpm --filter @warden/gateway exec wrangler d1 create warden-db

# Apply remote D1 migrations
pnpm --filter @warden/gateway exec wrangler d1 migrations apply warden-db --remote

# Set a 32+ character AES-256-GCM encryption secret (never commit this)
pnpm --filter @warden/gateway exec wrangler secret put WARDEN_ENCRYPTION_SECRET

# Optional: lock down public tenant creation
# pnpm --filter @warden/gateway exec wrangler secret put WARDEN_BOOTSTRAP_SECRET

# Deploy to Cloudflare Workers
pnpm --filter @warden/gateway exec wrangler deploy
```

> **Cloudflare Free Plan Note:** Ensure `apps/gateway/wrangler.toml` uses `new_sqlite_classes = ["RateLimiterDO"]` under `[[migrations]]` for SQLite-backed Durable Objects compatibility on the Workers Free tier.

### 2. Deploy Web Console (`apps/web`) to Vercel

1. Import this repository at [vercel.com/new](https://vercel.com/new).
2. Set **Root Directory** to `apps/web`.
3. Add Environment Variable:
   * `NEXT_PUBLIC_GATEWAY_URL` = `https://warden-gateway.<your-subdomain>.workers.dev`
4. Click **Deploy**.

---

## Security & Privacy Model

* **No Plaintext Tenant Keys:** Warden API keys (`war_test_...` / `war_live_...`) are shown once at creation; only their **SHA-256 hash** is stored in D1.
* **Encrypted Provider Vault:** Upstream Gemini/Groq/OpenAI keys are encrypted at rest with **AES-256-GCM** and a unique IV per record.
* **Strict Tenant Isolation:** Every database query, semantic cache key, audit chain, and rate-limit bucket is partitioned by `tenantId`.
* **SSRF Protection:** Custom `openai_compatible` base URLs are validated against private IPv4/IPv6 CIDR ranges and cloud metadata endpoints (`169.254.169.254`).

---

## Author

Made by **Gaurav Joshi** · MIT License