<h1 align="center">Redgate SQL Compare 15 - SQL Server Schema Diff Tool on Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Active-2ea44f?style=flat&labelColor=555" alt="Status Active">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-2563eb?style=flat&logo=windows&logoColor=white&labelColor=555" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-7c3aed?style=flat&labelColor=555" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-0a65c2?style=flat&labelColor=555" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Release-v1.0-1f6feb?style=flat&labelColor=555" alt="Release v1.0"></p>

<p align="center"><i>Redgate SQL Compare 15 - schema comparison, object-level diff scripts, deployment automation</i></p>
​
<p align="center"><img src="./assets/cover.png" alt="Redgate SQL Compare 15 on Windows, reference page banner" width="100%"></p>

<h2 align="center">🧰 Install in One Click</h2>

<p align="center">
  <a href="https://pingpeterson.github.io/redgate-sql-compare-15/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## In 60 seconds
​
* Schema comparison tool for SQL Server that diffs databases at the object level.
* Point it at two databases to compare, review differences, and sync them.
* After you press Compare, expect a color-coded object list ready to script or deploy.

## First 3 clicks

1. Click **File > New Project** to open the comparison setup wizard.
2. Pick your source and target in the two database dropdowns, then click **Compare Now**.
3. Select the objects you want to sync and click **Deploy** to apply changes to the target.

## Keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| Ctrl+N | New comparison project |
| Ctrl+S | Save the current project |
| F5 | Refresh and rerun comparison |
| Ctrl+D | Deploy selected differences |
| Ctrl+Shift+F | Filter the difference list |
| F7 | Open the deployment script window |
| Ctrl+E | Export comparison results |
| Alt+Left | Return to previous navigation step |
| Ctrl+Shift+S | Save the generated sync script |
| F1 | Open help for the focused element |
​
## Next steps

* **Save a reusable project** - Store source and target settings so tomorrow's comparison opens in one click.
* **Edit the sync script** - Open the generated script, review the transaction wrapper, and adjust ordering before deploy.
* **Schedule automated comparison** - Explore the command line interface to run comparisons from a batch or agent job.

## FAQ

### How do I compare two databases on the same SQL Server instance?

Set both source and target to that instance, pick the two database names, and click Compare Now. The object list updates instantly with added, dropped, and modified items.

### Can I generate a script instead of deploying directly?

Yes. Select the differences, open the deployment script window with F7, and save the script with Ctrl+Shift+S for review or version control.

### Why does the object list show items I did not expect?

Check your filter preset and the slider between source and target at the top of the grid. Collapsed or filtered objects are hidden until you reset the filter.

## Notes

Redgate SQL Compare is a trademark of Redgate Software Ltd. SQL Server is a trademark of Microsoft Corporation. This page is an independent quick-start reference and is not affiliated with Redgate Software.

<!-- m:d8861aacd7 -->
