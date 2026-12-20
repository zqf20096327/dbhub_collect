# Running 1,000 Standalone SQLite Databases Inside SQL Server

**Author:** Trevor Dwyer (`SQLARTIST`) — November 2026

Companion code, T-SQL schema, diagrams, and article files for **Running 1,000 standalone SQLite databases inside SQL Server (*The Shape Was the Same*)**.

## What Is Inside This Bundle

```text
├── README.md
├── images/
│   ├── fig1_iameta_ontology.png
│   ├── fig2_row1_row2_sqlite_table.png
│   ├── fig3_sqlite_ram_and_filegroups.png
│   ├── fig4_sqlvos_selective_wake_funnel.png
│   └── fig5_three_practical_worlds.png
├── src/
│   ├── SqliteClrV3.cs              # P/Invoke wrapper over C:\Windows\System32\winsqlite3.dll
│   └── Build-SqliteClrV3.ps1       # Compiles SqliteClrV3.dll & prints SHA-512 assembly hash
├── sql/
│   ├── 01_Create_Database_And_Filegroups.sql  # [FG_HotMeta], 4-file [FG_ColdBlobs], [FG_DeltaLog]
│   ├── 02_Register_SQLCLR_And_Schema.sql      # Assembly + Manifest, VECTOR(384), Binary & Delta tables
│   └── 03_Run_650MP_And_1000ISP_Harness.sql   # 650-MP builder + zero-tempdb-LOB Selective Wake Funnel
└── sqlvos/
    └── sqlvos_worker.py            # Out-of-process 127.0.0.1 FastAPI CUDA worker for RTX GPUs
```

## Quick Start (Windows 11 / Windows Server + SQL Server 2025)

1. **Compile `SqliteClrV3.dll`:**
   Open PowerShell and run:
   ```powershell
   .\src\Build-SqliteClrV3.ps1
   ```
   Windows 11 and Windows Server already ship `winsqlite3.dll` in `C:\Windows\System32`, so no third-party SQLite binaries are needed.

2. **Create the Filegroups & Schema:**
   Run `sql/01_Create_Database_And_Filegroups.sql` followed by `sql/02_Register_SQLCLR_And_Schema.sql` in SSMS.

3. **Build & Query the 650-MP Cluster:**
   Run `sql/03_Run_650MP_And_1000ISP_Harness.sql` to generate 650 standalone `.sqlite` databases (`6,500,000` synthetic speeches across four striped `[FG_ColdBlobs]` `.ndf` files), populate `dbo.MachineManifest` and `dbo.MachineVectors` on `[FG_HotMeta]` (`2.19 MB` total footprint), and mount only the 3 matching Conservative energy-transition `.sqlite` databases in RAM via `sqlite3_deserialize()`.

## Licensing & Benchmark Note (Clause 5)

* **SQLite (`winsqlite3.dll`)** is in the public domain with zero restrictions on benchmarking.
* **SQL Server 2025** includes the standard Clause 5 benchmark disclosure restriction across all editions (including Developer Edition). Accordingly, the article and diagrams in this bundle publish only architectural mechanics, storage footprints, candidate pruning ratios, and standalone public-domain SQLite in-RAM timings.
