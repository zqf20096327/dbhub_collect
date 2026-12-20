# MSJet
Microsoft Extensible Storage Engine (Jet Blue) support library for Delphi.

The library contains a wrapper for most ESE API functions and also a set of classes for convenient work with the database.
A simple but powerfull database engine embedded in all Windows versions since Windows 2000.

MS Doc Reference:
https://docs.microsoft.com/en-us/windows/win32/extensible-storage-engine/extensible-storage-engine

The library has three layers:

* `MSJet.Consts` — translation of the `JET_*` constants from `esent.h`;
* `MSJet.API` — raw `esent.dll` function declarations, record layouts and `JetError`;
* `MSJet` — an object-oriented layer (`TMSJetInstance` → `TMSJetSession` → `TMSJetDatabase` →
  `TMSJetTable` → `TMSJetColumn` / `TMSJetIndex` / `TMSJetJoin`).


## Contents

1. [Requirements](#1-requirements)
2. [Installation and units](#2-installation-and-units)
3. [Quick start](#3-quick-start)
4. [Object model](#4-object-model)
5. [Class reference](#5-class-reference)
6. [Data access](#6-data-access)
7. [Schema definition (DDL)](#7-schema-definition-ddl)
8. [Data types and conversions](#8-data-types-and-conversions)
9. [Options reference](#9-options-reference)
10. [Error handling](#10-error-handling)
11. [Low-level API access](#11-low-level-api-access)
12. [Limitations and notes](#12-limitations-and-notes)
13. [FAQ / troubleshooting](#13-faq--troubleshooting)

---

## 1. Requirements

| Item | Requirement |
|------|-------------|
| OS | Windows 2000 or later (`esent.dll`); `JetCreateInstance` needs Windows XP or later |
| Compiler | Delphi 2009 or later (Unicode `string`, generics, `TDictionary`, anonymous-method type) |
| Platform | **Win32 and Win64** (the record layouts match `esent.h` on both) |
| Privileges | read/write access to the folder of the database file, to the log folder and to the temp folder |

`esent.dll` is a system DLL; no redistribution is required. There is no separate
`esent.lib` needed because all functions are resolved at load time by name.

---

## 2. Installation and units

Add the folder containing the sources to the project search path (or include the units in
the project):

```pascal
uses
  MSJet,          // object layer
  MSJet.API,      // raw API (JET_* types, JetError, API calls)
  MSJet.Consts;   // JET_* constants
```

The units define no initialization sections. Every `TMSJet*` object is a
regular Delphi object: you create it, you free it. The only exception is `TMSJetJoin`, which
is owned by the table that created it.

> Each `TMSJetInstance` creates a separate named engine instance. Two instances with the same
> name in one process conflict (`JET_errInstanceNameInUse`), so either use one instance per
> application or give each instance a unique name.

---

## 3. Quick start

```pascal
program Demo;

{$APPTYPE CONSOLE}

uses
  System.SysUtils, System.IOUtils,
  MSJet, MSJet.API, MSJet.Consts;

var
  Instance: TMSJetInstance;
  Session : TMSJetSession;
  Database: TMSJetDatabase;
  Table   : TMSJetTable;
begin
  Instance := TMSJetInstance.Create('DemoInstance');
  try
    Instance.MaxVerPages := 4096;      // version-store size, default is 16384
    Instance.CircularLog := True;      // default for Create(Name)
    Instance.Open;                     // JetCreateInstance + JetInit2

    Session := Instance.CreateSession;
    try
      Database := TMSJetDatabase.Create(Session);
      try
        Database.FileName := TPath.Combine(TPath.GetTempPath, 'demo.edb');
        if FileExists(Database.FileName) then
          Database.Open
        else
          Database.CreateDatabase;

        // --- schema ---------------------------------------------------
        Table := TMSJetTable.Create(Database, 'Customers');
        try
          Table.Columns.Add('Id',   jetLong,  0,   [jetColumnNotNULL]);
          Table.Columns.Add('Name', jetText,  120);
          Table.Columns.Add('Age',  jetUByte, 0);
          Table.Indexes.Add('PK_Customers', '+Id', [jetIndexPrimary, jetIndexUnique]);
          Table.DbCreate;              // creates the table with columns and indexes
          Table.Open;

          // --- insert -------------------------------------------------
          Table.Insert;
          Table.Cols['Id'].AsInteger  := 1;
          Table.Cols['Name'].AsString := 'Acme';
          Table.Cols['Age'].AsInteger := 42;
          Table.Post;

          // --- query --------------------------------------------------
          if Table.Seek([1], jetSeekEQ) then
            Writeln(Table.Cols['Name'].AsString);

          // --- update -------------------------------------------------
          if Table.Seek([1]) then
          begin
            Table.Edit;
            Table.Cols['Age'].AsInteger := 43;
            Table.Post;
          end;

          // --- delete -------------------------------------------------
          if Table.Seek([1]) then
            Table.Delete;
        finally
          Table.Free;
        end;
      finally
        Database.Free;
      end;
    finally
      Session.Free;
    end;
  finally
    Instance.Free;                     // terminates the instance
  end;
end.
```

Free objects in the reverse order of creation: **table → database → session → instance**.
A table keeps a reference to its database and session, and `Destroy` closes the cursor, so the
database and the session must still be alive.

---

## 4. Object model

```
TMSJetInstance          named ESE instance (JetCreateInstance / JetTerm)
  └─ TMSJetSession      session (JetBeginSession / JetEndSession)
       └─ TMSJetDatabase  database file handle (JetOpenDatabase / JetCloseDatabase)
            └─ TMSJetTable cursor (JetOpenTable / JetCloseTable)
                 ├─ TMSJetColumnList → TMSJetColumn   (schema of the table)
                 ├─ TMSJetIndexList  → TMSJetIndex    (indexes of the table)
                 └─ TMSJetJoin                        (auto-synchronised child cursor)
```

All persistent meta objects derive from `TMSJetObject` and take part in a
`TMSJetObjectList<T>`:

* `TMSJetMetaObject` adds `Handle`, `OriginalName`, `RealName` and the DDL operations
  `DbCreate`, `DbUpdate`, `DbDelete`, `DbRename`, `DbReload`;
* `TMSJetTableItem` adds a back-reference to the owning table (`Table`);
* lists track pending changes through `ItemState` (`itsUnmodified`, `itsNew`, `itsModified`,
  `itsDelete`, `itsDeleted`) and apply them with `Apply`.

---

## 5. Class reference

### 5.1 `TMSJetInstance`

Represents one ESE instance. Descends from `TPersistent` (not owned by anybody).

| Member | Kind | Description |
|---|---|---|
| `Create(const Name: string)` | ctor | Creates the wrapper for a named instance; sets `CircularLog = True` and `RecoveryOptions = [TruncateLogsAfterRecovery]`. |
| `Create(const Handle: JET_INSTANCE)` | ctor | Wraps an already existing instance; the wrapper does **not** terminate it. |
| `Open` | method | `JetCreateInstance` + `JetSetSystemParameter(JET_paramMaxVerPages, MaxVerPages)` + optional `jet_paramCircularLog` + `JetInit2` with `RecoveryOptions`. |
| `Close` | method | `JetTerm` — only if the wrapper created the instance. Idempotent. |
| `CreateSession` | method | Returns a new `TMSJetSession` bound to this instance. The caller must free it. |
| `Name: string` | property | Instance name (read-only). |
| `Handle: JET_INSTANCE` | property | Underlying instance handle (read-only). |
| `MaxVerPages: Cardinal` | property | `JET_paramMaxVerPages`, default `16384`. Applies at `Open`. |
| `CircularLog: Boolean` | property | `jet_paramCircularLog`, default `True`. Applies at `Open`. |
| `RecoveryOptions: TMSJetRecoveryOptions` | property | Recovery flags passed to `JetInit2`. |

The instance must outlive all its sessions and databases.

> `Open` does not expose the system path, temp path, log path or page size. See
> §11 for the supported workaround; a full `TMSJetInstance` cannot be used to set them
> before `JetInit`.

### 5.2 `TMSJetSession`

| Member | Kind | Description |
|---|---|---|
| `Create(Instance: TMSJetInstance)` | ctor | `JetBeginSession` on the instance. |
| `Create(Handle: JET_SESID)` | ctor | Wraps an existing session; `Instance` stays `nil` and the session is **not** ended on destroy. |
| `Destroy` | dtor | `JetEndSession`. |
| `BeginTransaction` | method | `JetBeginTransaction`. |
| `Commit` | method | `JetCommitTransaction`. |
| `Rollback` | method | `JetRollback`. |
| `Instance` | property | Owning instance (`nil` for an external handle). |
| `Handle` | property | `JET_SESID`. |

Transactions are session-scoped; all cursors opened through tables of that session take part
in the transaction. Always pair `BeginTransaction` with `Commit` or `Rollback`:

```pascal
Session.BeginTransaction;
try
  ...
  Session.Commit;
except
  Session.Rollback;
  raise;
end;
```

### 5.3 `TMSJetDatabase`

| Member | Kind | Description |
|---|---|---|
| `Create(Session: TMSJetSession)` | ctor | Creates the wrapper. The database is not opened yet. |
| `FileName: string` | property | Path of the `.edb` file. Assigning a new value closes the current database. |
| `CreateDatabase` | method | `JetCreateDatabase` — creates and opens a new file. |
| `Open` | method | `JetAttachDatabase` + `JetOpenDatabase`. |
| `Close` | method | `JetCloseDatabase` + `JetDetachDatabase`. `JET_errDatabaseInUse` on detach is ignored (another object still uses the file). |
| `Select(TableName, IndexName, Keys)` | method | Creates, opens and positions a `TMSJetTable`; returns `nil` when no record matches. See §6. |
| `ReadTableList(Items)` | method | Fills a `TMSJetObjectInfoList` from the system catalog (`MSysObjects`, InfoLevel `JET_ObjInfoListNoStats`). |
| `Defragment(Passes, Seconds, Options)` | method | Offline/online defragmentation; `Options` default `[BatchStart]`; `0` for `Passes`/`Seconds` means "engine default". |
| `Session` | property | Owning session. |
| `Handle: JET_DBID` | property | Database id; assigning closes the current database and adopts the new id without owning it. |

Only one database per session is commonly opened; ESE supports several attached databases.

`ReadTableList` fills `Name`, `Container`, `Options` (grbit) and `Flags` of each
`TMSJetObjectInfo`:

```pascal
var
  Items: TMSJetObjectInfoList;
  I: Integer;
begin
  Items := TMSJetObjectInfoList.Create;
  try
    Database.ReadTableList(Items);
    for I := 0 to Items.Count - 1 do
      Writeln(Items[I].Name, ' in ', Items[I].Container);
  finally
    Items.Free;
  end;
end;
```

### 5.4 `TMSJetTable`

| Member | Kind | Description |
|---|---|---|
| `Create(Database, const Name: string)` | ctor | Not attached to the database yet; the table is created by `DbCreate` or opened by `Open`. |
| `Create(Database, Handle: JET_TABLEID)` | ctor | Wraps a cursor returned by the engine (system tables). |
| `Open` / `Close` | methods | `JetOpenTable` with `JET_bitTableUpdatable` / `JetCloseTable`. `Open` also loads columns and indexes, sets the current index and moves to the first record. |
| `First`, `Last`, `Next`, `Previous` | functions | Cursor movement; return `False` at the end of the table (`JET_errNoCurrentRecord`). |
| `First(Filter)`, `Last(Filter)`, `Next(Filter)`, `Previous(Filter)` | functions | Same, but skip records until `Filter(Self)` returns `True` (or the cursor runs out). |
| `Seek(Keys, Option, SetRange, Filter)` | function | Builds a key and seeks. See §6. |
| `ClearRange` | method | `JET_bitRangeRemove` — removes the range set by `Seek(..., SetRange = True)`. |
| `Insert`, `Edit`, `Cancel`, `Post` | methods | `JetPrepareUpdate` / `JetUpdate`; `Post` repositions to the inserted record. |
| `Delete` | method | `JetDelete` for the current record. |
| `AddColumn(Name, DataType, Size, Options)` | function | Performs `JetAddColumn` immediately and returns the column. |
| `RetrieveKey` | function | Saves the current (normalised) index key into the table. |
| `GoToKey` | function | Seeks by the key saved with `RetrieveKey`. |
| `CreateBookmark` / `GotoBookmark` | functions | See §6.5. |
| `Join(TableName, Key, ParentKey)` | function | Creates a synchronised child cursor. See §6.6. |
| `Columns`, `Indexes` | properties | `TMSJetColumnList`, `TMSJetIndexList`. |
| `Pages` | property | Initial pages for `JET_TABLECREATE`, default `2`. |
| `Density` | property | Table density, default `80`. |
| `IndexName` | property | Current index; assigning it calls `JetSetCurrentIndex` and repositions to `First`. |
| `Active` | property | `Handle <> 0`. |
| `Cols[const Name: string]` | default property | Column by name (`Table['Name']` works too). |
| `Link[const ParentKey: string]` | property | Join registered for the given parent column. |
| `Joins`, `JoinCount` | properties | All joins of the table. |
| `Database` | property | Owning database. |

Inherited from `TMSJetMetaObject`: `DbCreate` (create the table with all pending columns and
indexes), `DbUpdate` (create if missing, rename if needed, apply column/index changes),
`DbDelete`, `DbRename(NewName)`, `DbReload`, `Handle`, `Name`, `RealName`, `OriginalName`.

### 5.5 `TMSJetColumn` and `TMSJetColumnList`

`TMSJetColumnList.Add(Name, DataType, Size, Options)` adds a column to the pending schema.
The column is created by `Table.DbCreate` or `Table.DbUpdate` (or by `Column.DbCreate`).

`TMSJetColumn` members:

| Member | Kind | Description |
|---|---|---|
| `Name` | property | Column name (inherited, read-only published). |
| `DataType` | property | `TMSJetColumnType`, default `jetLong`. |
| `Size` | property | `cbMax` in bytes; `0` lets the engine choose. For text it is the maximum length in **bytes** (a `jetText` column can hold at most 255 bytes, a `jetLongText` much more). |
| `Options` | property | `TMSJetColumnOptions` (grbit). |
| `DisplayName` | property | Free-form display name; stored only in the object, not in the database. |
| `Handle` | property | `JET_COLUMNID`. |
| `AsBoolean` | property | `Boolean`. |
| `AsInteger` | property | `Integer`. |
| `AsInt64` | property | `Int64` (needed for `jetLongLong`/`jetCurrency`). |
| `AsSingle`, `AsFloat` | properties | `Single`, `Double`. |
| `AsCurrency` | property | `Currency`. |
| `AsDateTime` | property | `TDateTime` (a `jetDateTime` column stores an OLE date). |
| `AsString` | property | `string`. |
| `AsRaw` | property | `RawByteString`; raw bytes for binary columns, UTF-16LE bytes for text columns. |
| `IsNull` | property | `True` when the column is NULL. |
| `Value` | property | `Variant`; `Null` when the column is NULL. |
| `Retrieve(var Value)` | method | Low-level read; returns the number of bytes read. |
| `Update(P, Size)` | method | Low-level write of raw bytes. |

Text columns created by this library use code page **1200** (UTF-16), so `AsString` values
are written and read as UTF-16. `Size` for such columns is the maximum size in bytes, e.g.
`Size = 120` allows 60 UTF-16 characters.

`IsNull := True` writes NULL. Assigning an empty `AsString`/`AsRaw` writes a zero-length
value, which is distinct from NULL; `IsNull` distinguishes the two through the engine's
`JET_wrnColumnNull` warning. `IsNull := False` writes a zero-length value as well.

### 5.6 `TMSJetIndex` and `TMSJetIndexList`

`TMSJetIndexList.Add(Name, Columns, Options)` adds an index to the pending schema. The
`Columns` argument is a key template string:

* each key column is separated by a comma;
* each column name is prefixed with `+` (ascending) or `-` (descending);
* example: `'+Id,-Name'` indexes `Id` ascending and `Name` descending.

The prefix is mandatory: the parser drops the first character of every field. `FindByKey(Key)`
looks an index up by the **first** column name (without the sign).

`TMSJetIndex` members:

| Member | Kind | Description |
|---|---|---|
| `Fields` | property | Key template, e.g. `'+Id,-Name'`. |
| `Options` | property | `TMSJetIndexOptions`. |
| `Density` | property | Index density, default `80`. |
| `Key` | property | Raw key template (`#0`-separated, read-only). |
| `ColumnCount`, `Columns[Index]` | properties | Referenced columns. |
| `Handle` | property | Indexes have no real handle; a fake value `1` is stored after a reload. |

Changing `Fields`/`Options` of an existing index requires `Table.DbUpdate`: the index is
dropped and recreated. `Table.DbReload` re-reads columns and indexes from the catalog.

### 5.7 `TMSJetJoin`

`Table.Join(TableName, Key, ParentKey)` returns a `TMSJetJoin` owned by the table.

* `TableName` — child (detail) table;
* `Key` — the indexed column of the child table (the first column of the child index);
* `ParentKey` — the column of the parent table that supplies the value.

The join synchronises automatically whenever the parent cursor moves (`SyncCursor`), so
`Join.Value['Col']` returns the matching child value, or `Null` when there is no match:

```pascal
Orders  := Database.Select('Orders', 'IX_Orders_Customer', [CustomerId]);
Details := Orders.Join('OrderDetails', 'OrderId', 'Id');
while Orders.Next do
  Writeln(Details.Value['Product']);
```

`Sync(IsSync)` forces a manual synchronisation; `IsSync` reports the last state.

### 5.8 Bookmarks

```pascal
var
  Bm: JetBookmark;
begin
  Bm := Table.CreateBookmark;
  if Assigned(Bm) then
  begin
    Table.First;
    // ... move anywhere ...
    if Table.GotoBookmark(Bm) then
      Writeln('back');
  end;
end;
```

* `CreateBookmark` returns `nil` for an empty table.
* The bookmark is an interface (`IInterface`-based, reference counted); drop the reference
  to release it.
* A bookmark must not outlive its table.

### 5.9 Metadata helpers

* `TMSJetObject` — base class: `Name` (read-only), `Index`, `ItemState`.
* `TMSJetObjectList<T>` — ordered list plus a name dictionary:
  `Count`, `Items[]` (default), `Add`, `ByName`, `Find`, `FindOrAdd`, `Exists`, `IndexOf`,
  `Insert`, `Remove`, `Delete`, `Clear`.
* `TMSJetObjectInfo` / `TMSJetObjectInfoList` — objects returned by `Database.ReadTableList`:
  `Name`, `Container`, `Options`, `Flags`.
* `TMSJetTableList` — list of tables bound to a database (not exposed as a property, but
  usable if created manually).
* `TMSJetMetaObjectList<T>` — list with `Apply`, which creates, updates and deletes meta
  objects according to `ItemState`.

---

## 6. Data access

### 6.1 Navigating

```pascal
Table.First;
while Table.Next do
  ...
```

`First/Last/Next/Previous` return `False` when the cursor leaves the record set. Any other
engine error is raised as `EMSJetError`. The overloads with a `Filter` accept an anonymous
method:

```pascal
Table.First(
  function(const T: TMSJetTable): Boolean
  begin
    Result := T.Cols['Age'].AsInteger >= 18;
  end);
```

### 6.2 Seeking

```pascal
Table.Seek([1], jetSeekEQ);                 // exact key
Table.Seek(['A'], jetSeekGE, True);         // prefix range: >= 'A'
...
Table.ClearRange;
```

* If `IndexName` is empty, `Seek` looks for an index that has `jetIndexPrimary` in
  `Options`; if there is none, `Seek` fails (access violation) — always set `IndexName`
  or define a primary index.
* If fewer key values are supplied than the index has columns, the remaining columns get
  `Null`. For `jetSeekEQ` this means "all remaining columns are NULL", so pass all key
  values when doing exact lookups.
* `SetRange = True` turns the seek into an index range (`JET_bitSetIndexRange`), so all
  later `Next`/`Previous` calls stay inside the prefix until `ClearRange`.
* The optional `Filter` skips non-matching records.

### 6.3 Insert / edit / delete

```pascal
Table.Insert;                 // JetPrepareUpdate(JET_prepInsert)
Table.Cols['Id'].AsInteger := 1;
Table.Post;                   // JetUpdate + reposition to the new record

Table.Edit;                   // JetPrepareUpdate(JET_prepReplace)
Table.Cols['Name'].AsString := 'New name';
Table.Post;

Table.Cancel;                 // JET_prepCancel
Table.Delete;                 // JetDelete, the cursor stays where it is
```

Values must be assigned inside an `Insert`/`Edit` block. There is no automatic 0/'' default:
unassigned columns keep NULL.

### 6.4 Keys

`RetrieveKey` stores the current normalised key of the active index in the table;

```pascal
Table.RetrieveKey;
...
Table.GoToKey;
```

`GoToKey` requires a key saved by `RetrieveKey` and raises `EMSJetError` otherwise.

### 6.5 Bookmarks

See §5.8: `CreateBookmark` / `GotoBookmark`.

### 6.6 Joins

See §5.7.

### 6.7 Transactions

All changes are made inside a session. Wrap them in a transaction to get atomicity:

```pascal
Session.BeginTransaction;
try
  ...
  Session.Commit;
except
  Session.Rollback;
  raise;
end;
```

Without an explicit transaction, ESE still runs each operation in its own implicit
transaction, so it is consistent, just not atomic across several operations.

---

## 7. Schema definition (DDL)

A new table is described by adding columns and indexes to the lists and then calling
`DbCreate`:

```pascal
Table := TMSJetTable.Create(Database, 'People');
try
  Table.Pages := 16;
  Table.Columns.Add('Id',    jetLong,     0,   [jetColumnNotNULL, jetColumnAutoincrement]);
  Table.Columns.Add('Name',  jetText,     200);
  Table.Columns.Add('Born',  jetDateTime, 0);
  Table.Indexes.Add('PK_People', '+Id', [jetIndexPrimary, jetIndexUnique]);
  Table.Indexes.Add('IX_People_Name', '+Name', []);
  Table.DbCreate;
  Table.Open;
finally
  Table.Free;
end;
```

For an existing table:

* `Table.Columns.Add(...)` + `Table.DbUpdate` — adds a column;
* `Table.Indexes.Add(...)` + `Table.DbUpdate` — creates an index;
* `Table.DbRename('NewName')` — renames the table;
* `Table.DbDelete` — drops the table (closes the cursor first);
* `Table.DbReload` — re-reads columns and indexes from the catalog.

`TMSJetTable.AddColumn` is a shortcut that executes `JetAddColumn` immediately.

ESE restrictions worth remembering:

* a table must have a primary index (if you do not define one, the engine creates one);
* a fixed-length column must be created before any record is inserted;
* a column used by an index cannot be dropped;
* changing a column definition is not supported by the engine — `TMSJetColumn.DbUpdate`
  raises an `EMSJetError` instead of silently ignoring the change.

---

## 8. Data types and conversions

| `TMSJetColumnType` | ESE coltyp | Size | Delphi access |
|---|---|---|---|
| `jetBit` | 1 | 1 | `AsBoolean`, `AsInteger` |
| `jetUByte` | 2 | 1 | `AsInteger` |
| `jetShort` | 3 | 2 | `AsInteger` |
| `jetLong` | 4 | 4 | `AsInteger` |
| `jetCurrency` | 5 | 8 | `AsCurrency` (stored as an `Int64` scaled by 10 000) |
| `jetSingle` | 6 | 4 | `AsSingle`, `AsFloat` |
| `jetDouble` | 7 | 8 | `AsFloat` |
| `jetDateTime` | 8 | 8 | `AsDateTime` |
| `jetBinary` | 9 | ≤255 | `AsRaw` |
| `jetText` | 10 | ≤255 bytes | `AsString` (UTF-16), `AsRaw` |
| `jetLongBinary` | 11 | large | `AsRaw` |
| `jetLongText` | 12 | large | `AsString` (UTF-16), `AsRaw` |
| `jetSLV` | 13 | — | obsolete, unused |
| `jetULong` | 14 | 4 | `AsInteger` |
| `jetLongLong` | 15 | 8 | `AsInt64` |
| `jetGUID` | 16 | 16 | `AsRaw` only |
| `jetUShort` | 17 | 2 | `AsInteger` |

Conversion rules implemented by `TMSJetColumn`:

* `AsInteger` works for `jetBit/UByte/Short/Long/ULong/UShort`; other types raise
  `EMSJetColumnTypeError`.
* `AsInt64` works for `jetLongLong` and for everything `AsInteger` supports.
* `AsFloat` works for `jetDouble`, `jetSingle`, `jetCurrency`, and (through `AsInt64`) the
  integer types.
* `AsCurrency` reads a `jetCurrency` column (scaled `Int64`) or converts a numeric value.
* `AsDateTime` reads a `jetDateTime` value or converts a numeric value.
* `AsString` formats numeric and date values; binary columns are converted from ANSI bytes.
* `Value` returns `Null`, `Boolean`, integer, `Int64`, `Currency`, `Double`, `TDateTime` or
  `string` depending on the column type.
* `AsRaw` returns the raw bytes: binary columns as stored, text columns as UTF-16LE bytes
  (the same bytes `SetAsRaw` expects).

---

## 9. Options reference

The option sets are translated to the corresponding ESE `JET_bit*` flags by the
implementation; the descriptions below give the engine meaning of each flag.

### 9.1 Column options (`TMSJetColumnOptions`)

| Option | Meaning |
|---|---|
| `jetColumnFixed` | fixed-length column |
| `jetColumnTagged` | tagged (variable) column, takes no space when NULL |
| `jetColumnNotNULL` | column cannot be set to NULL |
| `jetColumnVersion` | version column |
| `jetColumnAutoincrement` | engine-maintained auto-increment (`jetLong`/`jetCurrency`) |
| `jetColumnUpdatable` | return value flag of `JetGetColumnInfo` |
| `jetColumnTTKey` | key of a temporary table |
| `jetColumnTTDescending` | descending key of a temporary table |
| `jetColumnMultiValued` | multi-valued (tagged) column |
| `jetColumnEscrowUpdate` | escrow-update column |
| `jetColumnUnversioned` | create without version information |
| `jetDeleteOnZero` | delete the record when the escrow column reaches zero |
| `jetColumnMaybeNull` | reserved |
| `jetColumnFinalize` | finalisable column (deprecated in favour of DeleteOnZero) |
| `jetColumnUserDefinedDefault` | default value comes from a callback |

### 9.2 Index options (`TMSJetIndexOptions`)

| Option | Meaning |
|---|---|
| `jetIndexUnique` | duplicate keys are rejected |
| `jetIndexPrimary` | primary (clustered) index |
| `jetIndexDisallowNull` | NULL is not allowed in key columns |
| `jetIndexIgnoreNull` | no entry when all key columns are NULL |
| `jetIndexIgnoreAnyNull` | no entry when any key column is NULL |
| `jetIndexIgnoreFirstNull` | no entry when the first key column is NULL |
| `jetIndexLazyFlush` | lazy logging during the build |
| `jetIndexEmpty` | do not build entries (implies IgnoreAnyNull) |
| `jetIndexUnversioned` | make the index visible to other transactions |
| `jetIndexSortNullsHigh` | sort NULL after data |
| `jetIndexUnicode` | use the `lcid`/unicode-index union of `JET_INDEXCREATE` |
| `jetIndexTuples` | tuple index |
| `jetIndexTupleLimits` | use the tuple-limits union |
| `jetIndexCrossProduct` | cross-product for multi-valued key columns |
| `jetIndexKeyMost` | use `cbKeyMost` |
| `jetIndexDisallowTruncation` | fail instead of truncating keys |
| `jetIndexNestedTable` | same `itagSequence` for multi-valued columns |

### 9.3 Seek options (`TMSJetSeekOption`)

`jetSeekEQ`, `jetSeekLT`, `jetSeekLE`, `jetSeekGE`, `jetSeekGT` — comparison operator of
`JetSeek`. Combined with `SetRange = True` the seek also starts an index range.

### 9.4 Key options (`TMSJetKeyOptions`)

Passed to `JetMakeKey`: `jetNewKey`, `jetStrLimit`, `jetSubStrLimit`, `jetNormalizedKey`,
`jetKeyDataZeroLength`, `jetFullColumnStartLimit`, `jetFullColumnEndLimit`,
`jetPartialColumnStartLimit`, `jetPartialColumnEndLimit`.

### 9.5 Recovery options (`TMSJetRecoveryOptions`)

Passed to `JetInit2`: `RecoveryWithoutUndo`, `TruncateLogsAfterRecovery`,
`ReplayMissingMapEntryDB`, `LogStreamMustExist`, `ReplayIgnoreLostLogs`.

### 9.6 Defragmentation options (`TMSJetDefragmentOptions`)

`BatchStart`, `BatchStop`, `AvailSpaceTreesOnly` — see `TMSJetDatabase.Defragment`.

---

## 10. Error handling

Every engine call is checked by `JetError` (`MSJet.API`):

```pascal
function JetError(Err: JET_ERR; instance: JET_INSTANCE = 0; sesid: JET_SESID = 0): JET_ERR;
```

* a negative `JET_ERR` (an error) raises `EMSJetError` with the engine's textual message
  (`JET_paramErrorToString`);
* a non-negative value (success or warning) is returned unchanged.

`EMSJetError` descends from `Exception` and exposes the numeric engine code through the
`ErrorCode` property, so failures can be handled programmatically:

```pascal
try
  Table.Post;
except
  on E: EMSJetError do
    if E.ErrorCode = JET_errKeyDuplicate then
      ShowMessage('Duplicate key')
    else
      raise;
end;
```

If the message text cannot be resolved from the engine (for example when no instance is
open any more), the exception message falls back to `JET error <code>`.

Typical errors:

| Code | Meaning |
|---|---|
| `JET_errObjectNotFound` (-1305) | table does not exist |
| `JET_errColumnNotFound` (-1507) | column does not exist |
| `JET_errKeyDuplicate` (-1605) | unique index violation |
| `JET_errNoCurrentRecord` (-1603) | cursor is not on a record (handled internally by First/Next/...) |
| `JET_errRecordNotFound` (-1601) | seek found nothing |
| `JET_errDatabaseInUse` (-1202) | database attached/used elsewhere |
| `JET_errDiskFull` (-1808) | out of disk space |

The complete list is in `MSJet.Consts`.

> During development compile with range and overflow checks enabled.
> See §12 for the current state of the 64-bit build.

---

## 11. Low-level API access

`MSJet.API` exposes the raw functions, so anything not wrapped by the classes can be done
directly. Example — configuring the instance folders before `JetInit` (the class layer has no
API for this):

```pascal
var
  Inst: JET_INSTANCE;
  Instance: TMSJetInstance;
begin
  JetError(JetCreateInstance(Inst, 'MyApp'));
  JetError(JetSetSystemParameter(Inst, 0, jet_paramSystemPath,   0, PAnsiChar('C:\Data\')));
  JetError(JetSetSystemParameter(Inst, 0, jet_paramTempPath,     0, PAnsiChar('C:\Data\Temp\')));
  JetError(JetSetSystemParameter(Inst, 0, jet_paramLogFilePath,  0, PAnsiChar('C:\Data\Logs\')));
  JetError(JetSetSystemParameter(Inst, 0, jet_paramDatabasePageSize, 8192, nil));
  JetError(JetInit2(Inst, 0));

  Instance := TMSJetInstance.Create(Inst);   // wrapper does not own the handle
  try
    ...
  finally
    Instance.Free;                           // does not call JetTerm
    JetError(JetTerm(Inst));
  end;
end;
```

Rules that apply to the raw layer:

* strings are **ANSI** (`JET_PCSTR` = `PAnsiChar`); the exported names used by the unit are the
  `...A` variants of the API;
* `JET_Print`-style output should be terminated with `#0` when a length is passed explicitly;
* `cbStruct` of every structure must equal `SizeOf` of the record passed to the engine.

---

## 12. Limitations and notes

### 12.1 Behaviour worth knowing about

* `TMSJetInstance.Open` cannot set the system folder, temp folder, log folder, page size,
  log size, etc. Use the raw API as shown in §11 or extend the class.
* A column definition cannot be changed after the table has been created (ESE restriction).
  `TMSJetColumn.DbUpdate` raises `EMSJetError` instead of silently ignoring the change.
* `TMSJetTable.Seek` appends `Null` for key columns that are not supplied in `Keys`. For
  `jetSeekEQ` this means "all remaining columns are NULL", so pass every key value for exact
  lookups. Empty key arrays, unknown indexes and more keys than index columns raise
  `EMSJetError`.
* `TMSJetTable.Destroy` requires its database and session to be alive; free tables first,
  then the database, then the session, then the instance.
* A bookmark keeps a reference to its table and must not outlive it.
* `TMSJetColumn.Retrieve(var Value)` is a low-level method: for scalar columns the caller
  must pass a variable of the column type, for text columns a `string`, and for binary
  columns a `Pointer` variable that receives `ReallocMem`-allocated memory (release it with
  `FreeMem`).
* `AsRaw` returns text columns as UTF-16LE bytes because columns created by this library use
  code page 1200. ANSI text columns created by other applications are read through the same
  UTF-16 path and may need to be converted manually.
* `TMSJetTable.Open` requests write access. Use `Table.Close` and open the table through the
  raw API with `JET_bitTableReadOnly` if you need read-only access.
* Error message texts require a live engine instance; otherwise `EMSJetError.Message` falls
  back to `JET error <code>` (`ErrorCode` is always available).

---

## 13. FAQ / troubleshooting

**The file cannot be created.** Check that the target folder exists and is writable; ESE
creates log and temp files next to it (or in the current directory) — see §11 if you need
explicit folders.

**`JET_errInstanceNameInUse`.** Another `TMSJetInstance` with the same name exists in the
process. Use one instance per application, or unique names, and call `Close`/free the
previous instance.

**`JET_errOutOfCursors` / `JET_errTooManyOpenTables`.** Too many cursors are open. Free
`TMSJetTable` objects (and the temporary tables created by `ReadTableList`) when done, or
raise `jet_paramMaxCursors`/`jet_paramMaxOpenTables` before `JetInit`.

**Data is not visible after `Post`.** Make sure a transaction was committed, and that the
table was opened for write access (`TMSJetTable.Open` requests it).

**`EMSJetColumnTypeError: Could not access column "X" as "Y"`.** The property does not match
the column type. Use the table in §8. For `jetLongLong` use `AsInt64`, for `jetCurrency` use
`AsCurrency`, for binary columns use `AsRaw`.

**Unicode identifiers.** ESE stores catalog names as UTF-16 and the library reads them as
Unicode. Note that the underlying `...A` API used for the schema calls takes ANSI names, so
prefer ASCII identifiers for tables and columns created through this wrapper.

**How do I defragment?** `Database.Defragment(0, 0, [BatchStart])`, then
`Database.Defragment(0, 0, [BatchStop])` when finished, or pass explicit passes/seconds.

**How do I set a page size, log size or paths?** Only through `MSJet.API` before `JetInit`
(§11), because `TMSJetInstance.Open` does not expose them.

---

*Source files: `MSJet.pas`, `MSJet.API.pas`, `MSJet.Consts.pas`.*