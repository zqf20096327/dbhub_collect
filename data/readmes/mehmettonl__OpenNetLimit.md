# OpenNetLimit

See which apps use your connection. Set the limits that matter.

## Table of contents

- [Overview](#overview)
- [Installation](#installation)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)

## Overview

OpenNetLimit shows how much bandwidth each Windows app is using and lets you cap or block any of them. It runs locally, keeps traffic history in SQLite and enforces limits through WinDivert. It works alongside your firewall and does not replace it.

- **Live traffic:** current download and upload rates for each active process, plus a rolling connection chart.
- **Per-app control:** separate download and upload ceilings, blocking rules, wildcard paths and protocol filters.
- **Whole-PC limit:** one cap shared by all apps, on internet traffic only unless you add the local network.
- **Usage history:** hourly or daily charts backed by a local database, with quotas and threshold alerts.
- **Repeatable rules:** schedules, app groups, import and export, and a scriptable command-line client.
- **Local automation:** a loopback REST API with keyed mutations and an explicit opt-in for remote access.
- **Private defaults:** rules and history stay on the PC. VirusTotal, GeoIP, webhooks and remote access stay off until configured.

## Installation

Download the latest build from the [releases page](https://github.com/SysAdminDoc/OpenNetLimit/releases/latest). Both downloads are self-contained Windows x64 builds, so you don't need to install .NET. Each has a SHA-256 checksum file beside it.

1. Run `OpenNetLimit-v1.1.0-setup-win-x64.exe` and accept the administrator prompt. It sets up the service and a Start menu entry.
2. Open OpenNetLimit from the Start menu.
3. Right-click an application in the traffic list to set or remove its limit.

The service starts with Windows. Uninstall it from Settings > Apps. Your rules and traffic history in `%ProgramData%\OpenNetLimit` stay where they are.

To use the ZIP instead, extract it to a permanent folder, run `./Install-Service.ps1` from an Administrator PowerShell window in that folder, then launch `OpenNetLimit.UI.exe`. `./Uninstall-Service.ps1` removes the service.

**Update check.** Once a day the app asks GitHub whether a newer release exists. If one does, a status bar button links to it. Nothing is downloaded. The **Updates** button turns the check off, and setting `OPENNETLIMIT_NO_UPDATE_CHECK=1` turns it off for every user on a managed PC.

**Driver trust.** OpenNetLimit loads the signed WinDivert kernel driver, so the service needs administrator rights. Some security products flag WinDivert because it is a dual-use network driver. Read the [driver trust and enterprise deployment notes](docs/enterprise-driver-deployment.md) before approving it on a managed PC. If antivirus quarantines `WinDivert64.sys`, the service won't start and its error names the folder the file belongs in. Restore the file, allow it and restart the service.

## Usage

**Limit an application.** Right-click a process in the live traffic table, choose **Set Bandwidth Limit**, enter either limit in KB/s and select **OK**. The rule applies at once and survives app restarts. System-critical Windows processes are never limited. Windows services that run inside `svchost.exe` are listed separately, like `svchost (BITS)`, and a limit follows the service if Windows moves it. Services Windows needs to stay online, such as DNS, DHCP, RPC and the firewall, are never limited.

**Limit the whole PC.** On the **Real-time** tab, use the **Whole-PC limit** card and select **Change**. Enter download and upload speeds in KB/s. A 0 leaves that direction uncapped, and 0 in both turns the limit off. Only internet traffic counts by default. Check **Count local network traffic too** to include the local network. Changing it needs the app running as administrator.

**Manage rules and alerts.** The **Rules** tab lists every rule the service applies. **Add rule** lets you pick an app by name or full path, or a Windows service by short name (`BITS`, `DoSvc`, `wuauserv`), then limit or block it. Rules can be restricted to hours and days, or given a daily, weekly or monthly data cap. **Export** saves rules to a JSON file and **Import** loads one. Import also reads the `rules.json` the service keeps in `%ProgramData%\OpenNetLimit`.

**Check traffic history.** Open **History**, choose a process or keep **All**, then switch between hourly and daily totals. Data is stored in `%ProgramData%\OpenNetLimit\traffic.db`.

**Pause for games.** Some kernel anti-cheat systems, including Riot Vanguard and Call of Duty's Ricochet, won't run while a packet driver is loaded. Right-click the tray icon and choose **Pause for games** to stop filtering and unload the WinDivert driver. Choose **Resume** when you're done. Check **Stay paused after restart** to keep the pause through reboots.

**Command line.**

```powershell
./onl.exe status
./onl.exe snapshot
./onl.exe rules add --process steam.exe --download 8192 --upload 1024
./onl.exe rules add --service DoSvc --download 1024
./onl.exe stats top --days 7 --limit 10
./onl.exe pc-limit set --download 1024
./onl.exe selftest
./onl.exe pause --stay-paused
./
