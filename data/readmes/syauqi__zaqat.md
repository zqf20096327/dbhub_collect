# Zaqat

Zaqat is a web app for mosque committees (DKM) to record zakat fitrah, built with Laravel 10. It keeps the people who pay, the people who receive, and the rice and money that come in and go out. The interface is in Indonesian.

## Status

December 2026: this repo is kept online as a reference. It is not actively developed, and it may be reworked later. Most of the code was written in 2023. The last change was a sidebar fix from a contributor in November 2025.

**Do not put this app online as it is, and do not use it with real data.** It has no user roles, it checks very little of what people type in, and Laravel 10 stopped getting security updates in February 2025. The app stores names, addresses, phone numbers and family card numbers, so this matters.

## What it does

For the committee, after login:

- Payers (muzakki): add, edit and delete, with the number of dependants
- Recipients (mustahik): add, edit and delete, with a category
- Recipient categories: add and delete, with the share for each category
- Collection: record, edit and delete zakat paid in rice or money
- Distribution: record, edit and delete zakat given out. The app refuses a new record when there is not enough rice or money left
- Collection and distribution reports, with export to Excel, CSV and PDF
- Articles and a photo gallery for the public site

For visitors:

- Home, about, article, gallery and contact pages
- A counter of the rice and money collected

Zaqat does not take payments online. The committee types in each payment by hand, and the public button opens a WhatsApp chat.

## Built with

- PHP and Laravel 10.6.2, with Laravel Breeze 1.20.1 for login
- MySQL
- Bootstrap 4.5 and DataTables, from the Cuba and Solatec templates in `public/`

## Run it locally

You need:

- PHP 8.1 or 8.2. The locked packages do not install on PHP 8.3 or newer
- The PHP extensions `fileinfo`, `gd`, `pdo_mysql` and `zip`. In XAMPP you may have to turn on `gd` and `zip` in `php.ini`
- Composer 2 and MySQL (XAMPP or Laragon is fine)
- An internet connection, because some scripts and pictures load from other sites

1. Get the code and install the packages.

```bash
git clone https://github.com/syauqi/zaqat.git
cd zaqat
composer install
```

2. Create the settings file and the app key. In Windows CMD, type `copy` in place of `cp`.

```bash
cp .env.example .env
php artisan key:generate
```

3. Create an empty MySQL database named `zaqat`. Then open `.env` and change these lines.

```ini
DB_DATABASE=zaqat
DB_USERNAME=root
DB_PASSWORD=
```

4. Open `database/seeders/DatabaseSeeder.php`. It holds the sample admin account. Change its password before the next step, because the dashboard has no page to change it later.

5. Create the tables, add the starting data and link the upload folder. Do not skip `--seed`. The home page and the totals need that data.

```bash
php artisan migrate --seed
php artisan storage:link
```

6. Start the app.

```bash
php artisan serve
```

Open http://127.0.0.1:8000 for the public site and http://127.0.0.1:8000/login for the dashboard. Sign in with the account from the seeder.

You need Node.js only for the password reset pages. For those, run `npm install` and `npm run build`, and set up a mail server in `.env`.

The contact details, the WhatsApp button and the map are fixed text, not settings. Put in your own before you show the site to anyone. The public pages are in `resources/views/pages/frontend` and `resources/views/includes/frontend`.

## Known limits

- The totals only change when you add a record. They stay the same when you edit or delete one, so they can become wrong.
- Rice is saved in whole kilograms. An amount like 2.5 kg does not fit.
- The home page calls its numbers "distributed", but the rice and money shown are the collected totals. The distribution counter also goes up with each collection.
- There is no year or season. All records stay in one list.
- Recipient categories cannot be edited. The edit page is missing.
- The tables load profile pictures from an outside service, which receives the names of payers and recipients.
- The contact form does not send anything, and the video button is a placeholder.
- The picture of the sample article does not show.
- The only tests are the default ones from Laravel Breeze.

## Credits

- Cuba Admin template by Pixelstrap, for the dashboard
- Solatec template by 7oroof, for the public pages
- [kadarisman](https://github.com/kadarisman), for the sidebar fix in 2025
- Made by Syauqizaidan Khairan Khalaf

## Support

If this project helped you, you can support the author on Trakteer.

<a href="https://trakteer.id/syaufy" target="_blank"><img src="https://cdn.trakteer.id/images/embed/trbtn-red-5.png" height="40" alt="Support on Trakteer"></a>

## License

The author's own code is under the [MIT licence](LICENSE).

The MIT licence does not cover the Cuba and Solatec templates, or the images, fonts and libraries that come with them. They keep their own licences. If you want to reuse this project, get your own licence for the templates or replace them.

## Ringkasan (Bahasa Indonesia)

Zaqat adalah aplikasi pencatatan zakat fitrah untuk DKM masjid, dibuat dengan Laravel 10. Isinya data muzakki dan mustahik, pengumpulan dan distribusi beras atau uang, serta laporan. Aplikasi ini tidak menerima pembayaran online.

**Status (Desember 2026):** repo ini tetap online sebagai referensi. Repo ini tidak dikembangkan secara aktif dan mungkin akan dikerjakan ulang nanti. Jangan dipasang di server publik atau dipakai dengan data asli, karena belum ada pembagian hak akses dan versi Laravel-nya sudah lama.

**Cara menjalankan:**

1. Siapkan PHP 8.1 atau 8.2 (ekstensi `fileinfo`, `gd`, `pdo_mysql`, `zip`), Composer 2 dan MySQL.
2. Clone repo ini, lalu jalankan `composer install`.
3. Salin `.env.example` menjadi `.env`, lalu jalankan `php artisan key:generate`.
4. Buat database `zaqat`, lalu isi `DB_DATABASE`, `DB_USERNAME` dan `DB_PASSWORD` di `.env`.
5. Ganti password akun contoh di `database/seeders/DatabaseSeeder.php`.
6. Jalankan `php artisan migrate --seed`, `php artisan storage:link`, lalu `php artisan serve`.
7. Buka http://127.0.0.1:8000/login dan masuk dengan akun dari seeder.

**Catatan:** total zakat tidak ikut berubah kalau data diedit atau dihapus. Template Cuba dan Solatec tidak termasuk lisensi MIT.
