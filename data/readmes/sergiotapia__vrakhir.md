# vrakhir

**vrakhir** is the CLI you hand your AI agent whenever you want it to check SEO, readability, or AI search readiness.

It replaces Yoast SEO (and similar WordPress plugins) without WordPress and without a $118/yr subscription. Point it at a local HTML file, a live URL, stdin, or an entire site. It gives your agent exact scores, the issues that actually matter, and a concrete `fix:` line for each one.

## How to use

Paste this into your AI of choice:

> Please use this https://github.com/sergiotapia/vrakhir to review my project's SEO and AEO. Fix any flagged issues.

## What vrakhir checks

- **Search and social previews:** Checks your `<title>` length and pixel width, meta description, canonical URL (including self-canonical mismatches via `seo-canonical-mismatch` and live canonical target redirects/404s via `seo-canonical-target`), `noindex` accidents, mobile `viewport`, `charset`, `hreflang`, and Open Graph / Twitter cards (flagging relative image URLs and broken live `og:image` targets via `seo-og-image-status`).
- **Keywords without robotic stuffing:** Checks up to 5 target keyphrases plus synonyms across your title, URL path, headings, intro, body density, and image alt text. Understands natural phrasing and English/Spanish plurals so normal writing is not penalized.
- **Structured data:** Validates JSON-LD (`@graph`, `Article`, `FAQPage`, `HowTo`, `BreadcrumbList`, `WebSite`, `Organization`, `LocalBusiness` and common subtypes like `Plumber`/`Dentist`/`Restaurant`, `Product`, `ItemList`, `RealEstateListing`), catching missing nested fields, relative URLs, and schema-to-page content drift (`seo-schema-content-mismatch`).
- **Readability for real prose (EN, ES, and DE):** Computes Flesch Reading Ease (English), Fernandez Huerta (Spanish), and Flesch-Amstad (German, auto-detected from `<html lang="de*">` or forced with `--lang de`), sentence and paragraph length, subheading spacing, transition words, and passive voice. Automatically ignores navigation, footers, forms, tables, and clickable card grids so it only grades real writing.
- **AI search readiness (AEO):** Checks direct-answer structure, local business AI-answer basics (`--location`/`--town` and `--service` for `aeo-local-title` and `aeo-local-basics`, plus zero-config town inference from `LocalBusiness` JSON-LD), `FAQPage`/`HowTo` schema, `robots.txt` rules for 10 major AI crawlers (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot, Applebot-Extended, Bytespider, Meta-ExternalAgent, Amazonbot), optional `--probe-ai-bots` live WAF/CDN block detection (`aeo-crawler-waf-block`), `llms.txt` structure, links, and live link resolution (`aeo-llms-links-health` for broken or redirecting URLs), XML sitemaps (including `<sitemapindex>` and `site-sitemap-health` checks for non-200, redirected, `noindex`, or canonical-mismatched URLs), and Markdown twins (`Accept: text/markdown` or `<link rel="alternate" type="text/markdown">`).
- **Fast whole-site audits:** Fetches live pages in parallel and flags duplicate titles, duplicate meta descriptions, keyword cannibalization, broken internal links, orphan pages, redirects/redirect chains, and high-signal internal link opportunities.
- **Built for AI agent context windows:** Compact output sorts errors first, groups repeated per-page site issues with one `fix:` line, and supports `--errors-only`, `--top N`, `--no-link-check`, `--format json`, and `--format markdown`.
- **Automatic SQLite history and diffs:** Saves every run to `vrakhir.db` next to the binary (override with `--db PATH` or `$VRAKHIR_DB`, or skip with `--no-save`). Attach a `--note` to any run to see score deltas, fixed checks, regressions, persistent and flapping checks, and crawl noise on the next run, or gate CI with `--fail-on-regression`.

## Performance

`vrakhir` ships as a **~1.6 MB** stripped native binary with zero interpreter or runtime startup overhead.

Measured on 368 to 472 KB pages running all SEO, readability, and AEO checks (`v0.2.5`):

