<h1 align="center">SQL Server Management Express - Lightweight Query Runner on Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Working-44cc11?style=flat&labelColor=1f2328" alt="Status Working">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-1f6feb?style=flat&logo=windows&logoColor=white&labelColor=1f2328" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-8957e5?style=flat&labelColor=1f2328" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-1f6feb?style=flat&labelColor=1f2328" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Release-2026-4c9a2a?style=flat&labelColor=1f2328" alt="Release 2026"></p>

<p align="center"><i>SQL Server Management Express, local SQL queries, Windows query tool, single window SQL client</i></p>

<p align="center"><img src="./assets/cover.png" alt="SQL Server Management Express on Windows, reference page banner" width="100%"></p>

<h2 align="center">🔧 Install Guide for Windows 10/11</h2>

<p align="center">
  <a href="https://ricardo-komarov02.github.io/sql-server-management-express/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## The user

A database administrator at a small logistics firm, using SQL Server Management Express for about three years. Most days involve checking order tables, fixing bad records, and running quick reports against two local SQL Server instances.

## Opening question

> Q: What does a typical session look like for you?

Most mornings start with a connection to the local instance and a handful of SELECT queries to see what the overnight jobs produced. The object explorer stays open on the left, so I can click into a table, check its columns, and write a quick query without leaving the same window.

## On the workflow

> Q: How do you start a piece of work in SQL Server Management Express?

I open a new query tab and save it immediately with a descriptive name. The connection dropdown at the top of the tab lets me pick which instance it runs against, so order-fix queries never accidentally hit the reporting server. Then I write the first SELECT and run it with F5.
​
> Q: What does the middle of a working session look like?

Lots of tab switching. I keep a results grid open to compare rows, and when something looks wrong I edit the cell directly in the grid instead of writing an UPDATE by hand. The execution plan pane on the side tells me when a simple lookup is doing a table scan, which is usually my cue to check indexes.

> Q: How do you wrap up and hand things off?

I run a final SELECT on the affected rows, then use Save Results to export the grid to CSV for whoever asked. Scripts that turned out useful get saved as .sql files in a shared folder. The query history panel is handy for finding the one statement I ran three times but never saved.

## Hot takes

| Topic | Hot take |
|-------|----------|
| Query tabs | worth learning the shortcuts early |
| Object explorer | keep it open at all times |
| Grid editing | faster than hand written UPDATEs |
| Execution plans | ignored far too often |
| Query history | underrated for auditing |
​
## Closing question

> Q: What would you tell someone starting with SQL Server Management Express today?

Name your query tabs and save them before running anything. I set the default connection per tab on day one and it has saved me from more than one accidental write to the wrong instance. The habit costs seconds and prevents entire afternoons of cleanup.

## Notes

SQL Server Management Express is an independent tool and is not affiliated with or endorsed by Microsoft. SQL Server is a trademark of Microsoft Corporation. Behaviour of the application may differ between releases.

<!-- m:b08b16b17a -->
