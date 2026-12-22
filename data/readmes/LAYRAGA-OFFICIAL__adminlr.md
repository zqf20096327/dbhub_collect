<div align="center">

<img src="assets/logo.png" alt="ADMINLR" width="170" />

<br />
<br />

<h1>
<span style="font-family: 'Segoe UI', sans-serif; font-size: 3rem; font-weight: 800; letter-spacing: 0.4rem; background: linear-gradient(135deg, #dc2626 0%, #991b1b 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">
ADMINLR
</span>
</h1>

<h3>
<span style="font-family: 'Segoe UI', sans-serif; font-weight: 300; letter-spacing: 0.2rem; color: #888;">
L A Y R A G A &nbsp; A D M I N
</span>
</h3>

<p>
<em>Standalone multi-driver database manager by <a href="https://github.com/LAYRAGA-OFFICIAL">LAYRAGA OFFICIAL</a></em>
</p>

<br />

<a href="https://github.com/LAYRAGA-OFFICIAL/adminlr/releases/latest"><img src="https://img.shields.io/github/v/release/LAYRAGA-OFFICIAL/adminlr?style=for-the-badge&color=dc2626&label=Release&logo=github&logoColor=white" alt="Latest Release"></a>
<a href="https://github.com/LAYRAGA-OFFICIAL/adminlr/stargazers"><img src="https://img.shields.io/github/stars/LAYRAGA-OFFICIAL/adminlr?style=for-the-badge&color=991b1b&logo=github&logoColor=white" alt="GitHub Stars"></a>
<a href="https://github.com/LAYRAGA-OFFICIAL/adminlr/network/members"><img src="https://img.shields.io/github/forks/LAYRAGA-OFFICIAL/adminlr?style=for-the-badge&color=7f1d1d&logo=github&logoColor=white" alt="GitHub Forks"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-dc2626?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="License"></a>
<img src="https://img.shields.io/badge/Made%20in-Indonesia-ef4444?style=for-the-badge&logo=indonesia&logoColor=white" alt="Made in Indonesia">

<br />
<br />

<a href="https://github.com/LAYRAGA-OFFICIAL/adminlr/releases"><img src="https://img.shields.io/badge/Download-v1.0.0%20Releases-dc2626?style=for-the-badge&logo=github&logoColor=white" alt="Releases"></a>
<a href="https://layraga-official.github.io/adminlr/donate.html"><img src="https://img.shields.io/badge/Donasi-Dukung%20ADMINLR-991b1b?style=for-the-badge&logo=heart&logoColor=white" alt="Donasi"></a>

<br />
<br />

<img src="assets/demo.gif" alt="ADMINLR v1.0.0 Demo Preview" width="900" />

<br />
<sub><em>Alur interaktif ADMINLR v1.0.0 — dari login multi-driver, 10 bahasa bendera SVG, manajemen tabel, hingga ERD Studio.</em></sub>

</div>

<br />

<div align="center">

### ✨ Fitur Unggulan

</div>

<table align="center">
<tr>
<td align="center" width="33%">

### 🗄️

**Multi-Driver PDO**

PostgreSQL, MySQL / MariaDB, SQLite, dan Microsoft SQL Server

</td>
<td align="center" width="33%">

### ⚡

**SQL Studio Multi-Perintah**

Dukung `USE db`, komentar, `DELIMITER`, `GO`, dollar-quote, & log per perintah

</td>
<td align="center" width="33%">

### 🛡️

**Proteksi DB Sistem**

Cegah hapus/kosongkan tabel sistem (`mysql`, `postgres`, `master`, dll.)

</td>
</tr>
<tr>
<td align="center">

### 🌍

**10 Bahasa (Bendera SVG)**

ID, EN, ZH, JA, KO, ES, FR, DE, PT, & AR (RTL) tajam di semua OS

</td>
<td align="center">

### 🔔

**Deteksi Update GitHub**

Notifikasi opsional di kapsul split `v1.0.0 | nama_db`

</td>
<td align="center">

### 🕸️

**ERD Studio Draw.io**

