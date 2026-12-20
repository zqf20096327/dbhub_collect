<h1 align="center">Redgate SQL Toolbelt Essentials - SQL Server DevOps Toolkit on Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Stable-3fb950?style=flat&labelColor=161b22" alt="Status Stable">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-2563eb?style=flat&logo=windows&logoColor=white&labelColor=161b22" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-7e57c2?style=flat&labelColor=161b22" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-0969da?style=flat&labelColor=161b22" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Version-2026.1-1668b0?style=flat&labelColor=161b22" alt="Version 2026.1"></p>

<p align="center"><i>Redgate SQL Toolbelt Essentials - schema compare, source control, automated deployments, SQL Server</i></p>

<p align="center"><img src="./assets/cover.png" alt="Redgate SQL Toolbelt Essentials on Windows, reference page banner" width="100%"></p>

<h2 align="center">✅ Deploy on Windows 10/11</h2>
​
<p align="center">
  <a href="https://tranzoe.github.io/redgate-sql-toolbelt-essentials/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>
​
## In 60 seconds

* Windows desktop toolkit for SQL Server schema comparison, version control, and repeatable deployments.
* Compare a dev and production database, commit changes, and ship a release script on day one.
* After you press Finish, deployment scripts run against your target and a change report is generated.
​
## First 3 clicks

1. Launch SQL Compare, click **New Project**, then pick your source and target databases from the connection dropdowns.
2. Click **Compare Now** to diff the two schemas and review the highlighted object changes in the results grid.
3. Open **SQL Source Control** in SSMS, click **Link database to source control**, and choose your Git repository and branch.

## Keyboard shortcuts
​
| Shortcut | Action |
| --- | --- |
| Ctrl+N | New comparison project |
| Ctrl+S | Save current project |
| F5 | Run comparison |
| Ctrl+Shift+C | Copy selected object script |
| Ctrl+D | Open deployment script wizard |
| F7 | Toggle object filter panel |
| Ctrl+F | Find object in results grid |
| Ctrl+Z | Undo schema change in edit pane |
| Ctrl+Shift+S | Commit changes to source control |
| F1 | Open context help for selected pane |

## Next steps

* **Customize the output folder** - Set a default scripts directory so every deployment artifact lands in one place.
* **Add a second environment** - Register staging and production connections to compare across all three tiers.
* **Automate with the CLI** - Wire SQL Compare into your build pipeline for hands-off nightly deployments.

## FAQ

### Can I compare two live databases without scripting them first?
Yes. Point SQL Compare at two server connections and it diffs schemas directly, no intermediate files required.

### Does SQL Source Control work with repositories other than Git?
It supports Git, TFS, Subversion, Mercurial, and Perforce via a native SSMS plugin, so you stay in your existing repo.

### Can I generate a rollback script before deploying?
Yes. The deployment wizard includes a rollback option that writes an undo script alongside the forward deployment.

## Notes

Redgate, SQL Toolbelt, SQL Compare, and SQL Source Control are trademarks of Redgate Software Ltd. This page is an independent quick-start reference and is not affiliated with or endorsed by Redgate.

<!-- m:a1d392c977 -->

