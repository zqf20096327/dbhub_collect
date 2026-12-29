# Execution Plan Viewer

This tool helps you efficiently analyze SQL Server execution plans of any size and complexity.

It's a full-featured GUI application with a lightweight extension for SSMS 22.

Parsing and rendering are in separate libraries, ready to embed in Windows apps and Linux web servers.

A convenient everyday replacement for SQL Sentry Plan Explorer and built-in SSMS plan viewer.

## Latest Version

You can download .zip file with the latest build of the master branch from [Releases](https://github.com/sergiisyrovatchenko/ExecutionPlanViewer/releases)

## Key Features

* Fast diagram even for execution plans with thousands of operators
* Estimated and actual plans from files, clipboard or directly from a server
* One-key jump to the heaviest operators, hot spots on a map of the plan
* Compact plan view that hides everything insignificant
* Cost, duration, CPU and I/O of every operator
* Warnings about spills, bad estimates, residual I/O, memory grants and more
* Statistics, I/O reads, waits, parameters and memory grants
* Missing indexes with ready-to-run scripts
* Side-by-side comparison of two plans
* Usage, duplicates and overlaps of existing indexes
* Heaviest procedures and queries from the plan cache
* Deadlock graphs with step-by-step playback
* T-SQL formatting and syntax highlighting
* Plan anonymization before sharing
* Native rendering with DirectWrite: crisp text, no GPU or browser required
* Export of a plan to an interactive web page, identical to the native diagram
* Extension for SSMS 22 that shows the same diagram in place of the built-in one
* Support for SQL Server 2008 R2 through 2025 and Azure SQL
* DevExpress-based UI with a fully customizable layout

## Screenshots

Arrows show how many rows were read and how many were really needed with color reveals bad estimates:

![Execution Plan Viewer - Top operator](Samples/Images/execution_plan_viewer_top_operator.png)

Duration, CPU and I/O reads under every operator, darker where heavier:

![Execution Plan Viewer - Duration, CPU, I/O](Samples/Images/execution_plan_viewer_cpu_io_duration_cost.png)

Compact plan hides everything that takes less than 1% of any resource:

![Execution Plan Viewer - Compact plan](Samples/Images/execution_plan_viewer_compact_plan.png)

Find the most expensive part of a huge plan at a glance and jump to it on the mini-map:

![Execution Plan Viewer - Hot spots](Samples/Images/execution_plan_viewer_hot_spots.png)

Tree map shows which operators take the most resources:

![Execution Plan Viewer - Heavy operators](Samples/Images/execution_plan_viewer_heavy_operators.png)

Tooltips show all details and highlight what caused a warning:

![Execution Plan Viewer - Tooltip](Samples/Images/execution_plan_viewer_tooltip.png)

Statements grid quickly shows which parts of the code are the most expensive:

![Execution Plan Viewer - Statements](Samples/Images/execution_plan_viewer_statements.png)

Overview compares the totals of all open plans in one table:

![Execution Plan Viewer - Overview](Samples/Images/execution_plan_viewer_overview.png)

Indexes panel finds unused, duplicated and overlapping indexes on the server:

![Execution Plan Viewer - Indexes](Samples/Images/execution_plan_viewer_indexes.png)

Compare two plans side by side, their statements are paired automatically:

![Execution Plan Viewer - Compare map](Samples/Images/execution_plan_viewer_compare_map.png)

Play the deadlock step by step, up to the victim:

![Execution Plan Viewer - Deadlock](Samples/Images/execution_plan_viewer_deadlock.png)

Connect to a server and get estimated or actual plans:

![Execution Plan Viewer - Server connect](Samples/Images/execution_plan_viewer_server_connect.png)

The same diagram is available right inside SSMS:

![Execution Plan Viewer - SSMS](Samples/Images/execution_plan_viewer_ssms.png)


## Integration into SSMS

`ExecutionPlan.SSMS` is an extension for SSMS 22. It shows the Execution plan tab and `.sqlplan` files in its own viewer.
Link on the status bar switches to the native one and back, and the next plans open in the one you chose.

Only the chosen viewer does any work, so long scripts and large plans open quickly.

Open in Execution Plan Viewer in the diagram's menu passes the plan to the desktop application, if it has been run on this computer at least once.

SSMS is not needed for the build: the required assemblies are in `ExecutionPlan.SSMS\Libs\`.

To install, update or `-Remove` the extension, close SSMS and run the script from the build folder:

```powershell
powershell -ExecutionPolicy Bypass -File InstallExtension.ps1
```

Microsoft does not support third-party extensions, so a future SSMS update may break it.

The native diagram is shown in that case.

## Performance tests

From opening a file to the finished picture, seconds:

| Plan | Size | ExecutionPlan.Viewer | ExecutionPlan.SSMS | Plan Explorer 2026 | SSMS 22 |
|---|---:|---:|---:|---:|---:|
| Example_01 | 75 KB | 0.25 | **0.16** | 1.2 | 0.20 |
| Example_02 | 2.3 MB | **0.25** | 0.36 | 1.4 | 0.72 |
| Example_03 | 1.6 MB | **0.25** | 0.41 | 1.1 | 0.80 |
| Example_04 | 20.4 MB | 0.32 | **0.17** | 7.0 | 0.82 |
| Example_Large | 24.1 MB | **0.45** | 0.67 | 4.4 | 26.1 |
| Example_Deep | 14.4 MB | 0.36 | **0.19** | 18.2 | crashes |

Memory added by the opened plan, MB:

| Plan | Size | ExecutionPlan.Viewer | ExecutionPlan.SSMS | Plan Explorer 2026 | SSMS 22 |
|---|---:|---:|---:|---:|---:|
| Example_01 | 75 KB | 3 | 1 | 36 | <1 |
| Example_02 | 2.3 MB | **2** | 4 | 38 | 20 |
| Example_03 | 1.6 MB | **1** | 2 | 39 | 13 |
| Example_04 | 20.4 MB | **2** | 20 | 219 | 88 |
| Example_Large | 24.1 MB | **16** | 28 | 295 | ~1600 |
| Example_Deep | 14.4 MB | **5** | 15 | 2288 | crashes |

* Measured on `Intel i5-11500`, `64 GB RAM`, `Windows 10 x64`, `2560×1440`, `SSMS 22.13`, `Plan Explorer 2026.4.1`
* `ExecutionPlan.Viewer` opens more panels than `ExecutionPlan.SSMS`, so small plans take slightly longer
* Medians of 3-5 runs, all programs already warmed up

## Embedding

`ExecutionPlan.Core` and `ExecutionPlan.Render` are all you need to show SQL Server execution plans in your own application,
natively or as a web page:

```csharp
using ExecutionPlan.Core;
using ExecutionPlan.Render;

PlanDocument plan = PlanParser.Parse(File.ReadAllText("query.sqlplan"));

// Web page
File.WriteAllText("plan.html", new WebDiagram { Title = "query.sqlplan" }.Html(plan.Statements));

// WinForms control
using (var measurer = new DiagramTextMeasurer())
{
    var view = new DiagramView { 
        Dock = DockStyle.Fill, 
        Content = DiagramContent.Build(plan.Statements, measurer) 
    };
    view.NodeClicked += (statementIndex, nodeId) => { /* select it in your grids */ };
    form.Controls.Add(view);
}
```

## Analysis rules

Every plan is checked automatically for 40+ common issues:

- **CPU, compilation and waits**: slow compilation, optimizer timeout or memory limit, scalar UDFs called for every row and their time, waits during execution, serial plan and its reason (including modified table variables), parallel plan without a gain, uneven work between threads
- **Memory and tempdb**: memory grants that are too large, too small, mostly unused, sized for wide rows or long waited for; spills of sorts, hashes and exchanges; Table or Index Spools
- **Reads and indexes**: expensive scans and lookups, residual I/O, late filters, TOP above a scan, deep OFFSET paging, filtered indexes that could not be used
- **Estimates and statistics**: estimates off by 10x or more and where the error starts, missing or stale statistics, type conversions, local variables, OPTIMIZE FOR UNKNOWN, DISABLE_PARAMETER_SNIFFING, failed row goals, multi-statement functions, spatial guesses
- **Redundant work**: DISTINCT or UNION without duplicates, variable assigned from many rows, duplicates dropped by IGNORE_DUP_KEY, INSERT ... EXEC that writes rows twice, full update because of an online index build
- **Joins**: no join predicate, too many Nested Loops iterations, many-to-many Merge Join, OR in a join condition, NOT IN over a nullable column

## Requirements

* Windows 10/11 x64 and .NET Framework 4.7.2 (or later)
* Visual Studio 2022/2026, DevExpress WinForms v25.2.8, SSMS 22 for `ExecutionPlan.SSMS`
* DevExpress itself does not need to be installed: the build takes its packages from nuget.org
* DevExpress license key in `%AppData%\DevExpress\DevExpress_License.txt` without it the app is built as a trial

## Tests

* `ExecutionPlan.AutoTests.Core`: parsing, analysis rules, layout and formatting, no UI
* `ExecutionPlan.AutoTests.Render`: native and web diagram rendering (web tests need Microsoft Edge)
* `ExecutionPlan.AutoTests.Viewer`: grids, settings and GUI application itself
* `ExecutionPlan.AutoTests.SSMS`: the extension's pane in a window of its own, SSMS is not needed
* `Tools\CheckAll.cmd`: build and run all tests
* `Tools\CheckFast.cmd`: build and run tests only for Core\Render\SSMS
* After an intended layout change, run the tests once with `EXECUTIONPLAN_UPDATE_LAYOUT=1` to update the snapshots

## Future plans

* Move to `Microsoft.Data.SqlClient` instead of `System.Data.SqlClient` for strict encryption and Entra MFA
* View up-to-date stats objects directly from the server while analyzing an execution plan
* Code signing for the application, the SSMS extension and the libraries
* Bring more of the application's features into the SSMS extension
* Support for UI Dark theme

## Privacy policy

Apart from the update check below, this program will not transfer any information to other networked systems unless specifically requested by the user or the person installing or operating it.
Execution plans, query texts and deadlocks are processed on your computer and never uploaded.

The application connects only to the SQL Server instances you specify, and to Microsoft if you sign in with Entra.
The SSMS extension opens no server connections of its own.

Update check: at most once every 12 hours (once a day in the SSMS extension) the GitHub API is asked for the latest release of this repository.
The request contains no data other than the app version.

Settings, layout and recent connections are kept next to the executable, or in `%LocalAppData%\ExecutionPlanViewer` if that folder is read-only.
Passwords are saved only if you ask, encrypted for your Windows account. Plans opened in the browser are saved in `%Temp%\ExecutionPlanViewer`.

## License

Free to use, modify and embed, including in commercial products.

The only condition is a visible credit to the author with a link to this repository:

> Based on [Execution Plan Viewer](https://github.com/sergiisyrovatchenko/ExecutionPlanViewer) by Sergii Syrovatchenko.

See [LICENSE](LICENSE) for details.