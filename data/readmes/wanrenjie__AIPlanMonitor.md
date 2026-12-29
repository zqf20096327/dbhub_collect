<img src="assets/monitor.svg" alt="" width="64" />

# AI Plan Monitor

Check AI subscription quotas, API balances and token usage in one Windows desktop window. See when a limit resets, compare usage across clients and drill down to individual requests.

**[Download for Windows x64](https://github.com/wanrenjie/AIPlanMonitor/releases/latest/download/AIPlanMonitor.exe)** · [简体中文](README.zh-CN.md) · [Releases and checksums](https://github.com/wanrenjie/AIPlanMonitor/releases/latest) · [MITNC-1.0](LICENSE)

## Quick start

Download [AIPlanMonitor.exe](https://github.com/wanrenjie/AIPlanMonitor/releases/latest/download/AIPlanMonitor.exe) to a folder on a Windows 10 or 11 x64 PC. The executable needs the [Microsoft Edge WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/). No Rust, Visual Studio or Node.js installation is needed to run it.

This release is unsigned. In PowerShell, run the following command in the download folder. Compare the result with `SHA256SUMS.txt` from the same release. Do not run the file if they differ.

```powershell
Get-FileHash .\AIPlanMonitor.exe -Algorithm SHA256
```

1. Review the [data sources](#data-sources) below. Double-click `AIPlanMonitor.exe` and wait for the first sync to finish.
2. Click **?** in the top bar and choose **English** for the offline guide. The main interface is in Simplified Chinese. See the [control labels](#control-labels) below.
3. Choose **All history** → **Sources** to see which clients have usage records on this computer. Local history requires no extra API keys.
4. Click **Sync** to refresh. The footer shows the latest result for each source.

To upgrade, exit the app and replace the EXE. Your records stay in the [local data directory](#privacy).

## Data sources

On startup and manual sync, the app reads supported local histories and uses existing sign-ins or configured keys to query the corresponding providers. It stores usage metadata locally and does not upload chat transcripts.

| Source | What the app reads |
| --- | --- |
| Codex | Account limits through the installed Codex CLI, with a timestamped fallback. Token counts come from uncompressed session logs. |
| GLM Coding Plan | Quotas from the Chinese service using the existing OpenCode configuration. |
| Gemini | Gemini quota groups from the local Antigravity CLI. |
| Grok | Weekly usage from the English dashboard. An optional separate WebView2 sign-in enables background refresh every 15 minutes while running. With automatic refresh off, the app can read an active dashboard tab in Chrome or Edge. |
| Cursor | Current billing period via the signed-in desktop client. |
| DeepSeek | API balance using an optional key. |
| OpenRouter, OpenAI API and Anthropic API | Provider usage with a configured management or admin key. |

For **Grok**, enable automatic refresh, select **Login with X** in the separate window and wait for it to close. Reconnect if the session expires. For **DeepSeek**, open the key dialog, paste your platform API key and select **Save and check balance**. The gear icon opens settings for other providers.

## Explore usage

- **Quotas** — Click a plan card to see the source, observation time and next reset. Changing the chart dates leaves the provider's quota period unchanged.
- **History** — Choose today, the last 7 days, the last 30 days or all history. Charts use UTC+8. All history groups records by month.
- **Clients** — Compare Codex, Claude Code, ZCode, OpenCode, Antigravity, DeepSeek desktop and Grok Build under **Sources**.
- **Requests** — Click a chart bar, model or source to open the matching records. Each page holds 40 entries. Click a record for cache and reasoning counts.
- **Budgets** — Open **All plans**, click the quota on the right and choose the monthly token budget. The estimate uses local records.

Token totals combine input and output. A model name alone cannot identify the billing account. Avoid importing calls already counted by another source.

## Control labels

<details>
<summary>Show the Chinese labels used in the app and their English meanings</summary>

| English | In the app |
| --- | --- |
| Sync / Last sync | 同步 / 上次同步 |
| Remaining quotas / All plans | 套餐剩余额度 / 全部套餐 |
| Previous reading / Awaiting refresh | 上次 / 待更新 |
| Enable X auto-refresh / Reconnect X | 开启 X 自动刷新 / 重新连接 X |
| DeepSeek key / Save and check balance | DeepSeek 密钥 / 保存并查询余额 |
| Today / Last 7 days / Last 30 days / All history | 今天 / 近 7 天 / 近 30 天 / 全部历史 |
| Models / Sources / Details | 模型 / 来源 / 明细 |
| Monthly token budget | 每月 Token 预算上限 |
| Add record / Import CSV / View plan IDs | 记一笔 / 导入 CSV / 查看套餐 ID |
| Skipped / No records | 已跳过 / 暂无记录 |

</details>

## Manual entries and CSV import

Choose **Add record** to log usage manually. For a batch, select **Import CSV** and use **View plan IDs** to find valid plan identifiers.

Paste CSV with a header. This example uses fictional data. Reimporting a row with the same date, plan, model and row position updates the previous record. An invalid row cancels the batch.

```csv
date,plan,model,input_tokens,output_tokens,requests
2026-01-15,manual,example-model,1200,350,1
```

## Troubleshooting

- **No window** — Check WebView2 and look for `startup-error.txt` in the data directory.
- **Skipped** — Check the client installation, sign-in or configured key. Click the footer for details.
- **Previous reading or awaiting refresh** — Check the observation time on the plan card, then sync again.
- **No records** — Expand the date range. A web subscription can have remaining quota without any local token history. Compressed Codex `.jsonl.zst` sessions are skipped.
- **Unexpected totals** — Check the client and time window. Cursor reports a billing-period total. Local histories from different devices do not merge automatically.

## Privacy

The default data directory is `%LOCALAPPDATA%\AIPlanMonitor`. The `AIPM_DATA_DIR` environment variable changes this location without disabling client discovery. New keys saved in Settings use Windows DPAPI for the current user. Re-enter legacy plaintext keys to encrypt them. Keep the database, session logs, WebView profiles, credentials and unredacted account screenshots out of issues and commits.

## Build from source (optional)

Install [Rust for Windows MSVC](https://rustup.rs/), [Visual Studio Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/) with Desktop development with C++, and the [WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/).

```powershell
git clone https://github.com/wanrenjie/AIPlanMonitor.git
Set-Location AIPlanMonitor
cargo test --locked
cargo build --release --locked
.\Start.cmd
```

You can also extract the source ZIP, run `Setup.cmd` to build, then launch `Start.cmd`. No Node.js runtime is required.

## License

This project is source-available under [MIT + NO CLAUDE License, MITNC-1.0](LICENSE). The license excludes Anthropic and related parties as defined in its terms. It is not an OSI open-source license. Third-party dependencies retain [their own licenses](THIRD-PARTY-NOTICES.txt). Open **?** → **Licenses** to read the notices offline. This is an independent project.
