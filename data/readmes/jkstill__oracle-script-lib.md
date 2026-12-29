
<html>
<body>
<pre>
</pre>
<h3>TUNING: scripts to aid with Tuning and SQL Performance</h3>
<pre>
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/dbms-sqltune-sqlid.sql'>dbms-sqltune-sqlid.sql</a> - call with SQL_ID, create and execute a tuning task, run the report
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/find-expensive-sql.sql'>find-expensive-sql.sql</a> - AWR - find expensive SQL in terms of high LIO
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/get-expensive-sqlid-sts.sql'>get-expensive-sqlid-sts.sql</a> - AWR - find expensive SQL in terms of high LIO
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/profile_from_awr.sql'>profile_from_awr.sql</a> - create a SQL Profile from plan in AWR
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/sql-performance/sql-buffer-ratios-awr.sql'>sql-performance/sql-buffer-ratios-awr.sql</a> - report on rows returned per execution
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/sql-performance/sql-buffer-ratios.sql'>sql-performance/sql-buffer-ratios.sql</a> - report on buffers
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/sql-performance/sql-exe-times-awr-rpt.pl'>sql-performance/sql-exe-times-awr-rpt.pl</a> - a Perl script that generates a report on SQL Execution time
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/sql-exe-events-ash.sql'>sql-exe-events-ash.sql</a> - show events per execution of SQL_ID in ASH
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/sql-exe-events-awr.sql'>sql-exe-events-awr.sql</a> - show events per execution of SQL_ID in AWR
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/sql-exe-times-ash-rpt.sql'>sql-exe-times-ash-rpt.sql</a> - ASH report of execution times for a SQL_ID
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/sql-exe-times-awr-rpt.sql'>sql-exe-times-awr-rpt.sql</a> - AWR report of execution times for a SQL_ID
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/sql-exe-times-ash.sql'>sql-exe-times-ash.sql</a> - stats and histograms of execution times for a SQL_ID
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/sql-exe-times-awr.sql'>sql-exe-times-awr.sql</a> - stats and histograms of execution times for a SQL_ID for past 30 days
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/sql-exe-times-awr-histogram.sql'>sql-exe-times-awr-histogram.sql</a> - histogram of execution times for a SQL_ID
</pre>
<h3>APEX: Anything to do with Apex</h3>
<pre>
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/apex-version.sql'>apex-version.sql</a> - Get the version of Apex. For CDB/PDB, run from both.
</pre>
<h3>LIB ADMIN:</h3>
<pre>
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/distribution.sh'>distribution.sh</a> - the script that builds the linux tar and windows zips files
</pre>
<h3>BACKUP and RECOVERY:</h3>
<pre>
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/rman-bkup-status.sql'>rman-bkup-status.sql</a> - Status of backups
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/rman-bkup-details.sql'>rman-bkup-details.sql</a> - Details for a backup set
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/rman-recovery-scn.sql'>rman-recovery-scn.sql</a> - determine the SCN from which the database must be restored and recovered
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/rman-recovery-min-scn.sql'>rman-recovery-min-scn.sql</a> - determine minimum restore and recover SCN values
</pre>
<h3>PARALLEL PROCESSING:</h3>
<pre>
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/px.sql'>px.sql</a> - query gv$px_process to see all parallel slaves clusterwide-works for single node too
<a href='https://github.com/jkstill/oracle-script-lib/blob

[...截断...]

/master/sql/pq-ash-all.sql'>pq-ash-all.sql</a> - aggregate PQ query counts per time period
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/pq-ash-sqlid.sql'>pq-ash-sqlid.sql</a> - aggregate PQ per sqlid and time
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/pq-awr-all.sql'>pq-awr-all.sql</a> - aggregate PQ per time period
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/pq-awr-sqlid.sql'>pq-awr-sqlid.sql</a> - aggregate PQ per sqlid and time
</pre>
<h3>SUPPORTING SCRIPTS:</h3>
<pre>
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/ascii.sql'>ascii.sql</a> - generate a simple ascii table
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/bad-date.sql'>bad-date.sql</a> - Oracle believes there is a year zero
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/bitwalk.sql'>bitwalk.sql</a> - discover which bits are set in a bitmap column
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/character-sets.sql'>character-sets.sql</a> - show character sets
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/clears.sql'>clears.sql</a> - clear sqlplus settings
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/clear_for_spool.sql'>clear_for_spool.sql</a> - set sqlplus for spooling output without headers,etc
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/colors.sql'>colors.sql</a> - define values for sqlprompt colors
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/columns.sql'>columns.sql</a> - several sqlplus column settings
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/defaults.sql'>defaults.sql</a> - set default values for substitution values so they can be set conditionally and checked via nvl()
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/defaults-demo.sql'>defaults-demo.sql</a> - demo script for defaults.sql
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/enqueue-bitand.sql'>enqueue-bitand.sql</a> - Demonstrate how to decode v$session.p1 values for enqueue waits
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/legacy-exclude.sql'>legacy-exclude.sql</a> - Exclude certain operations in old versions of Oracle.
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/get_date_range.sql'>get_date_range.sql</a> - get begin and end date, put in vars - also date format var
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/get-schema-name.sql'>get-schema-name.sql</a> - prompt for schema name - schema name can be passed as a parameter
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/get-table-name.sql'>get-table-name.sql</a> - prompt for table name - table name can be passed as a parameter
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/opcodes.sql'>opcodes.sql</a> - list of SQL opcodes for use in 10g-. See cpu-busy.sql
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/oversion_minor.sql'>oversion_minor.sql</a> - get the XX.xx version of oracle and store in &v_oversion_minor
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/oversion_major.sql'>oversion_major.sql</a> - get the XX version of oracle and store in &v_oversion_major
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/pg.sql'>pg.sql</a> - set PAGESIZE and LINESIZE. '@pg 100 200'
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/ttitle.sql'>ttitle.sql</a> - set title and width
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/title.sql'>title.sql</a> - set title and width
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/title80.sql'>title80.sql</a> - set title and width to 80
<a href='https://github.com/jkstill/oracle-script-lib/blob/master/sql/title132.sql'>title132.sql</a> - titl