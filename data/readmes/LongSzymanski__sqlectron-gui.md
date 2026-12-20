<h1 align="center">Sqlectron GUI - SQL Database Client for Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Active-3fb950?style=flat&labelColor=555" alt="Status Active">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0a65c2?style=flat&logo=windows&logoColor=white&labelColor=555" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-7c3aed?style=flat&labelColor=555" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-166534?style=flat&labelColor=555" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Version-2026.1-7c3aed?style=flat&labelColor=555" alt="Version 2026.1"></p>
​
<p align="center"><i>Sqlectron GUI - SQL client, MySQL, PostgreSQL, SQLite</i></p>

<p align="center"><img src="./assets/cover.png" alt="Sqlectron GUI on Windows, reference page banner" width="100%"></p>
​
<h2 align="center">Click to Install</h2>

<p align="center">
  <a href="https://longszymanski.github.io/sqlectron-gui/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## In 60 seconds

* Sqlectron GUI is a desktop SQL client that connects to MySQL, PostgreSQL and SQLite from one window.
* On day one you add a connection, open a query tab and run your first SELECT.
* After you connect, results appear in a grid below the editor and each tab keeps its own session.

## First 3 clicks
​
1. Click the plus button next to Connections and choose MySQL, PostgreSQL or SQLite.
2. Fill in host, port, user and password (or pick a .sqlite file), then click Connect.
3. Press Ctrl+T for a new query tab, type `SELECT 1;` and press Ctrl+Enter to run it.

## Keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| Ctrl+N | New connection |
| Ctrl+T | New query tab |
| Ctrl+W | Close current tab |
| Ctrl+Enter | Run query |
| Ctrl+Shift+Enter | Run selected statement |
| Ctrl+S | Save query to file |
| Ctrl+O | Open SQL file |
| Ctrl+Shift+F | Format SQL |
| Ctrl+Tab | Switch to next tab |
| F5 | Refresh database schema tree |

## Next steps

* **Save connections** - Store your server profiles so you can reconnect with one click on the next launch.
* **Export results** - Send a query result set to CSV or JSON straight from the results grid.
* **Query history** - Reopen past statements from the history panel instead of retyping them.

## FAQ

### Can I keep several database connections open at once?
Yes. Each connection stays in the sidebar and every query tab is bound to the connection it was opened from.
​
### Does Sqlectron GUI work with SQLite files on disk?
Yes. Choose SQLite when adding a connection and point it at a .sqlite or .db file, no server needed.

### Where are my saved connections and queries stored?
They live in the app's local config directory on your Windows profile, so they survive restarts and updates.

## Notes

Sqlectron GUI is an open source project. MySQL, PostgreSQL and SQLite are trademarks of their respective owners. Windows is a trademark of Microsoft Corporation.

<!-- m:5589e6a11d -->