7 notasi relasi (Crow's Foot, UML 2.5, Chen, IDEF1X, dll.)

</td>
</tr>
<tr>
<td align="center">

### 🤖

**Auto-Detect & Auto-Setup**

Otomatis deteksi PHP/XAMPP/Laragon/MAMP atau pasang via `winget`/`brew`/`apt`

</td>
<td align="center">

### 🌓

**Dark / Light Responsif**

Tema Obsidian Crimson, strip KPI minimalis, tabel `tabular-nums`, & chip `NULL`

</td>
<td align="center">

### 📦

**1 File PHP & Desktop App**

Siap sebagai `adminlr.php`, Windows `.exe`, macOS `.dmg`, & Linux `.AppImage`

</td>
</tr>
</table>

<br />

<div align="center">

### 🖼️ Preview & Alur Fitur

</div>

<table align="center">
<tr>
<td width="50%" valign="top">

#### 1. Halaman Login Modern

Antarmuka **Obsidian Crimson** yang tajam dengan logo adaptif Dark & Light Mode, kapsul versi `v1.0.0`, serta pemilih bahasa langsung di topbar.

<img src="assets/screenshots/01_login.png" alt="Halaman Login ADMINLR" width="100%" />

</td>
<td width="50%" valign="top">

#### 2. Pilihan Multi-Driver PDO

Terhubung ke **PostgreSQL**, **MySQL / MariaDB**, **SQLite (File Lokal)**, dan **Microsoft SQL Server** cukup dari satu dropdown.

<img src="assets/screenshots/02_multi_driver.png" alt="Multi-Driver PDO" width="100%" />

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### 3. Dukungan 10 Bahasa (Bendera SVG)

Bendera vektor tajam di semua OS (**ID, EN, ZH, JA, KO, ES, FR, DE, PT, AR**) dengan terjemahan instan *lossless* yang tidak mengubah data tabel.

<img src="assets/screenshots/03_multi_language.png" alt="Multi Bahasa ADMINLR" width="100%" />

</td>
<td width="50%" valign="top">

#### 4. Daftar Database & Proteksi Sistem

Tabel simetris dengan badge **`USER`** / **`SISTEM`**, filter langsung, ikon database SVG, serta proteksi hapus untuk database bawaan server.

<img src="assets/screenshots/04_databases.jpg" alt="Daftar Database" width="100%" />

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### 5. Dashboard Tabel & Strip KPI

Strip statistik horizontal (**Total Tabel, Views, Estimasi Baris, Relasi FK**), aksi cepat (`+ Buat Tabel`, `Rutin`, `Trigger`, `SQL Studio`, `ERD`, `Export`), dan filter tabel.

<img src="assets/screenshots/05_tables_dashboard.jpg" alt="Dashboard Tabel & KPI" width="100%" />

</td>
<td width="50%" valign="top">

#### 6. Buat Tabel Baru + Pratinjau SQL Live

Preset kolom cepat (`id AI PK`, `nama`, `email UQ`, `status`, `created_at`), checkbox **`AI` (Auto Increment)** lintas 4 driver, dan pratinjau SQL otomatis.

<img src="assets/screenshots/06_create_table.jpg" alt="Buat Tabel Baru" width="100%" />

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### 7. Grid Data Interaktif (Browse)

Filter kolom server-side (`LIKE`, `=`, `IS NULL`), pencarian cepat di halaman, edit baris modal, duplikat, hapus massal, dan export **CSV / JSON / SQL**.

<img src="assets/screenshots/07_browse_data.jpg" alt="Grid Data Orders" width="100%" />

</td>
<td width="50%" valign="top">

#### 8. ERD Studio Interaktif

Visualisasi relasi database bergaya Draw.io dengan **7 notasi** (**Crow's Foot, UML Class, Chen / Flowchart, IDEF1X, Orthogonal, Bezier, Straight**), zoom/fit, dan ekspor DDL.

<img src="assets/screenshots/08_erd_studio.jpg" alt="ERD Studio ADMINLR" width="100%" />

</td>
</tr>
</table>

<br />

<div align="center">

### 🚀 Cara Pakai & Download

</div>

#### 📥 Download Rilis

Ambil **`adminlr.php`**, launcher otomatis, atau paket desktop (`.exe`, `.dmg`/`.zip`, `.AppImage`) di halaman [**GitHub Releases**](https://github.com/LAYRAGA-OFFICIAL/adminlr/releases).

#### 🤖 Cara 1: Launcher Auto-Detect & Auto-Setup *(Paling Mudah)*

Script otomatis mencari PHP di sistem (**PATH, XAMPP, Laragon, MAMP, Homebrew**). Jika sudah ada, langsung terhubung tanpa unduh apa pun. Jika belum ada, otomatis menawarkan instalasi!

* **Windows:** klik ganda `run_adminlr_windows.bat` *(auto-install via `winget` jika PHP belum ada)*

* **macOS / Linux:** jalankan `chmod +x run_adminlr_mac_linux.sh && ./run_adminlr_mac_linux.sh` *(auto-install via `brew`/`apt`/`dnf`/`pacman`)*

#### 💻 Cara 2: Server Bawaan PHP

```
git clone https://github.com/LAYRAGA-OFFICIAL/adminlr.git
cd adminlr
php -l adminlr.php
php -S localhost:8080 adminlr.php

```

Buka di browser: **http://localhost:8080**

#### 🖥️ Cara 3: Build Aplikasi Desktop (`.exe` / `.dmg` / `.AppImage`)

```
cd desktop
npm install
npm run build:win    # Windows .exe (NSIS + Portable)
npm run build:mac    # macOS .dmg + .zip
npm run build:linux  # Linux .AppImage + .tar.gz

```

> Repositori ini sudah dilengkapi **GitHub Actions** (`.github/workflows/release.yml`) yang otomatis membangun `.exe`, `.dmg`, dan `.AppImage` lalu melampirkannya ke **GitHub Releases** setiap kali tag `v*` di-push.

> ⚠️ **Keamanan:** Hapus atau batasi akses `adminlr.php` (IP allowlist / HTTP Auth) saat dipakai di server produksi publik.

<br />

<div align="center">

### 📚 Dokumentasi

</div>

<div align="center">

| 📖 | 🚀 | 💖 | 🤝 | 
| ----- | ----- | ----- | ----- | 
| [Instalasi](https://www.google.com/search?q=docs%2FINSTALLATION.md) | [Catatan Rilis](https://www.google.com/search?q=RELEASE_NOTES_v1.0.0.md) | [Donasi](https://www.google.com/search?q=donate.html) | [**Kontribusi**](CONTRIBUTING.md) | 
| Panduan lokal & `.exe` | Perubahan `v1.0.0` | Halaman dukungan gratis | Cara ikut mengembangkan | 

</div>

<br />

<div align="center">

### 🛠️ Teknologi

</div>

<div align="center">

<img src="https://img.shields.io/badge/PHP-777BB4?style=for-the-badge&logo=php&logoColor=white" alt="PHP">
<img src="https://img.shields.io/badge/PDO-4F5B93?style=for-the-badge&logo=php&logoColor=white" alt="PDO">
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL">
<img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL">
<img src="https://img.shields.io/badge/MariaDB-003545?style=for-the-badge&logo=mariadb&logoColor=white" alt="MariaDB">
<img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
<img src="https://img.shields.io/badge/SQL%20Server-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white" alt="SQL Server">
<img src="https://img.shields.io/badge/Electron-47848F?style=for-the-badge&logo=electron&logoColor=white" alt="Electron">
<img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5">
<img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3">
<img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">

</div>

<br />

<div align="center">

### 🤝 Kontribusi

</div>

Kami menerima kontribusi dari siapa saja!

<table align="center">
<tr>
<td align="center">🐛<br><b>Lapor Bug</b><br><a href="https://github.com/LAYRAGA-OFFICIAL/adminlr/issues/new">Buat issue</a></td>
<td align="center">💡<br><b>Usul Fitur</b><br><a href="https://github.com/LAYRAGA-OFFICIAL/adminlr/issues/new">Buat issue</a></td>
<td align="center">📖<br><b>Perbaiki Docs</b><br><a href="CONTRIBUTING.md">Lihat panduan</a></td>
<td align="center">⭐<br><b>Kasih Bintang</b><br><a href="https://github.com/LAYRAGA-OFFICIAL/adminlr">Di GitHub</a></td>
</tr>
</table>

Baca [CONTRIBUTING.md](CONTRIBUTING.md) dulu sebelum mulai.

<br />

<div align="center">

### 📜 Lisensi

**MIT License** — bebas dipakai, dimodifikasi, dan didistribusikan.

Lihat [LICENSE](https://www.google.com/search?q=LICENSE) untuk detail.

<br />
<br />

<img src="assets/logo.png" alt="ADMINLR" width="76" />

<br />

<sub>Dibuat dengan ❤️ di Indonesia 🇮🇩</sub>

<br />

<strong>
<a href="https://github.com/LAYRAGA-OFFICIAL">LAYRAGA OFFICIAL</a>
</strong>

<br />
<br />

⭐ **Kalau ADMINLR bermanfaat, kasih bintang di GitHub!** ⭐

</div>

## 🏆 GitHub Trophies & Pencapaian

<div align="center">

<a href="https://github.com/julmensir">
<img src="https://github-trophies.vercel.app/?username=julmensir&theme=radical&no-frame=true&no-bg=true&margin-w=10&margin-h=10&column=6" alt="GitHub Trophies" width="100%" />
</a>

</div>

## 🌐 Komunitas & Media Sosial Resmi

<div align="center">

<a href="https://www.instagram.com/layraga.official/"><img src="https://img.shields.io/badge/Instagram-%40layraga.official-dc2626?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram"></a>
<a href="https://www.youtube.com/@layraga.official"><img src="https://img.shields.io/badge/YouTube-%40layraga.official-991b1b?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube"></a>
<a href="https://www.tiktok.com/@layraga.official"><img src="https://img.shields.io/badge/TikTok-%40layraga.official-110c0e?style=for-the-badge&logo=tiktok&logoColor=white" alt="TikTok"></a>
<a href="https://www.threads.net/@layraga.official"><img src="https://img.shields.io/badge/Threads-%40layraga.official-24161b?style=for-the-badge&logo=threads&logoColor=white" alt="Threads"></a>
<a href="https://x.com/layraga_official"><img src="https://img.shields.io/badge/X-%40layraga__official-181014?style=for-the-badge&logo=x&logoColor=white" alt="X"></a>
<a href="https://github.com/LAYRAGA-OFFICIAL"><img src="https://img.shields.io/badge/GitHub-LAYRAGA--OFFICIAL-7f1d1d?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>

<br /><br />

<a href="https://layraga-official.github.io/adminlr/"><img src="https://img.shields.io/badge/Website-Landing%20Page-dc2626?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Website"></a>
<a href="https://layraga-official.github.io/adminlr/donate.html"><img src="https://img.shields.io/badge/Donasi-Saweria%20%7C%20Trakteer%20%7C%20Ko--fi-991b1b?style=for-the-badge&logo=heart&logoColor=white" alt="Donasi"></a>

</div>
