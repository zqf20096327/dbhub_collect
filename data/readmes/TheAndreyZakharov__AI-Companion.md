<div align="center">

<img src="assets/forreadme/logo.png" alt="AI Companion image" width="300"/>

# AI Companion

**An LLM-powered participant in Telegram conversations**

**Configurable personality · Conversation context · Cloudflare Workers AI**

[![Русский](https://img.shields.io/badge/README_Language-Русский-blue)](https://github.com/TheAndreyZakharov/AI-Companion/blob/main/README_RU.md)
[![English](https://img.shields.io/badge/README_Language-English-brightgreen)](https://github.com/TheAndreyZakharov/AI-Companion/blob/main/README.md)

</div>

AI Companion is a Telegram bot that joins a conversation as an additional participant powered by a large language model. It responds to direct interactions, uses recent conversation history, understands reply relationships and can take part in group discussions on a schedule.

Its personality, tone and interaction rules are defined by editable prompts. The application runs on your computer or server; text generation runs remotely through Cloudflare Workers AI.

> [!NOTE]
> **Academic project.** AI Companion was created for learning, experimentation and demonstration, not for production use. The implementation illustrates technical approaches and does not encourage or endorse violating the terms of Cloudflare, Telegram or any other service.
>
> Before running the project, check the current terms, usage limits and automation requirements of every service you use, including rules governing multiple accounts or API tokens. If an implementation approach conflicts with those rules, do not use that approach. An educational purpose does not exempt users from service rules.

## Capabilities

| Feature | Behavior |
| --- | --- |
| Group conversations | Responds to mentions and replies to its messages in configured groups. |
| Private conversations | Generates replies only for the configured owner; other users receive a configurable fixed message. |
| Access restrictions | Processes only configured groups and attempts to leave other groups when added. |
| Conversation context | Separate history for each chat, authors, timestamps, selected quotes and reply chains up to two levels where available. |
| Periodic group review | By default, checks new messages once an hour and can either join the discussion or remain silent. |
| Activity after silence | By default, can send a message after 72 hours without human activity; checks once an hour. |
| Cloudflare credential pool | Supports one to five credential slots with sequential fallback and daily availability recovery. |
| Diagnostics | Commands show daily usage, worker availability and server/process resource information. |
| Linux terminal dashboard | Live logs, model, verified group count, daily tokens and separate bot/system resource metrics. |

## How it works

```mermaid
flowchart LR
    A["Telegram"] --> B["Access check"]
    B --> C["Local SQLite history"]
    C --> D["Prompts and reply context"]
    D --> E["Cloudflare Workers AI"]
    E --> F["Output checks"]
    F --> A
```

1. The bot receives Telegram updates using long polling and checks access to the chat.
2. Messages from allowed conversations are saved locally. A mention, reply or scheduled task can trigger generation.
3. The application combines the selected prompts with a separate conversation-data block, including reply relationships.
4. A configured Cloudflare slot generates the response. Connection failures, empty responses and server errors can receive up to three attempts before fallback.
5. Output checks remove recognized metadata and substantial copied fragments from conversation history before the reply is sent and saved.

No public webhook endpoint or inbound server port is required. The host handles Telegram communication, storage and monitoring; model inference does not use its CPU or GPU.

## Technical details and data

| Component | Purpose |
| --- | --- |
| Python 3.11+ and `asyncio` | Application runtime and background tasks. |
| `python-telegram-bot` | Telegram Bot API, update handling and polling. |
| `httpx` | Asynchronous requests to Cloudflare and the Telegram request transport. |
| SQLite | Local chat history, worker state and daily usage counters. |
| `python-dotenv` | Configuration from `.env`. |
| `psutil` and OS tools | Process and server monitoring. |
| `rich` | Live terminal dashboard on Linux. |

- By default, each chat retains up to **100 primary message records**, including the bot's replies. Older records are removed as new messages arrive; retention is based on count, not age.
- Stored reply snapshots and quotes can retain fragments of earlier messages. Each group's history and the owner's private history are stored separately.
- The default service database is `data/bot.sqlite3`; chat databases are in `data/conversations/<chat_id>.sqlite3`. Daily quota resets do not erase conversation history.
- Selected conversation text and prompts are sent to Cloudflare to generate replies. Local storage does not mean offline inference.
- The application has no web-browsing tool. Media are represented by text captions/descriptions; image understanding and voice transcription are not implemented.
- Reply quality and factual accuracy depend on the selected model and prompts. Output filtering targets known artifacts and does not guarantee flawless generation.

## Installation

### 1. Prepare Python and service credentials

- Install **[Python 3.11 or newer](https://www.python.org/downloads/)**. On Windows, enable the Python launcher or add Python to PATH.
- Create a Telegram bot through [BotFather](https://t.me/BotFather) and obtain its token.
- In Cloudflare, open Workers AI, choose the REST API setup and create a token using the Workers AI template. Copy the Account ID for the account covered by that token. See the [official setup guide](https://developers.cloudflare.com/workers-ai/get-started/rest-api/).
- Choose a text model available to your account. Some models require a paid plan; availability and quota depend on Cloudflare.
- Internet access is needed for package installation and for requests to Telegram and Cloudflare during operation.

### 2. Download the project

```sh
git clone https://github.com/TheAndreyZakharov/AI-Companion.git
cd AI-Companion
```

The clone command requires Git. Alternatively, download the repository using **Code → Download ZIP**, extract it and open the extracted project directory.

### 3. Install the dependencies

**Windows:** double-click `setup.bat`, or run it from PowerShell in the project directory:

```powershell
.\setup.bat
```

**macOS / Linux:** run this from a terminal in the project directory:

```sh
bash setup.sh
```

The installer creates a local `.venv`, installs `requirements.txt`, checks dependency compatibility and copies missing `.env` and prompt files from examples. Existing settings are preserved. **Setup does not start the bot.**

On Linux, you may need the virtual-environment package for your Python version, usually `python3-venv`. Do not copy `.venv` between computers or operating systems; create it locally using setup. A broken or incompatible environment is reported without being deleted automatically.

On Debian 13, preparation and installation look like this:

```sh
sudo apt-get update
sudo apt-get install -y python3 python3-venv
sh setup.sh
```

Libraries are installed only into the project's `.venv`. Administrator privileges are needed for the system Python package, but not for setup or running the bot. When moving the project, also copy the hidden `.env`, your `config/*.txt` files and the entire `data/` directory while the bot is stopped. If `.env` is missing, setup creates a template with empty credential fields that you need to fill in.

### 4. Fill in `.env` and prepare the group

Open the generated `.env` in a text editor. The following values are placeholders; replace them with your own credentials and numeric Telegram IDs:

```dotenv
TELEGRAM_BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
TELEGRAM_BOT_ID=1234567890
OWNER_TELEGRAM_ID=123456789
TELEGRAM_ALLOWED_CHAT_IDS=-1001234567890

CLOUDFLARE_WORKER_1_ACCOUNT_ID=YOUR_ACCOUNT_ID
CLOUDFLARE_WORKER_1_API_TOKEN=YOUR_API_TOKEN
```

At least one group and one complete Cloudflare credential pair are required. For several groups, separate their negative IDs with commas. Unused Cloudflare slots can stay empty.

The bot's numeric ID is returned by [getMe](https://core.telegram.org/bots/api#getme). Your user ID and a group's ID can be found in `message.from.id` and `message.chat.id` in [getUpdates](https://core.telegram.org/bots/api#getupdates) after sending a message; inspect updates while the application is stopped.

Add the bot to every group listed in `.env`. To receive new group messages and build its history, disable Privacy Mode through `/setprivacy` in BotFather and re-add the bot, or make it a group administrator. The application checks access at startup; earlier group messages are not imported. See [Telegram's Privacy Mode documentation](https://core.telegram.org/bots/features#privacy-mode).

### 5. Configure the personality and start the bot

Edit the generated prompt files in `config/` to define the desired personality and behavior. Their roles are listed in the configuration section below.

| Action | Windows | macOS / Linux |
| --- | --- | --- |
| Start | Double-click `run.bat` or run `.\run.bat` | `bash run.sh` |
| Stop | Double-click `stop.bat` or run `.\stop.bat` | `bash stop.sh` from another terminal |

Run terminal commands from the project directory. The start scripts use `.venv` directly, so manual activation is unnecessary. Keep the terminal open during a regular run. Setup does not install a service; background operation independent of the desktop is installed separately with `./service.sh install`.

On Linux, you can use `./setup.sh`, `./run.sh` and `./stop.sh`. If executable permissions were lost during copying, run `chmod +x setup.sh run.sh stop.sh` or invoke the scripts through `sh`. An absolute path to `run.sh` also works from another directory. The Linux launcher uses `flock` from the standard `util-linux` package to prevent two instances from running. Stop with `./stop.sh` from another terminal or Ctrl+C in the bot's terminal.

Hourly review messages and messages after a long silence are sent as standalone messages without replying to the last message. A response to a direct interaction retains its reply relationship to the user's message.

After startup, mention the bot in the configured group or message it from the owner's account. Use `/workers` to check all configured slots, `/info` for usage and `/server` from the owner's account for host diagnostics.

### Linux terminal dashboard

In a regular Linux terminal, `./run.sh` automatically opens a full-screen dashboard: model, startup status, number of groups with access verified at startup, background-message intervals, daily input/output tokens, CPU, memory and live logs. The dashboard refreshes once per second and adapts to the window size. For three columns and the CPU graph, widen the terminal to at least 105 characters; the minimum dashboard size is 45×20.

Resources are shown separately for the bot and the whole system: bot CPU as a percentage of total capacity across all cores, resident process memory (RSS) in MB, overall CPU load and system RAM usage in percent. The wide dashboard also shows the bot's share of total RAM. In a compact window, bot and system metrics appear in two separate footer rows; values refresh once per second.

To launch with a mouse, open **`run.desktop`** in the project directory: it is created by `sh setup.sh` and starts the bot in a separate terminal. Your file manager may ask you to allow launching the shortcut once. If you move the project directory, rerun setup to update the shortcut's path. On a startup error, the window stays open so you can read the cause.

```sh
./run.sh                    # start with the dashboard
./run.sh --demo             # preview without APIs, settings or databases
./run.sh --plain            # plain text output
./stop.sh                   # stop from another terminal
```

Ctrl+C stops the bot and restores the normal terminal screen. Windows/macOS and runs with redirected output retain plain text logs. The dashboard makes no additional requests to Telegram or Cloudflare.

Counters come from SQLite for the current UTC day and survive restarts. “Successful requests” includes model probes; “Token accounting” shows how many requests returned both token counts from the API. If token data was not returned for every request, the total is incomplete. Key statuses reflect the latest stored check, while the verified group count reflects access during the current startup.

In dashboard mode, the full log, including lines that do not fit in the window, is saved to `logs/bot.log`: up to 2 MB per file and three backup files. Credentials and account identifiers are redacted in the log. The `logs/` directory and the generated local `run.desktop` are excluded by repository ignore rules.

### Linux background operation without a desktop

On Debian with systemd, the bot can run independently of XRDP, SSH and an open terminal. Run the commands below once as your regular user, without sudo: the first stops a previously running instance, and the second installs a user service, enables startup at server boot and starts the bot in the background.

```sh
./stop.sh
./service.sh install
```

Installation enables `linger` so user services keep running after logout and start at boot without a desktop login. If the system requires administrator privileges, the script will display `sudo loginctl enable-linger USER`: run it with the indicated username and repeat `./service.sh install`. The bot itself runs as your regular user, in the existing `.venv`, with the current `.env`, prompts and databases. Credentials are not copied into the service file.

| Action | Command |
| --- | --- |
| Start in the background | `./service.sh start` |
| Stop until the next server boot | `./service.sh stop` or `./stop.sh` |
| Restart after changing settings | `./service.sh restart` |
| Check status | `./service.sh status` |
| Open live logs | `./service.sh logs` |
| Stop and disable automatic startup | `./service.sh disable` |
| Remove the service, keeping settings and databases | `./service.sh uninstall` |

After installation, you can open **`background.desktop`**: it starts the service if stopped and opens its text logs. Setup creates this shortcut alongside `run.desktop`. Closing the window, pressing Ctrl+C in the log viewer or logging out of XRDP does not stop the background service. The regular `run.desktop` retains startup with the visual dashboard in the current session; its window must still remain open. Only one bot instance runs at a time.

The service restarts the bot after an error with a 15-second delay; explicitly stopping it with `service.sh stop` also cancels a pending restart. Service logs are stored in the systemd journal and viewed with `service.sh logs`, rather than in `logs/bot.log`. Automatic startup remains enabled after `stop`, is disabled with `disable` and is enabled again with `install`. Removing the service does not disable the shared `linger` setting, which other user services may use. When moving the project, remove the service from the old directory and install it from the new one. Shutting down or suspending the laptop itself stops bot execution.

## Configuration

`.env` is loaded from the project root. Restart the bot after changing environment settings. Prompt contents are read when a new response is prepared; changing their text does not require a restart.

### Telegram and Cloudflare

| Variable | Meaning |
| --- | --- |
| `TELEGRAM_BOT_TOKEN` | Telegram bot token from BotFather. |
| `TELEGRAM_BOT_ID` | Numeric ID of that bot; checked against the token at startup. |
| `OWNER_TELEGRAM_ID` | Owner's numeric user ID for private conversations and `/server`. Without it, these owner features are unavailable. |
| `TELEGRAM_ALLOWED_CHAT_IDS` | Negative group IDs separated by commas. The owner's positive ID belongs in the separate owner field. |
| `CLOUDFLARE_WORKER_N_ACCOUNT_ID` | Account ID for slot `N`, where `N` is from 1 to 5. |
| `CLOUDFLARE_WORKER_N_API_TOKEN` | Workers AI API token for that slot and account. Both fields in a used slot must be filled. |
| `CLOUDFLARE_MODEL` | Text model ID; the supplied example uses `@cf/google/gemma-4-26b-a4b-it`. |

`Worker 1` through `Worker 5` are labels for credential slots in this application. They are tried sequentially, not used to generate five answers to one message. Multiple tokens for the same account share that account's quota.

### Memory and scheduling

| Variable | Default | Meaning |
| --- | --- | --- |
| `CONTEXT_MESSAGES` | `100` | Maximum retained primary message records per chat and the context window. |
| `MESSAGE_REVIEW_INTERVAL_MINUTES` | `60` | Group review interval; no model request is made when there are no new human messages. |
| `IDLE_MESSAGE_AFTER_HOURS` | `72` | Required silence before a background message; a previous background message also restarts this interval. |
| `IDLE_CHECK_INTERVAL_MINUTES` | `60` | Interval between silence checks. |
| `DATABASE_PATH` | `data/bot.sqlite3` | Service database path; chat databases are stored in a neighboring `conversations/` directory. |

Deadlines use UTC timestamps in SQLite: restarting does not reset the elapsed time. By default, silence is checked once an hour, so a message is sent at the next check after 72 hours of silence, usually within the following hour plus generation time. The hourly review deadline is checked every 5 minutes; if the configured review interval is shorter than 5 minutes, that interval is used. These time checks run locally and do not themselves consume tokens. Without new messages, the hourly review does not call the model.

### Prompts

| File created by setup | Path setting | Purpose |
| --- | --- | --- |
| `config/personality.txt` | `PERSONALITY_PATH` | Personality, tone and general interaction rules. |
| `config/review_prompt.txt` | `REVIEW_PROMPT_PATH` | Periodic group review; the special response `SILENT` means no message is sent. |
| `config/idle_prompt.txt` | `IDLE_PROMPT_PATH` | Message generation after a long silence in a group. |
| `config/private_reply.txt` | `PRIVATE_REPLY_PATH` | Fixed private reply to users other than the owner. |

The corresponding `*.example.txt` files are included in the repository. Setup copies them only when the working files are missing. The working prompt files and `.env` are excluded from Git by `.gitignore`.

## Commands

| Command | Output | Access |
| --- | --- | --- |
| `/info` | Current context counts, selected model, today's successful request/token statistics and reset time. | Configured groups and the owner's private chat. |
| `/workers` | Fresh token and model-response checks for every configured slot; detailed errors are shown to the owner in private. | Configured groups and the owner's private chat. |
| `/server` | Process and host CPU/RAM, disks, network, uptime and available hardware/sensor information. | Owner only. |

`/workers` makes real short inference requests and consumes quota. Successful probe requests and their reported tokens are included in `/info`. These are the bot's local counters, not Cloudflare's complete account billing statistics.

## Daily quota reset and recovery

Cloudflare documents a daily free Workers AI allocation that resets at **00:00 UTC (03:00 Moscow time)**. The provider measures it in Neurons; the bot's `/info` reports input and output tokens. Current terms are in the [official pricing documentation](https://developers.cloudflare.com/workers-ai/platform/pricing/).

1. At the start of a new UTC day, local daily counters are reset, old usage rows are removed and the first configured slot receives priority.
2. A separate background task checks actual model availability. Slots not yet confirmed for the new day are retried every **5 minutes for the first 6 hours**, then hourly until the end of the day.
3. When the first slot becomes available, subsequent requests return to it without waiting for the remaining slots.
4. Confirmed slots are no longer probed by this daily recovery task. A slot that subsequently spends its new daily allocation stays exhausted until the next day.
5. Recovery state survives restarts and does not depend on chat activity. Local usage is attributed to the day the response completes, including requests that cross midnight.

## Deployment example and resource usage

The earlier Windows deployment used an **ASUS A53S** as the server with the following configuration:

| Component | Configuration |
| --- | --- |
| OS | Windows 10 Pro, 64-bit, build 19045 |
| CPU | Intel Core i5-2410M, 2.30 GHz, 2 cores / 4 threads |
| GPU | NVIDIA GeForce GT 540M, 2 GB |
| RAM | 8 GB, 1333 MHz, 2 × 4 GB modules |
| Network | Wired Ethernet, 1 Gbit/s link |
| Python | 3.11.9, installed in the project's local environment |

The following is a **single `/server` snapshot after 22 minutes of process uptime**. It is not a benchmark, an average or a minimum hardware requirement.

| Bot process metric | Observed value |
| --- | --- |
| CPU usage | 0.0% of total CPU capacity at the time of measurement |
| Resident RAM | 52.0 MB, about 0.6% of the host's usable RAM |
| Reported virtual memory | 40.4 MB |
| Threads / Windows handles | 6 / 277 |
| Cumulative process disk I/O | 22.6 MB read / 3.9 MB written over those 22 minutes |

At the same time, the entire server used 14.1% CPU and 6.5 of 7.9 GB RAM (82%). Those system-wide figures include other processes and should not be attributed to the bot.

Separately from the snapshot above, the owner's approximate observations of this server put overall RAM usage in different configurations at:

| Server configuration | Overall RAM usage |
| --- | --- |
| Windows | About 3–4 GB |
| Debian without a graphical desktop | About 1.5 GB |
| Debian with a running graphical desktop | About 2 GB |

These figures cover the entire system, including running services and applications. For the bot process itself, about 50 MB RAM is a reference point, as in the snapshot above; actual usage depends on workload and environment and need not match across operating systems.

The local GPU is not used for LLM inference. Monitoring covers accessible disk volumes and their combined capacity. GPU load and temperatures appear only when exposed by the OS or available drivers; no LibreHardwareMonitor or separate sensor service is required. The supplied snapshot had no usable CPU/GPU/RAM temperature readings.

The snapshot above comes from the earlier Windows deployment. On Debian/Linux, each `/server` request collects a fresh report with the measurement time, distribution and kernel names, CPU, memory, disks, network and uptime. Hardware is identified through `/proc` and `/sys`; an installed `lspci` provides more specific GPU names. NVIDIA is queried through an available `nvidia-smi`, and AMD through available driver metrics in sysfs. Temperatures are read through psutil. A missing or inaccessible sensor does not mean zero load: unavailable readings are explicitly marked. The bot does not require additional drivers, monitoring services or root privileges to operate.

## Repository layout

| Path | Purpose |
| --- | --- |
| `bot/app.py` | Telegram handlers, response preparation and background tasks. |
| `bot/cloudflare_ai.py` | Model requests, credential selection, daily accounting and recovery. |
| `bot/storage.py` | SQLite history and reply context. |
| `bot/output_guard.py` | Checks for copied fragments and metadata in generated output. |
| `bot/telegram_request.py` | Bounded retries for connection failures before Telegram requests are sent. |
| `bot/server_info.py` | Process and host diagnostics. |
| `bot/dashboard.py` | Linux terminal dashboard, resource metrics and log display. |
| `config/*.example.txt` | Prompt templates distributed with the project. |
| `.env.example` | Environment configuration template. |
| `scripts/setup_project.py` | Shared setup logic used by `setup.bat` and `setup.sh`. |
| `scripts/run_terminal.sh` | Launches the bot from the Linux shortcut and keeps startup errors visible. |
| `service.sh`, `scripts/manage_service.py` | Installs and manages the systemd user service with automatic startup without a desktop. |
| `scripts/background_terminal.sh` | Starts the background service from a separate shortcut and opens its logs. |
| `run.desktop` | Local Linux shortcut generated by setup; excluded from the repository. |
| `run.*` / `stop.*` | Platform-specific launch and stop scripts. |
| `tests/` | Local tests with simulated API responses. |
| `assets/forreadme/` | README images. |
| `data/` / `.venv/` | Runtime data and dependencies created locally. |
| `logs/` | Full dashboard logs and their backups; excluded from the repository. |

## Troubleshooting and maintenance

| Symptom | What to check |
| --- | --- |
| Python is not found | Install Python 3.11+, enable the launcher/PATH on Windows and rerun setup. |
| `.venv` is incompatible or damaged | Stop the bot, move the old `.venv` aside and create a new one with setup on this computer. |
| Startup rejects a group | Check the negative group ID, bot membership and permission to receive all group messages. |
| Cloudflare authentication or model error | Run `/workers` in the owner's private chat; check the token, account, permissions and model availability. |
| Network timeout or disconnection | Check connectivity to Telegram and Cloudflare. Safe Telegram connection failures are retried up to three times; uncertain delivery is not blindly repeated. |
| GPU load or temperatures are unavailable | The OS or driver does not expose the corresponding sensor; this does not prevent the bot from working. |
| The Linux dashboard does not appear | Use an interactive terminal without `--plain` or output redirection; widen the window. Check the appearance with `./run.sh --demo`. |
| The shortcut does not launch or the project was moved | Rerun `sh setup.sh` and allow launching `run.desktop` in your file manager. |

Before updating dependencies, stop the bot and rerun setup. Restart after code or `.env` changes. Avoid running multiple instances with the same Telegram token.

## Local checks

Run tests from the project directory after setup. API responses are simulated; these checks do not start the real bot, send Telegram messages or spend model quota. On Linux, tests also check the dashboard in a pseudo-terminal, resizing, Ctrl+C, resource calculations and startup/shutdown scripts using test processes.

**Windows:**

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

**macOS / Linux:**

```sh
.venv/bin/python -m unittest discover -s tests -v
```
