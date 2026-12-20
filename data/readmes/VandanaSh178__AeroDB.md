# 🚀 AeroDB

**AeroDB** is a low-level, high-performance **Java database storage engine** built from scratch to replicate the internal architecture of industrial-grade databases like **PostgreSQL** and **MySQL** — **without implementing SQL**.

It focuses exclusively on **disk storage, paging, memory management, and indexing**, serving as a foundational layer for building custom databases or query engines.

---

## 📌 Problem Statement

> **How can we efficiently work with terabytes of data using only gigabytes of RAM?**

AeroDB addresses this by implementing:
- Page-based disk storage
- A memory buffer pool to cache hot pages
- Disk-aware indexing for fast lookups

---

## ✨ Key Features

- ✅ Pure Java implementation (no JDBC, no external databases)
- ✅ Fixed-size **4KB page-based storage**
- ✅ Heap files using **slotted-page architecture**
- ✅ Custom binary serialization
- ✅ Disk-backed **B+ Tree index (O(log N))**
- ✅ **LRU-based Buffer Pool** with dirty-page tracking
- ✅ Designed to scale beyond available memory

---

## 🧱 System Architecture
            ┌─────────────┐
            │ Query Layer │   (Not implemented)
            └──────▲──────┘
                   │
    ┌──────────────┴──────────────┐
    │          AeroDB Core         │
    │                              │
    │  ┌──────────┐  ┌─────────┐  │
    │  │ B+ Tree  │  │ HeapFile│  │
    │  └────▲─────┘  └────▲────┘  │
    │       │               │     │
    │  ┌────┴────────────────┴──┐ │
    │  │       Buffer Pool       │ │
    │  └──────────▲─────────────┘ │
    │             │               │
    │        ┌────┴─────┐          │
    │        │ Disk I/O │          │
    │        └──────────┘          │
    └──────────────────────────────┘

    
---

## 🗄️ Disk Storage Model

### Page-Based Storage
- All data is stored in **fixed-size 4KB pages**
- Disk offset calculation:


### Heap Files (Slotted Pages)
- Records stored without global ordering
- Each page contains:
- Page header
- Slot directory
- Record data region
- Supports variable-length records with efficient space reuse

---

## 🌳 Indexing — B+ Tree

To avoid full table scans, AeroDB includes a **disk-optimized B+ Tree index**:

- Self-balancing structure
- **O(log N)** search, insert, and delete
- Each node fits exactly **one 4KB page**
- Internal nodes store navigation keys
- Leaf nodes store `(PageId, SlotId)` pointers
- Optimized to minimize disk seeks

---

## 🧠 Memory Management — Buffer Pool

AeroDB uses a custom **Buffer Pool Manager** to reduce disk I/O:

- **LRU eviction policy**
- Pin / Unpin semantics
- Dirty-page tracking
- Flush-on-eviction for durability

This enables AeroDB to manage datasets far larger than available RAM.

---

## 🛠️ Tech Stack

| Component | Technology |
|---------|-----------|
| Language | Java |
| Build Tool | Gradle |
| Disk I/O | `FileChannel`, `ByteBuffer` |
| Storage | Heap Files (Slotted Pages) |
| Indexing | Custom B+ Tree |
| Dependencies | None (Zero external DB libraries) |

---

## 🎯 Project Scope

AeroDB intentionally **does not implement SQL**.

Its goal is to:
- Expose database internals
- Provide a low-level storage foundation
- Enable future layers such as:
- SQL engines
- Query planners
- Key–value stores

---

## 🧪 Project Status

- Core storage engine implemented
- Heap files and slotted pages functional
- B+ Tree indexing operational
- Buffer pool active and extensible

---

## 🚀 Getting Started

### Prerequisites

- JDK 21 (the Gradle application module configures a Java 21 toolchain).
- Git.

### Clone the repository

```bash
git clone https://github.com/VandanaSh178/AeroDB.git
cd AeroDB
```

### Build and test

On Windows:

```powershell
.\gradlew.bat :app:build
.\gradlew.bat :app:test
```

On macOS/Linux:

```bash
./gradlew :app:build
./gradlew :app:test
```

The project uses the Gradle Wrapper, so a separate Gradle installation is not required. The wrapper downloads the configured Gradle distribution on first use.

## 🔍 What is intentionally out of scope?

AeroDB is a storage-engine project, not a complete relational database. The query layer shown in the architecture is not implemented, and the project does not provide SQL execution. Its focus is the lower-level storage path: pages, heap-file record layout, buffer-pool management, and indexing.

This distinction is important when comparing AeroDB with PostgreSQL or MySQL: those systems are architectural references, not a claim that AeroDB currently provides their full feature set.

## 🧭 Suggested exploration order

1. Start with the page and disk-I/O abstractions to understand how fixed-size pages are represented.
2. Follow the heap-file and slotted-page code to see how records are placed within pages.
3. Trace buffer-pool fetch, pin/unpin, eviction, and dirty-page handling.
4. Explore the B+ Tree implementation and how leaf entries refer to heap-file records.

## 📚 Learning Value

AeroDB is ideal for:
- DBMS coursework
- Systems programming practice
- Understanding real-world database internals

---

⭐ If you’re interested in database internals, feel free to explore or fork the project.


