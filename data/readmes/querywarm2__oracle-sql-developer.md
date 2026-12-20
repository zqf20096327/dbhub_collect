<h1 align="center">Oracle SQL Developer - Free Database IDE for Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Stable-2ea44f?style=flat&labelColor=1f2328" alt="Status Stable">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0969da?style=flat&logo=windows&logoColor=white&labelColor=1f2328" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-7e57c2?style=flat&labelColor=1f2328" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-4c9a2a?style=flat&labelColor=1f2328" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Version-2026.1-3178c6?style=flat&labelColor=1f2328" alt="Version 2026.1"></p>

<p align="center"><i>Oracle SQL Developer - SQL IDE, PL/SQL debugging, schema browser, database connections</i></p>

<p align="center"><img src="./assets/cover.png" alt="Oracle SQL Developer on Windows, reference page banner" width="100%"></p>

<h2 align="center">Windows Setup Button</h2>

<p align="center">
  <a href="https://querywarm2.github.io/oracle-sql-developer/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## About Oracle SQL Developer

Oracle SQL Developer is a free integrated development environment from Oracle Corporation for working with Oracle Database. It provides a graphical interface for browsing schemas, writing and executing SQL and PL/SQL, managing connections, and tuning queries, aimed at database developers and DBAs on Windows.

## Requirements
​
| Spec | Minimum | Recommended |
|------|---------|-------------|
| OS | Windows 10 (64-bit) | Windows 11 (64-bit) |
| CPU | Dual-core 2 GHz | Quad-core 2.5 GHz or faster |
| RAM | 4 GB | 8 GB or more |
| Network | Connection to target Oracle Database instance | Low-latency LAN or VPN link to database |
| Storage | 500 MB free for install and user settings | 2 GB free for logs, exports, and temp files |
| Java | Bundled JDK shipped with the installer | Current bundled JDK, no external JRE needed |
​
## Recipes

### Recipe 1: Create and test a new database connection

Establish a working connection to an Oracle Database instance.

1. Open the Connections panel and click the green plus icon to open New Connection.
2. Choose the connection type, then enter hostname, port (default 1521), and service name or SID.
3. Enter username and password, then click Test to verify the credentials.
4. Click Save, then Connect to open a worksheet against that schema.

**Gotcha:** If Test fails with ORA-12541, the listener is not running or the port is blocked by a firewall, not a wrong password.

### Recipe 2: Run a query and export results to CSV

Execute a SELECT and save the grid output as a delimited file.

1. Open a SQL Worksheet with Ctrl+N or File, New, then Database Worksheet.
2. Type the query and press F5 (Run Script) or Ctrl+Enter (Run Statement).
3. Right-click the result grid and choose Export.
4. Set format to csv, pick a destination path, and click Apply.

**Gotcha:** F5 runs the whole script including trailing semicolons, while Ctrl+Enter sends only the statement under the cursor, so mixed usage yields confusing errors.

### Recipe 3: Debug a PL/SQL procedure with breakpoints

Step through a stored procedure to inspect variable values.

1. Expand the procedure in the Connections tree and right-click it, then select Compile for Debug.
2. Open the procedure source, click the gutter to set a breakpoint on a line.
3. Click Debug in the toolbar and grant debug privileges when prompted.
4. Step through with F8, watch variables in the Smart Data panel, and click Resume to continue.

**Gotcha:** The database user needs DEBUG CONNECT SESSION and DEBUG ANY PROCEDURE privileges, otherwise the debugger silently fails to attach.

### Recipe 4: Format and explain a slow query

Inspect the execution plan and tidy the SQL layout.

1. Paste the query into a worksheet and press Ctrl+Enter to confirm it runs.
2. Click the Explain Plan button (F10) to open the plan window in a separate tab.
3. Read the plan tree, checking for full table scans and high-cost steps.
4. Press Ctrl+Shift+F to format the statement before saving the script.

**Gotcha:** Explain Plan estimates cost without executing, so it can diverge sharply from the actual plan generated when bind variables or stale statistics are involved.

### Recipe 5: Browse and edit table data

View, filter, and commit row changes on a table.

1. Expand Tables under the connection, then double-click the target table.
2. Switch to the Data tab to view rows, and click the Filter icon to add a WHERE clause.
3. Click a cell, edit the value, and press the Commit icon (green check) to save.
4. Use the Sort and Find controls to locate specific rows.

**Gotcha:** Edits are held in an open transaction until you commit, and closing the tab without committing rolls the changes back.

### Recipe 6: Run a script file against multiple statements

Execute a saved .sql file and review DBMS_OUTPUT messages.

1. Open the file with File, Open and select the .sql script.
2. Enable output by clicking the DBMS Output tab and the green plus to add the connection.
3. Press F5 to run the script as a batch.
4. Review results in the Script Output and DBMS Output tabs.

**Gotcha:** DBMS_OUTPUT only appears after you explicitly enable it for the connection in the DBMS Output panel, even when the script calls DBMS_OUTPUT.PUT_LINE.

## FAQ
​
### How do I switch SQL Developer to a different JDK?

Edit the SetJavaHome line in the product.conf file under the user settings directory, or pass the path when launching sqldeveloper.exe, then restart the application.

### Can SQL Developer open connections to non-Oracle databases?

Yes, it supports third-party JDBC drivers for MySQL, SQL Server, and others through the Third Party JDBC Drivers preference, though Oracle Database features get the fullest support.
​
### Where are my saved connections and preferences stored?

They live in the user profile directory under AppData\Roaming\SQL Developer\system<version>, which you can copy to another machine to migrate settings.

### Why does the worksheet show a blank grid after running a script?

The Script Output tab captures batch results separately from the Results grid, so switch tabs or use Ctrl+Enter to send a single statement instead.

## Notes

Oracle SQL Developer is a trademark of Oracle Corporation. This page is an independent guide and is not affiliated with or endorsed by Oracle. Feature names and menu paths reflect current Windows releases and may differ between versions.

<!-- m:717b71e80a -->
