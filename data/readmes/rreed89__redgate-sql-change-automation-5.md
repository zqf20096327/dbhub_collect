<h1 align="center">Redgate SQL Change Automation 5 - Database Deployment Tool for Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Active-3fb950?style=flat&labelColor=1f2328" alt="Status Active">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-2563eb?style=flat&logo=windows&logoColor=white&labelColor=1f2328" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-7c3aed?style=flat&labelColor=1f2328" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-2563eb?style=flat&labelColor=1f2328" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Release-v1.0-0a7ea4?style=flat&labelColor=1f2328" alt="Release v1.0"></p>

<p align="center"><i>Redgate SQL Change Automation 5 - database migrations, schema version control, drift detection</i></p>

<p align="center"><img src="./assets/cover.png" alt="Redgate SQL Change Automation 5 on Windows, reference page banner" width="100%"></p>

<h2 align="center">One-Click Setup</h2>

<p align="center">
  <a href="https://rreed89.github.io/redgate-sql-change-automation-5/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## In 60 seconds

* SQL Change Automation 5 is a database deployment tool for version-controlled SQL Server schema changes.
* You point it at a database and a version control repo to generate migration scripts.
* After you build or release, it compares the target schema and reports any drift.

## First 3 clicks

1. Click **File > New Project** and pick the SQL Server source you want to version.
2. Click **Baseline** to snapshot the current schema into your repository.
3. Press **F5** to build the project and generate the deployment migration script.

## Keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| Ctrl+N | New project |
| Ctrl+O | Open project |
| Ctrl+S | Save project |
| Ctrl+Shift+B | Build project |
| F5 | Build and generate migration script |
| Ctrl+R | Refresh schema comparison |
| Ctrl+D | Show drift report |
| Ctrl+Shift+D | Deploy to target database |
| Ctrl+, | Open options |
| F1 | Open help |
​
## Next steps

* **Set up a release pipeline** - wire the project into your CI build to generate migration scripts automatically.
* **Enable drift detection** - schedule a comparison against production so schema changes are flagged early.
* **Add a second target** - configure a separate connection profile for staging and production environments.

## FAQ

### How does SQL Change Automation 5 detect schema drift?
It compares the live database against the version-controlled schema and lists differences in a drift report, which you can review before deploying.

### Can I deploy migrations to more than one environment?
Yes. Each target is a separate connection profile, so you can build once and deploy the same migration script to staging, then production.

### What happens to data during a deployment?
Migration scripts handle schema changes; data-preserving changes use the generated migrations. Review the script before pressing Deploy to confirm the order.

## Notes
​
Redgate SQL Change Automation is a trademark of Redgate Software Ltd. SQL Server is a trademark of Microsoft Corporation. This page is an independent quick-start reference and is not affiliated with or endorsed by Redgate.

<!-- m:a17e725e5a -->

