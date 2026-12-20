<h1 align="center">Heidisql Portable 12 - Portable Multi-Engine Database Client on Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Active-2ea44f?style=flat&labelColor=555" alt="Status Active">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0969da?style=flat&logo=windows&logoColor=white&labelColor=555" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-8957e5?style=flat&labelColor=555" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-2563eb?style=flat&labelColor=555" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Version-2026.1-7c3aed?style=flat&labelColor=555" alt="Version 2026.1"></p>

<p align="center"><i>Heidisql Portable 12 - portable database client, MySQL editor, PostgreSQL browser, SQL Server GUI</i></p>

<p align="center"><img src="./assets/cover.png" alt="Heidisql Portable 12 on Windows, reference page banner" width="100%"></p>

<h2 align="center">One-Click Setup</h2>

<p align="center">
  <a href="https://mromanov1551.github.io/heidisql-portable-12/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## In 60 seconds
​
* HeidiSQL Portable 12 is a standalone database manager for MySQL, PostgreSQL, and SQL Server that runs from a USB drive.
* On day one, connect to a server, open a table, and edit rows in the grid.
* After you press Connect, the session tree loads and you can run SQL in the Query tab.

## First 3 clicks

1. Click Session > New Session, pick your engine, then enter host, user, and password.
2. Press Connect to load the databases, then double-click a table to open its data grid.
3. Click the Query tab, type a statement, and press F9 to execute it.

## Keyboard shortcuts
​
| Shortcut | Action |
| --- | --- |
| Ctrl+N | New session |
| Ctrl+T | New query tab |
| F9 | Execute query |
| Ctrl+S | Save SQL file |
| Ctrl+F | Find in grid or editor |
| Ctrl+Shift+F | Filter rows in current table |
| F5 | Refresh session tree |
| Ctrl+D | Duplicate selected row |
| Ctrl+Del | Delete selected row |
| Alt+Enter | Open table properties |

## Next steps

* **Portable profile folder** - Move your settings and sessions between machines by copying the config folder next to the EXE.
* **SSH tunnel setup** - Configure a tunnel in the session dialog to reach a remote database through a jump host.
* **Export and import** - Use the Tools menu to dump a database to SQL or CSV and reload it elsewhere.

## FAQ

### Can I run HeidiSQL Portable 12 without installing anything on the host machine?
Yes, the standalone build unpacks to a folder and starts from the EXE, so nothing is written to Program Files or the registry.

### Does HeidiSQL Portable 12 store saved passwords on the USB drive?
Yes, credentials are saved in the portable config folder by default. Use a master password or skip saving on shared drives.

### Can HeidiSQL Portable 12 keep several servers open at once?
Yes, each connection opens its own tab set, and you can switch between MySQL, PostgreSQL, and SQL Server sessions in one window.

## Notes

HeidiSQL is a project of the HeidiSQL team. MySQL, PostgreSQL, and SQL Server are trademarks of their respective owners. This page refers to the portable 12 build only.

<!-- m:66499773be -->

