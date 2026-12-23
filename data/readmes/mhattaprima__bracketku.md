# BracketKu

Platform web manajemen turnamen **Single Elimination** (esports, MLBB, Valorant, futsal, badminton, dll.) dengan generator bagan otomatis lengkap dengan penanganan **`BYE`** yang seimbang.

Dibangun menggunakan **Laravel 13**, **MySQL 8**, **Tailwind CSS v4**, dan **Vanilla JavaScript** dengan penerapan arsitektur **SOLID**.

![CI](https://github.com/mhattaprima/bracketku/actions/workflows/ci.yml/badge.svg)

## Fitur Utama

- **Auto-Generate Bracket + `BYE` Seimbang:** Mendukung 2–32 peserta. Untuk jumlah tim non-pangkat-2 (misalnya 3, 5, 6, 10 tim), sistem otomatis menambahkan slot `BYE` pada unggulan teratas dan memajukan pemenang ke babak berikutnya tanpa *double-BYE*.
- **Pairing Seeding Standar & Acak:** Mendukung mode `Urutan Seed` (`1v8, 4v5, 2v7, 3v6`) dan `Acak (Random)`.
- **Input Skor Interaktif (AJAX Modal):** Validasi ketat (menolak angka negatif & skor seri pada sistem gugur), transaksi DB dengan `lockForUpdate()`, eliminasi tim kalah, promosi pemenang otomatis, dan penentuan **Juara** saat Final selesai.
- **Halaman Publik Shareable (`/t/{slug}`):** Bisa dibagikan ke teman tanpa login, dilengkapi tombol *Salin Link* dan CSS ramah cetak (*Print Bracket*).
- **Manajemen Peserta Lengkap:** Tambah, ubah nama inline, hapus (dengan *re-index* seed otomatis `1..N`), filter pencarian JS, dan acak seed.
- **Public Read-Only JSON API:** Endpoint REST siap pakai untuk integrasi pihak ketiga atau aplikasi mobile.
- **Otorisasi & Keamanan:** Policy kepemilikan (`TournamentPolicy`) berbasis status turnamen (`draft` / `ongoing` / `completed`).

## Tech Stack

- **Backend:** PHP 8.3, Laravel 13
- **Database:** MySQL 8
- **Frontend:** Blade, Tailwind CSS v4, Vanilla JS (Fetch API), Vite 8
- **Testing & Quality:** PHPUnit 12, Laravel Pint, GitHub Actions CI

## Penerapan Prinsip SOLID

| Prinsip | Penerapan di BracketKu | File Terkait |
| :--- | :--- | :--- |
| **S — Single Responsibility** | Setiap class memegang satu tanggung jawab jelas: validasi (`FormRequest`), otorisasi (`TournamentPolicy`), transformasi JSON (`Resources`), label ronde (`RoundLabelFormatter`), dan logika domain terpisah per service (`SlugGenerator`, `TournamentService`, `ParticipantService`, `BracketGeneratorService`, `MatchResultService`, `AuthService`). | `app/Services/*`, `app/Policies/*`, `app/Http/Requests/*`, `app/Http/Resources/*` |
| **O — Open/Closed** | Menambah format turnamen baru (misal Double Elimination) atau mode seeding baru cukup menambahkan implementasi baru dan mendaftarkannya ke registry tanpa mengubah `BracketGeneratorService`. | `BracketStrategyRegistry`, `SeedingStrategyRegistry`, `SingleEliminationStrategy` |
| **L — Liskov Substitution** | Setiap implementasi `BracketStrategyInterface` & `SeedingStrategyInterface` patuh pada kontrak yang sama — terbukti dengan unit test menggunakan `InMemoryMatchRepository` tiruan. | `app/Contracts/Strategies/*`, `tests/Unit/SingleEliminationStrategyTest.php` |
| **I — Interface Segregation** | Kontrak repository dipisah berdasarkan kebutuhan. `TournamentApiController` dan `PublicTournamentController` hanya bergantung pada kontrak baca (`TournamentReadRepositoryInterface`). | `app/Contracts/Repositories/*` |
| **D — Dependency Inversion** | Service dan controller bergantung pada interface, bukan implementasi Eloquent langsung. Seluruh binding diatur terpusat di `AppServiceProvider`. | `app/Providers/AppServiceProvider.php` |

## Skema Database (ERD)

```mermaid
erDiagram
    USERS ||--o{ TOURNAMENTS : organizes
    TOURNAMENTS ||--o{ PARTICIPANTS : has
    TOURNAMENTS ||--o{ MATCHES : contains
    PARTICIPANTS ||--o{ MATCHES : "plays / wins"
    MATCHES ||--o| MATCHES : "next_match_id"

    USERS {
        bigint id PK
        string name
        string email UK
        string password
    }
    TOURNAMENTS {
        bigint id PK
        bigint user_id FK
        string name
        string slug UK
        string category
        string format
        string seeding_mode
        string status
        date start_date
        bigint winner_participant_id FK
    }
    PARTICIPANTS {
        bigint id PK
        bigint tournament_id FK
        string name
        int seed
        boolean is_eliminated
    }
    MATCHES {
        bigint id PK
        bigint tournament_id FK
        smallint round
        smallint match_number
        bigint next_match_id FK
        tinyint next_slot
        bigint participant1_id FK
        bigint participant2_id FK
        int score1
        int score2
        bigint winner_id FK
        boolean is_bye
        string status
        timestamp played_at
    }
```

## Public JSON API

| Method | Endpoint | Keterangan |
| :--- | :--- | :--- |
| `GET` | `/api/tournaments` | Daftar turnamen publik (mendukung filter `?category=`, `?status=`, `?per_page=`) |
| `GET` | `/api/tournaments/{slug}` | Detail turnamen & daftar peserta |
| `GET` | `/api/tournaments/{slug}/bracket` | Bagan pertandingan terkelompok per ronde lengkap dengan label (`Perempat Final`, `Semifinal`, `Final`) |

## Instalasi & Menjalankan Lokal

```bash
# 1. Clone repo & install dependency
git clone https://github.com/mhattaprima/bracketku.git
cd bracketku
composer install
npm install

# 2. Konfigurasi environment (sesuaikan kredensial MySQL)
cp .env.example .env
php artisan key:generate

# 3. Buat database MySQL: `bracketku` (dan `bracketku_testing` untuk PHPUnit)
mysql -u root -e "CREATE DATABASE IF NOT EXISTS bracketku CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
mysql -u root -e "CREATE DATABASE IF NOT EXISTS bracketku_testing CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# 4. Migrasi, seed demo, build aset, dan jalankan server
php artisan migrate --seed
npm run build
php artisan serve
```

### Akun Demo (hasil `DemoTournamentSeeder`)
- **Email:** `demo@bracketku.test`
- **Password:** `password`
- Berisi 2 contoh turnamen:
  1. **Cup Futsal SMK 2026** (6 tim, `draft` — siap dites auto-generate `BYE`)
  2. **MLBB Classmeet Season 4** (8 tim, `ongoing` — QF1 & QF2 selesai, 3 match siap input skor)

## Menjalankan Testing & Linter

```bash
php artisan test
vendor/bin/pint --test
```

## Roadmap Tahapan

- [x] **Tahap 1:** Kerangka proyek Laravel 13, konfigurasi MySQL & struktur folder SOLID
- [x] **Tahap 2:** Migration database (`tournaments`, `participants`, `matches`)
- [x] **Tahap 3:** Eloquent Models, relasi & demo seeders
- [x] **Tahap 4:** Contracts/Interfaces, Repositories & Service Provider bindings (SOLID)
- [x] **Tahap 5:** Auth panitia & `TournamentPolicy`
- [x] **Tahap 6:** Engine `BracketGeneratorService` + strategi Single Elimination (`BYE`) & Seeding
- [x] **Tahap 7:** CRUD turnamen, manajemen peserta & input skor + promosi pemenang
- [x] **Tahap 8:** UI responsif bagan bracket, modal skor (JS) & halaman publik `/t/{slug}`
- [x] **Tahap 9:** Public read-only JSON API (`/api/tournaments/...`)
- [x] **Tahap 10:** Unit & Feature tests + GitHub Actions CI + final dokumentasi

## Lisensi

Proyek ini menggunakan lisensi [MIT](https://opensource.org/licenses/MIT).