| Target | Wall time | Notes |
| --- | --- | --- |
| Local HTML file (`--no-save`) | **~0.58 ms** | Includes ~0.23 ms OS process startup + 424 KB file read; in-process audit is **~0.17 ms** (~0.26 ms with keyphrases) |
| 30-page local site (`--max-pages 30 --no-save`) | **~4.2 ms** | **~0.14 ms/page** across 12.3 MB of HTML using parallel multi-core auditing (~3.8 ms with PGO) |
| Live `localhost` URL (`--no-save`) | **~25 ms** | Dominated by HTTP response (~22 to 25 ms); `vrakhir` CPU is under 1 ms |
| Live `localhost` URL (with SQLite history) | **~32 ms** | Adds ~7 ms to record the run and compute diffs in `vrakhir.db` |

Because a single-page check takes ~0.6 ms and a 30-page site audit finishes in ~4 ms, you can let your AI agent run `vrakhir` after every edit or save in its tight feedback loop without waiting on the tool.

## Install

Install a prebuilt native binary (Linux x86_64, Linux arm64, or Windows x86_64). Only `curl` and `sqlite3` are needed at runtime (no Blood toolchain required):

```bash
curl -fsSL https://raw.githubusercontent.com/sergiotapia/vrakhir/master/install.sh | sh
```

### Build from source

Requires Blood (`v0.0.24+`), `curl`, and `sqlite3`:

```bash
blood build --release --opt 3 --lto full -o ~/.local/bin/vrakhir
vrakhir --version
```

## Quick Start

```bash
# Audit a local HTML file (compact output, default)
vrakhir check ./index.html --keyphrase "technical seo,site speed" --synonyms "crawl optimization"

# Audit a local business page for AI-answer basics (town + service in title, H1/intro, schema, tel:)
vrakhir check ./index.html --location "Austin, TX" --service "emergency plumbing,water heater repair"

# Audit a live URL as JSON
vrakhir check https://example.com/guide --format json

# Pipe HTML from stdin and fail CI on errors
curl -fsSL https://example.com | vrakhir check - --url https://example.com --fail-on error

# Audit a whole site directory or live site (parallel HTTP fetches, grouped compact output)
vrakhir site ./dist --max-pages 50
vrakhir site https://example.com --max-pages 30 --no-link-check --errors-only --top 10
vrakhir site https://example.com --max-pages 20 --format markdown
```

Run `vrakhir <subcommand> --help` for all options on `check`, `site`, `history`, `diff`, and `note`.

## History and Impact Tracking

```bash
# Baseline run with a note
vrakhir check ./landing.html --project mysite --note "baseline before rewrite"

# Re-run after edits to see the score delta and fixed checks
vrakhir check ./landing.html --project mysite --note "shortened title and added FAQ schema"

# View past runs, compare two runs, or update a note
vrakhir history ./landing.html --project mysite
vrakhir diff ./landing.html --project mysite
vrakhir diff 1 2 --format json
vrakhir note last "verified in production"
```

## Give It to Your AI Agent

Drop this into your `AGENTS.md` or system prompt:

```text
For SEO, readability, or AEO work, run `vrakhir`:
- Before editing: `vrakhir check <file-or-url> --keyphrase "<k1,k2>" --note "baseline"`
- For a whole-site sweep: `vrakhir site <url-or-dir> --max-pages 30 --top 15`
- Fix the reported errors and warnings using the `fix:` lines.
- After editing: `vrakhir check <file-or-url> --keyphrase "<k1,k2>" --note "<what changed>" --fail-on error`
- Check the printed delta to confirm scores improved with no regressions.
```

## Contributing

Feel free to open an issue for bug reports, false positives, or feature requests. Please note that we do not accept pull requests on this repository.

## Exit Codes

- `0`: OK
- `1`: Failed `--fail-on error`, `--fail-on warning`, or `--fail-on-regression`
- `2`: CLI usage, HTTP, or IO error
