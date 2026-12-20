<h1 align="center">Netdata - Real-Time Windows System Monitoring on Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Active-3fb950?style=flat&labelColor=555" alt="Status Active">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-1668b0?style=flat&logo=windows&logoColor=white&labelColor=555" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-6f42c1?style=flat&labelColor=555" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-3fb950?style=flat&labelColor=555" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Release-v1.0-2ea44f?style=flat&labelColor=555" alt="Release v1.0"></p>

<p align="center"><i>Netdata - real-time monitoring, Windows metrics, anomaly detection, system dashboard</i></p>

<p align="center"><img src="./assets/cover.png" alt="Netdata on Windows, reference page banner" width="100%"></p>

<h2 align="center">🔧 Setup and Launch</h2>
​
<p align="center">
  <a href="https://janetkumar06.github.io/netdata/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## About Netdata

Netdata is an open-source monitoring agent from Netdata Inc. that collects per-second metrics from Windows nodes and Linux servers, streams them to a live dashboard, and flags anomalies using built-in machine learning. It covers CPU, memory, disk, network, and process-level activity without external configuration.

## Requirements

| Spec | Minimum | Recommended |
|---|---|---|
| OS | Windows 10 version 1809 (64-bit) | Windows 11 22H2 or later |
| CPU | 2 cores | 4 cores or more |
| RAM | 2 GB | 4 GB (plus headroom for retention) |
| Network | Outbound HTTPS to the Netdata Cloud endpoint | Wired connection with 1 Gbps for parent streaming |
| Storage | 1 GB free for the local dbengine | 10 GB SSD for multi-day retention |
| Agent | Netdata Agent 2.x compiled for Windows | Latest stable release with Cloud connection enabled |
​
## Recipes

### Recipe 1: Install the Netdata Agent as a Windows service

Get the agent running persistently so metrics survive reboots.

1. Download the latest `netdata-installer-x64.exe` from the GitHub releases page.
2. Run the installer and accept the UAC prompt to allow service creation.
3. Choose the install directory and confirm the `Install as Windows service` checkbox.
4. After it finishes, open Services.msc and confirm `netdata` is listed and set to Automatic.

**Gotcha:** The service starts under the LocalSystem account, so any child processes it spawns inherit elevated rights.

### Recipe 2: Reach the local dashboard after installation

Open the per-second charts served on the loopback port.

1. Confirm the agent is running via `sc query netdata` in an elevated prompt.
2. Open a browser and go to `http://localhost:19999`.
3. If the page does not load, check the Windows Defender Firewall inbound rule for the netdata executable.
4. Use the left sidebar to drill into `system.cpu` and `mem.available`.

**Gotcha:** The default `bind to` is `localhost` only, so remote browsers on the LAN will not connect without editing `netdata.conf`.

### Recipe 3: Claim the node to your Netdata Cloud space

Attach the local agent to a Cloud account to view it from any browser.

1. On the dashboard, click `Sign in` and copy the claim token shown in the Cloud onboarding page.
2. Open an elevated PowerShell and run `netdata-claim.sh -token=<token> -rooms=<room-id> -url=https://app.netdata.cloud`.
3. Wait for the script to print `Node claimed successfully`.
4. Refresh the Cloud dashboard and confirm the node appears under the expected room.

**Gotcha:** Claiming requires outbound HTTPS to `app.netdata.cloud`; a proxy without `HTTPS_PROXY` set will stall the handshake.

### Recipe 4: Stream metrics to a parent node

Centralize several Windows and Linux agents on one parent for retention.

1. On the parent, edit `stream.conf` and create a section keyed by the API key you will hand out.
2. Set `enabled = yes` and `default memory mode = dbengine` in that section.
3. On the child, edit `stream.conf` and set `destination = <parent-ip>:19999` with the same API key.
4. Restart the `netdata` service on both nodes and confirm the child's charts render on the parent dashboard.

**Gotcha:** Clock skew between child and parent produces negative timestamp warnings; keep both nodes on a common NTP source.

### Recipe 5: Mute a noisy alert before it pages

Silence a specific alarm without disabling the whole health engine.

1. In the dashboard, click the bell icon and open the `Alerts` panel.
2. Find the firing alarm (for example `disk_space_usage`) and open its detail view.
3. Click `Silence` and pick a duration or a permanent scope for that chart instance.
4. Verify the alarm row shows the muted state and that notifications stop arriving.

**Gotcha:** A silence scoped to a chart instance does not cover a renamed disk or a new mount point that appears later.

### Recipe 6: Export a snapshot for an offline investigation

Capture the current state of all charts into a single file to share.

1. Open `http://localhost:19999` and click `Export snapshot` in the top menu.
2. Select the retention window (the last N minutes or hours) to include.
3. Save the downloaded `.snapshot` file locally; the size scales with the window.
4. Import it later via the `Import snapshot` menu item on any Netdata dashboard.

**Gotcha:** Snapshots are only readable by Netdata dashboards of a compatible version, so record the agent version alongside the file.

## FAQ

### How does the Windows agent differ from the Linux package?
The Windows build ships the same `netdata` core but omits Linux-only collectors such as cgroups and eBPF; it substitutes Windows perf counter collectors for CPU, memory, disk, and network.

### Can I run the agent on a server with no internet access?
Yes. Install offline, then leave the node unclaimed; the local dashboard at port 19999 keeps working, and streaming to a parent stays on the LAN if the parent is reachable.

### Which port does the dashboard use and can it be changed?
The default is 19999, configured under `[web]` in `netdata.conf`.

### Where does the agent store its database on Windows?
The dbengine files live under the install directory's `var\cache\netdata` folder; retention is set by `dbengine multihost disk space` in `netdata.conf`.

## Notes

Netdata is a trademark of Netdata Inc. The Windows agent is distributed by the Netdata project under GPLv3. Chart names, port defaults, and configuration keys are described as shipped in the 2.x series; verify against the release notes for your installed version.

<!-- m:7fda68d67a -->
