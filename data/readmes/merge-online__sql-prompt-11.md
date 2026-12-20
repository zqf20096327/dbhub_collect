<h1 align="center">SQL Prompt 11 - T-SQL Code Completion and Formatting for Windows 10/11</h1>
​
<p align="center"><img src="https://img.shields.io/badge/Status-Active-4c9a2a?style=flat&labelColor=1f2328" alt="Status Active">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0969da?style=flat&logo=windows&logoColor=white&labelColor=1f2328" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-7c3aed?style=flat&labelColor=1f2328" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-1668b0?style=flat&labelColor=1f2328" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Version-2026.1-2563eb?style=flat&labelColor=1f2328" alt="Version 2026.1"></p>
​
<p align="center"><i>SQL Prompt 11 - T-SQL autocomplete, SQL formatter, code snippets, SSMS add-in</i></p>

<p align="center"><img src="./assets/cover.png" alt="SQL Prompt 11 on Windows, reference page banner" width="100%"></p>

<h2 align="center">🛠️ Get Started on Windows</h2>

<p align="center">
  <a href="https://merge-online.github.io/sql-prompt-11/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## In 60 seconds

* SQL Prompt 11 is a T-SQL code completion and formatting add-in for SQL Server Management Studio.
* On day one you write queries in SSMS while the suggestion engine ranks candidates by context.
* After you finish setup, SSMS restarts with the Prompt menu and completion popups active.

## First 3 clicks

1. Launch SQL Server Management Studio and connect to a server, then open a new query window with Ctrl+N.
2. Start typing `SEL` and press Tab when the ranked suggestion list highlights `SELECT`.
3. Select an existing script, then click SQL Prompt > Format SQL to reformat it in place.

## Keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| Ctrl+Space | Trigger suggestion list manually |
| Tab | Accept the highlighted candidate |
| Ctrl+Shift+D | Open the Format SQL dialog |
| Ctrl+Shift+F | Format the entire current script |
| Ctrl+Shift+Y | Format only the selected text |
| Ctrl+Shift+Q | Open the suggestion and completion settings |
| Ctrl+J | Insert a snippet from the snippet list |
| Ctrl+Shift+R | Refresh the suggestion cache for the database |
| Ctrl+K, Ctrl+X | Open the action list for the current object |
| Ctrl+Shift+E | Show the candidate explanation pane |

## Next steps
​
* **Customize formatting styles** - Open SQL Prompt > Options > Formatting to change keyword casing, indent size, and comma placement.
* **Enable snippet expansion** - Browse SQL Prompt > Snippet Manager and add your own reusable T-SQL templates.
* **Configure suggestion ranking** - Adjust the candidate order in Options > Suggestions so frequently used objects rank first.
​
## FAQ

### Why do I not see the suggestion popup while typing?
Make sure the query window has focus and that SQL Prompt is enabled under the SQL Prompt menu; toggle it off and on to restart the suggestion engine.

### Can I reformat a script without running it?
Yes, select the code and use SQL Prompt > Format SQL, which rewrites the text in place without executing anything.

### How do I stop suggestions from appearing in a specific database?
Add the database to the exclusion list under Options > Suggestions so the completion engine skips its objects.

## Notes

SQL Prompt is a product of Red Gate Software. SQL Server, SQL Server Management Studio, and Windows are trademarks of Microsoft Corporation. All other names are the property of their respective owners.

<!-- m:9d32973b4d -->
