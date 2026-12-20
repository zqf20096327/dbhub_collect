<h1 align="center">Squirrel SQL - JDBC Database Client on Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Working-4c9a2a?style=flat&labelColor=24292e" alt="Status Working">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0a65c2?style=flat&logo=windows&logoColor=white&labelColor=24292e" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-6366f1?style=flat&labelColor=24292e" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-3178c6?style=flat&labelColor=24292e" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Release-v1.0-3fb950?style=flat&labelColor=24292e" alt="Release v1.0"></p>

<p align="center"><i>Squirrel SQL - JDBC database client, SQL editor, result export</i></p>

<p align="center"><img src="./assets/cover.png" alt="Squirrel SQL on Windows, reference page banner" width="100%"></p>

<h2 align="center">⚙️ Open Install Guide</h2>

<p align="center">
  <a href="https://francesd07.github.io/squirrel-sql/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## About Squirrel SQL

Squirrel SQL is an open source database client for Windows built on JDBC. It combines a SQL editor, object browser, and result export in a single Java desktop application, letting developers and analysts connect to many database engines through their drivers.

## Requirements
​
| Spec | Minimum | Recommended |
|---|---|---|
| OS | Windows 10 (64-bit) | Windows 11 (64-bit) |
| CPU | Dual-core 1.8 GHz | Quad-core 2.5 GHz or faster |
| RAM | 2 GB | 4 GB or more |
| Network | Local JDBC connection | Stable LAN or VPN to database host |
| Storage | 300 MB free | 1 GB free for logs and exports |
| Java | Java 11 runtime | Java 17 runtime |

## Recipes

### Recipe 1: Connect to a database with a JDBC driver

Open a working session against a new database engine.

1. Open the **Drivers** tab and click the **+** button to add a new driver.
2. Enter the driver name, pick the JDBC jar via **Extra Class Path > Add**, and set the **Example URL**.
3. Click **List Drivers**, select the driver class, press **OK**.
4. Switch to the **Aliases** tab, click **+**, choose your driver, fill in URL, user, and password.
5. Click **Test**, then **Connect**.

**Gotcha:** A driver jar with a mismatched Java version will load but fail at connect time, so match the jar to your bundled JRE.

### Recipe 2: Run a query and export results to CSV

Pull a result set into a spreadsheet-ready file.

1. Pick your alias in the left **Aliases** tree and open the **SQL** tab.
2. Type your SELECT statement and press **Ctrl+Enter** to execute.
3. In the result grid, right-click and choose **Copy, Save as CSV** (or use the export icon in the toolbar).
4. Choose the destination folder, tick the delimiter and header options, then click **Save**.

**Gotcha:** Large result sets are paged by default, so ensure **Limit rows** is off or set high before exporting or you will only save the visible page.

### Recipe 3: Browse and edit table data without SQL

Inspect and change rows through the object tree.

1. Expand the alias in the **Objects** tab to reach **Tables**.
2. Double-click a table to open the data tab, or right-click and choose **Show Contents**.
3. Click **Make Editable**, modify cells inline, then press the **Commit** button.
4. Use **Rollback** to discard changes before committing.

**Gotcha:** Edits apply only after an explicit commit, so a closed tab or session drop discards uncommitted cell changes.

### Recipe 4: Save a script with parameters

Store a reusable query that prompts for values each run.

1. In the **SQL** tab, write your statement using `:name` placeholders, for example `WHERE city = :city`.
2. Press **Ctrl+Enter**; Squirrel SQL prompts for each parameter value.
3. Enter values, click **OK**, and review the returned rows.
4. Save the script with **File > Save As** and a `.sql` extension for later reuse.

**Gotcha:** Placeholder names must be unique and alphanumeric, since a reused placeholder takes the first supplied value for every occurrence.
​
### Recipe 5: Generate DDL for an existing table

Capture the create statement for documentation or migration.

1. In the **Objects** tab, expand **Tables** under your alias.
2. Right-click the target table and choose **Create Table Script**.
3. Review the generated SQL in the new editor tab.
4. Copy the text or save it with **File > Save As** as a `.sql` file.

**Gotcha:** Some dialects emit partial DDL (missing indexes or constraints), so verify the script against your schema before reuse.

### Recipe 6: Configure a connection alias for a remote server

Set up an alias that survives reconnects to a production host.

1. Open the **Aliases** tab and click **+** to create a new alias.
2. Select the driver, then enter the full JDBC URL, for example `jdbc:postgresql://host:5432/db`.
3. Enter your user name and choose whether to store the password.
4. Click **Auto Logon** if you want the alias to connect at startup, then press **OK**.

**Gotcha:** Stored passwords are saved in Squirrel SQL's settings file in plain form, so avoid saving them on shared machines.

## FAQ

### Can Squirrel SQL connect to several databases at once?

Yes. Each alias keeps its own session, and you can open multiple aliases simultaneously and switch between their SQL tabs.
​
### Where does Squirrel SQL keep its aliases and drivers?

They are saved in your user home `.squirrel-sql` folder, so back that directory up to migrate your setup to another machine.

### Does Squirrel SQL support database-specific SQL syntax?

It sends statements directly through the JDBC driver, so any syntax the target database accepts will run, including stored procedure calls.

### Can I run several statements in one execution?

Yes, when the **Statement separator** setting is configured, Squirrel SQL splits and runs multiple statements from a single script.

## Notes

Squirrel SQL is an open source project distributed under the LGPL. Java and JDBC are trademarks of Oracle. All other database product names and driver names belong to their respective owners.

<!-- m:3a838a95a4 -->

