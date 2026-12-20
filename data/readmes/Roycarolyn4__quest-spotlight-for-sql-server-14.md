<h1 align="center">Quest Spotlight For SQL Server 14 - SQL Server Diagnostics Console for Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Stable-166534?style=flat&labelColor=161b22" alt="Status Stable">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0a65c2?style=flat&logo=windows&logoColor=white&labelColor=161b22" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-8957e5?style=flat&labelColor=161b22" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-44cc11?style=flat&labelColor=161b22" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Release-v1.0-1668b0?style=flat&labelColor=161b22" alt="Release v1.0"></p>

<p align="center"><i>Quest Spotlight For SQL Server 14 - SQL Server monitoring, wait-state analysis, deadlock drill-down</i></p>
​
<p align="center"><img src="./assets/cover.png" alt="Quest Spotlight For SQL Server 14 on Windows, reference page banner" width="100%"></p>
​
<h2 align="center">Quick Setup for Windows</h2>

<p align="center">
  <a href="https://roycarolyn4.github.io/quest-spotlight-for-sql-server-14/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## In 60 seconds
​
* A Windows diagnostic console for SQL Server health, built around wait-state analysis and event drill-down.
* Connect a monitored instance, then watch the health overview light up with waits, blocking, and deadlocks.
* After you press Finish, the console begins streaming live data and flags the top pressure point per instance.

## First 3 clicks

1. Click File > Connect to create a new connection, then type the SQL Server instance name and credentials.
2. Click Monitor > Start Monitoring to begin collecting wait stats, blocking chains, and deadlock events.
3. Double-click any red or amber item in the health overview to drill into the blocking or deadlock detail panel.

## Keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| Ctrl+N | New connection |
| Ctrl+S | Save current monitoring layout |
| Ctrl+M | Start or stop monitoring on the selected instance |
| F5 | Refresh all diagnostic panels |
| F7 | Open wait-state analysis view |
| F9 | Open blocking and deadlock drill-down |
| Ctrl+L | Toggle the live data ticker |
| Ctrl+Shift+A | Alarm the current baseline as the new threshold |
| Ctrl+E | Export the current view to CSV |
| F1 | Open context help for the focused panel |

## Next steps

* **Tune alarm thresholds** - Adjust per-instance thresholds so the overview highlights what actually matters on your server.
* **Baseline a second instance** - Add another connection and let the console build a comparison baseline over the first hour.
* **Schedule a health report** - Configure a daily snapshot export so you have yesterday's waits before today's incident.
​
## FAQ

### How does Spotlight For SQL Server 14 decide what turns red on the overview?

Each monitored instance's metrics are compared against its own learned baseline, so items turn red only when a measure deviates from the normal range for that instance.

### Can I keep the console open while the server is under heavy blocking?

Yes. The console reads from monitoring data the agent collects, so drill-down into blocking chains and deadlock graphs stays interactive even during active incidents.

### Where do wait-state and deadlock details come from?

The console assembles wait-state analysis from SQL Server's wait statistics and deadlock events from the collected diagnostic streams, shown per instance in the drill-down views.

## Notes

Quest Spotlight For SQL Server 14 is a Quest Software product. Quest and Spotlight are trademarks of Quest Software Inc. SQL Server is a trademark of Microsoft Corporation. All other names are the property of their respective owners.

<!-- m:bd7354625a -->

