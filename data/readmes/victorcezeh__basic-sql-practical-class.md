# PostgreSQL Practical Class: Beginner SQL Practice

Welcome! These folders are small practice lessons for people who are completely new to SQL. We will pretend we are helping a university keep track of students, courses, and course registrations.

## Four things to remember

- A **database** is a place that holds related information.
- A **table** is like a grid: it has columns and rows.
- **SQL** is the language used to ask the database to do things.
- **PostgreSQL** is the database program that understands SQL.

We will use PostgreSQL's **SQL Shell (psql)**. The Windows steps below use the SQL Shell app, so you do not need to open Command Prompt or PowerShell or type `psql` as a Windows command.

## Open psql on macOS or Linux

- **macOS:** install [Postgres.app](https://postgresapp.com/), start the server, then open its `psql` command line.
- **Linux:** install PostgreSQL with your distribution's package manager, then open psql as the `postgres` system user with `sudo -u postgres psql`.

Once connected, the database commands beginning with `CREATE DATABASE university;` below are the same on every platform.

## Open SQL Shell and connect

1. Open the Windows Start menu.
2. Search for **SQL Shell (psql)** and open it. It may be inside a folder named PostgreSQL and a version number.
3. SQL Shell will ask several questions. Press Enter to accept each value in brackets, or type the value shown below and press Enter:

```text
Server [localhost]: localhost
Database [postgres]: postgres
Port [5432]: 5432
Username [postgres]: postgres
Password for user postgres:
```

When asked for the password, type the password created during PostgreSQL installation and press Enter. The password may not appear on screen while you type; that is normal.

After connecting, you should see a prompt like:

```text
postgres=#
```

This prompt means you are connected to the `postgres` database and can enter commands. The `=#` part may look different for a non-administrator account.

## Create and switch to the practice database

At the `postgres=#` prompt, type this SQL command and press Enter:

```sql
CREATE DATABASE university;
```

The semicolon is important: it tells PostgreSQL the command is finished. You should see `CREATE DATABASE` as the response.

Now switch into the new database. Type one backslash followed by `c`, then the database name:

```text
\c university
```

You should see a message that you are connected to database `university`. The prompt will now look like:

```text
university=#
```

**The prompt tells you which database you are using.** Run the table, data, and practice lessons only after the prompt says `university=#`.

If you see `database "university" already exists`, it has already been created. Do not create it again. At the prompt, type `\c university` to switch to it.

## Run the lessons in order

Each `.sql` file is a small script containing SQL commands and beginner comments. In SQL Shell, you can run a script with the `\i` command and the file's full location. For example:

```text
\i 'C:/Users/YourName/path-to-project/02_tables/01_create_tables.sql'
```

Replace the example path with the actual location of the project folder on your computer. Keep the single quotes around the path, especially if a folder name contains spaces. Run one file at a time and read the response before continuing. The prompt should say `university=#` before running the files below.

Run these lessons in order:

| Order | File | What happens |
| --- | --- | --- |
| 1 | `02_tables/01_create_tables.sql` | Makes the academic schema and three empty tables |
| 2 | `03_data/01_insert_sample_data.sql` | Adds four students, three courses, and four registrations |
| 3 | `04_queries/01_read_and_filter.sql` | Shows ways to look at and filter the data |
| 4 | `05_changes/01_update_delete_truncate.sql` | Changes one student's department; deletion examples stay off |
| 5 | `06_summaries/01_count_and_group.sql` | Counts and summarizes the data |
| 6 | `07_joins/01_inner_and_left_join.sql` | Shows students together with course information |
| 7 | `08_table_changes/01_alter_table.sql` | Adds and renames a column |
| 8 | `09_transactions/01_transactions.sql` | Cancels one change, then saves another |
| Optional | `10_roles/01_roles_and_permissions.sql` | Instructor or database administrator practice only |

The first file, `01_setup/01_create_database.sql`, contains the same `CREATE DATABASE university;` command from above. You can either type that one command at the `postgres=#` prompt as shown, or run the file while connected to `postgres` using `\i` and its full path. Do not run it after switching to university.

## Practice and solutions

Each lesson folder contains an `exercises.md` with small prompts to try after the lesson. Write and run your own SQL before checking the corresponding answer file in `solutions/`. Some answers are psql command notes rather than SQL scripts. The roles lesson exercises are conceptual and read-only; role changes are for an instructor or database administrator.

## Reset the practice schema

If you want to rebuild the tables and sample data, first connect to `university` and run `reset.sql` from this project. For example:

```text
\i 'C:/Users/YourName/path-to-project/reset.sql'
```

This drops the `academic` schema and its contents while keeping the `university` database. Then run `02_tables/01_create_tables.sql` followed by `03_data/01_insert_sample_data.sql`. **The reset permanently removes all tables and data in `academic`**, including any changes you made there.

## Check where you are

These are psql commands. Type one backslash, not two:

- `\conninfo` shows the current database and connection.
- `\c university` switches to the university database.
- `\list` lists the databases.
- `\dn` lists schemas.
- `\dt academic.*` lists tables in the academic schema.
- `\q` exits SQL Shell.

For more psql commands, see `11_psql/commands.md`.

## Beginner reminders

- A semicolon (`;`) ends an SQL command. psql commands that start with a backslash do not need a semicolon.
- Text values go inside single quotes, like `'John'`. Numbers do not need quotes.
- `--` starts a comment. PostgreSQL skips that note when it runs the file.
- A table is written as `schema_name.table_name`, for example `academic.students`.
- Read-only `SELECT` examples show data and do not change it.
- `UPDATE` changes existing data. `DELETE` removes matching rows. `TRUNCATE` empties a whole table. Be careful with all three.
- The example `DELETE`, `TRUNCATE`, and column removal commands are commented out, so they will not run unless you deliberately remove the comment marks.
- Run the sample data file once. If you run it again, PostgreSQL may report that an email or course code already exists. This is because the examples prevent duplicate emails and course codes.
- The roles lesson is optional and needs administrator access. Do not create login passwords or superusers for this beginner practice.

If a command gives an error, first check that the prompt shows the database you expect and that you ran the lessons in order. Use the schema reset above only when you want to remove and recreate the practice tables and data.
