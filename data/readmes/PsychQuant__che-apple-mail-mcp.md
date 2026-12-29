# che-apple-mail-mcp

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![macOS](https://img.shields.io/badge/macOS-26.0%2B-blue)](https://www.apple.com/macos/)
[![Swift](https://img.shields.io/badge/Swift-5.9-orange.svg)](https://swift.org/)
[![MCP](https://img.shields.io/badge/MCP-Compatible-green.svg)](https://modelcontextprotocol.io/)

**The most comprehensive Apple Mail MCP server** - 65 tools with SQLite-powered millisecond search across 250K+ emails.

An MCP server for your Apple Mail: the accounts set up in Mail, the messages Mail keeps on this Mac, and the mailboxes on your mail servers. It does not always go through the Mail app:

| Path | Used by | Needs |
|---|---|---|
| Mail's local store (SQLite and `.emlx`), read directly | reading, searching, exporting | Full Disk Access; data is as fresh as Mail's last sync |
| The Mail app (AppleScript, its compose window) | most writes: compose, reply, forward, move, flag, delete | Mail running (`create_draft` opens it when it is not, [#887](https://github.com/PsychQuant/che-apple-mail-mcp/issues/887)); Automation and, for compose, Accessibility |
| Direct to the mail server over IMAP or SMTP | `append_draft`, `send_draft`, plus explicit IMAP changes and draft creation | A configured direct account and separate credential. Mail sees changes after its next sync. |

[English](README.md) | [繁體中文](README_zh-TW.md)

---

## Local mail access

The server starts without checking for new mail. Searches, message reads, attachments and exports prefer the Mac's local data, which reflects Mail's last sync. In `auto`, call `check_for_new_mail` or `synchronize_account` to ask Mail for an update.

To prevent the MCP server from controlling Mail, merge this setting into your MCP client's server entry and restart the server.

```json
{ "env": { "CHE_MAIL_APP_ACCESS": "never" } }
```

In the MCPB bundle, set **Mail application access** to `never` or keep the default `auto`. Restart the server after changing it. The bundle must pass the literal setting to the executable. An empty value or an unexpanded placeholder stops startup. This mapping has been tested locally with a simulated host. See [data access and transmission](mcpb/PRIVACY.md).

| Setting | Behavior |
| --- | --- |
| Unset or `auto` | Prefer local data. Tools with a Mail fallback can request missing data from Mail. App-dependent tools remain available. |
| `never` | Even when Mail is running, the server runs no AppleScript, drives no windows and opens no `mailto:` URLs. A tool that requires Mail returns `MAIL_APP_DISABLED`. |
| Empty or any other value | Startup fails. Use the exact lowercase values above or remove the setting. |

These operations remain available in `never`, subject to local data, permissions and transport configuration.

- **Accounts and mailboxes** — `list_accounts`, `get_account_info`, `list_mailboxes`, `get_unread_count`, `list_vip_senders`
- **Messages and attachments** — `list_emails`, `search_emails`, `get_email`, `get_emails_batch`, `get_email_headers`, `get_email_source`, `get_email_metadata`, `list_attachments`, `list_attachments_batch`, `save_attachment`
- **Export** — `batch_export_emails_markdown` and its alias `export_emails_markdown`
- **Local metadata and addresses** — `extract_address`, `extract_name_from_address`, `list_rules`, `get_rule_details`, `list_signatures`, `get_signature`, `list_smtp_servers`, `get_mail_app_info`
- **Roles and smart mailboxes** — `list_drafts`, `get_special_mailboxes`, `list_smart_mailboxes`, `list_smart_mailbox_messages`
- **Direct transport** — `append_draft`, `send_draft` (IMAP and SMTP, without Mail)
- **With explicit IMAP transport** — `mark_read`, `flag_email`, `copy_email`, `move_email`, `delete_email`, `create_draft`
- **Diagnostics and local settings** — `check_fda`, `check_automation`, `check_accessibility`, `get_mail_log_events`, `check_compose_length`, `get_email_classification_policy`, `configure_em

[...截断...]

ail_classification`

A blocked read fallback returns `LOCAL_DATA_UNAVAILABLE`. A batch preserves its successful rows and original order. For a partial message with headers but no downloaded body, `get_email` reports `body_downloaded: false` and `nudge_delivered: false`. Even `download_if_missing: true` cannot ask Mail to retrieve an attachment. Classification, Mail-specific colors, training junk filters, replacing existing drafts and interactive compose operations still need Mail. An archive workflow must also have verified mailbox roles.

`list_accounts` reads local directories and `AccountsMap.plist` independently of SQLite. Local rows report `account_source: "local"`, `identity_complete: false` and `enabled: null`. Unknown primary addresses use the UUID as the name. When a directory scan fails or an address is missing, `auto` tries Mail. To require configured addresses and enabled states, use `include_configured: true` in `auto`. This returns rows with `account_source: "mail"` or an error. A local `get_account_info` result has the same limits as a local listing.

For direct delivery, configure the account separately, call `append_draft` and review the draft before explicitly calling `send_draft` with the returned `message_id`. Local misses never trigger a direct connection. After an `unknown` result check the server's Drafts or Sent mailbox before taking further action. A stale local index cannot establish that a write failed.

---

## Why che-apple-mail-mcp?

| Feature | Other MCPs | che-apple-mail-mcp |
|---------|------------|-------------------|
| Total Tools | ~20 | **65** |
| Language | Python | **Swift (Native)** |
| Search Speed | Seconds (AppleScript) | **Milliseconds (SQLite)** |
| Search Fields | Subject/Sender | **Subject/Sender/Recipient/Date** |
| Batch Operations | No | **Up to 50 emails per call** |
| Mailbox Management | Basic | Full CRUD |
| Email Colors | No | 7 flag colors + background |
| VIP Management | No | Yes |
| Rule Management | Partial | Full CRUD |
| Signatures | No | Yes |
| Raw Headers/Source | No | Yes |

---

## Quick Start

Install the **plugin**. It brings the signed binary, the `/archive-mail` command
family, the safety rules, and the staleness hook as one unit:

```bash
claude plugin marketplace add PsychQuant/che-apple-mail-mcp
claude plugin install che-apple-mail-mcp@che-apple-mail-mcp
```

Maintainers can run `make check-install` to verify that these documented public GitHub
marketplaces still list the requested plugins. The **Install instructions** CI
runs on pull requests, pushes to main, and daily. PR checks use the checkout
manifest only for this repository (`--checkout-repo`), while external sources
are always fetched remotely; main/scheduled/manual checks inspect published
remote manifests. Thus a coordinated local rename can pass PR review, and changes in an external
marketplace can also be detected. A missing entry or invalid source fails with
`INSTALL_RESOLUTION_INVALID` (exit 1); bounded network failures report
`INSTALL_RESOLUTION_UNCERTAIN` (exit 2), also a failing check. Neither is silently
skipped. Unrelated entry metadata is ignored; an unreadable entry name prevents
a definite absence claim when the requested target was not otherwise found.
This checks remote marketplace membership; it does not execute or verify
the Claude loader, download the plugin, or install anything. Offline regression
fixtures run with `swift test --package-path Tools`. The resolver accepts fenced shell commands
using `owner/repo` or GitHub HTTPS repository sources and `plugin@marketplace`
install targets; recognized installation-looking commands in unsupported forms
(including wrappers or global options) fail explicitly, as do such commands in
unsupported fence languages or outside a supported fence. Shell continuations
are rejected rather than silently skipped. Installation-looking ANSI-C or locale-translated dollar quoting
is unsupported; variables and fully encoded shell programs are not inte