# Zaqat

Zaqat adalah aplikasi web untuk membantu DKM masjid mencatat zakat fitrah, dibuat dengan Laravel 10. Isinya data orang yang membayar zakat, data orang yang menerima, serta beras dan uang yang masuk dan keluar. Tampilannya berbahasa Indonesia.

## Status

Desember 2026: repo ini disimpan online sebagai referensi, tidak dikembangkan secara aktif, dan mungkin dikerjakan ulang nanti. Sebagian besar kodenya ditulis pada 2023. Perubahan terakhir adalah perbaikan sidebar dari seorang kontributor pada November 2025.

**Jangan pasang aplikasi ini online apa adanya, dan jangan pakai dengan data asli.** Aplikasi ini belum punya pembagian role pengguna, pengecekan data yang diketik pengguna masih sangat minim, dan Laravel 10 sudah tidak mendapat update keamanan sejak Februari 2025. Ini penting, karena aplikasi ini menyimpan nama, alamat, nomor telepon dan nomor Kartu Keluarga.

## Fitur

Untuk pengurus DKM, setelah login:

- Data Muzakki (pembayar zakat): tambah, edit dan hapus, lengkap dengan jumlah tanggungan
- Data Mustahik (penerima zakat): tambah, edit dan hapus, lengkap dengan kategorinya
- Kategori Mustahik: tambah dan hapus, dengan jumlah hak untuk setiap kategori
- Pengumpulan Zakat: catat, edit dan hapus zakat yang dibayar dengan beras atau uang
- Distribusi Zakat: catat, edit dan hapus zakat yang disalurkan. Aplikasi menolak data baru kalau sisa beras atau uangnya tidak cukup
- Laporan Pengumpulan dan Laporan Distribusi, bisa di-export ke Excel, CSV dan PDF
- Artikel dan galeri foto untuk halaman publik

Untuk pengunjung:

- Halaman beranda, tentang, artikel, galeri dan kontak
- Penghitung jumlah beras dan uang yang terkumpul

Zaqat tidak menerima pembayaran online. Pengurus DKM memasukkan setiap pembayaran secara manual, dan tombol di halaman publik membuka chat WhatsApp.

## Dibuat dengan

- PHP dan Laravel 10.6.2, dengan Laravel Breeze 1.20.1 untuk login
- MySQL
- Bootstrap 4.5 dan DataTables, dari template Cuba dan Solatec di `public/`

## Cara install dan menjalankan di local

Yang kamu butuhkan:

- PHP 8.1 atau 8.2. Versi package yang dikunci di project ini tidak bisa di-install di PHP 8.3 atau yang lebih baru
- Ekstensi PHP `fileinfo`, `gd`, `pdo_mysql` dan `zip`. Di XAMPP, mungkin kamu perlu mengaktifkan `gd` dan `zip` di `php.ini`
- Composer 2 dan MySQL (boleh pakai XAMPP atau Laragon)
- Koneksi internet, karena beberapa script dan gambar dimuat dari website lain

1. Clone kodenya dan install package-nya.

```bash
git clone https://github.com/syauqi/zaqat.git
cd zaqat
composer install
```

2. Buat file pengaturan dan app key. Di CMD Windows, ketik `copy` sebagai pengganti `cp`.

```bash
cp .env.example .env
php artisan key:generate
```

3. Buat database MySQL kosong bernama `zaqat`. Lalu buka `.env` dan ubah baris berikut.

```ini
DB_DATABASE=zaqat
DB_USERNAME=root
DB_PASSWORD=
```

4. Buka `database/seeders/DatabaseSeeder.php`. Di dalamnya ada akun admin contoh. Ganti password-nya sebelum lanjut ke langkah berikutnya, karena dashboard tidak punya halaman untuk menggantinya nanti.

5. Buat tabelnya, isi data awal dan hubungkan folder upload. Jangan lewatkan `--seed`, karena halaman beranda dan perhitungan totalnya membutuhkan data itu.

```bash
php artisan migrate --seed
php artisan storage:link
```

6. Jalankan aplikasinya.

```bash
php artisan serve
```

Buka http://127.0.0.1:8000 untuk halaman publik dan http://127.0.0.1:8000/login untuk dashboard. Login dengan akun dari seeder.

Node.js hanya diperlukan untuk halaman reset password. Untuk halaman itu, jalankan `npm install` dan `npm run build`, lalu atur mail server di `.env`.

Info kontak, tombol WhatsApp dan peta ditulis langsung di kode, bukan lewat pengaturan. Ganti dengan punyamu sendiri sebelum menunjukkan website ini ke siapa pun. Halaman publiknya ada di `resources/views/pages/frontend` dan `resources/views/includes/frontend`.

## Keterbatasan

- Total zakat hanya berubah saat kamu menambah data. Totalnya tidak ikut berubah saat data diedit atau dihapus, jadi angkanya bisa salah.
- Beras disimpan dalam kilogram bulat. Jumlah seperti 2,5 kg tidak bisa disimpan dengan tepat.
- Halaman beranda menyebut angkanya "telah di distribusikan", padahal beras dan uang yang tampil adalah total yang terkumpul. Hitungan distribusinya juga ikut naik setiap ada pengumpulan zakat.
- Tidak ada pembagian per tahun atau per musim zakat. Semua data ada di satu daftar.
- Kategori mustahik tidak bisa diedit. Halaman edit-nya tidak ada.
- Tabel datanya memuat foto profil dari layanan luar, dan layanan itu menerima nama muzakki dan mustahik.
- Form kontak tidak mengirim apa pun, dan tombol videonya hanya placeholder.
- Gambar di artikel contoh tidak muncul.
- Test yang ada hanya test bawaan dari Laravel Breeze.

## Kredit

- Template Cuba Admin oleh Pixelstrap, untuk dashboard
- Template Solatec oleh 7oroof, untuk halaman publik
- [kadarisman](https://github.com/kadarisman), untuk perbaikan sidebar pada 2025
- Dibuat oleh Syauqizaidan Khairan Khalaf

## Dukungan

Kalau project ini membantu kamu, kamu bisa mendukung saya di Trakteer.

<a href="https://trakteer.id/syaufy" target="_blank"><img src="https://cdn.trakteer.id/images/embed/trbtn-red-5.png" height="40" alt="Trakteer Saya"></a>

## Lisensi

Kode buatan saya sendiri memakai [lisensi MIT](LICENSE).

Lisensi MIT tidak mencakup template Cuba dan Solatec, termasuk gambar, font dan library bawaannya. Semuanya tetap mengikuti lisensinya masing-masing. Kalau kamu ingin memakai ulang project ini, urus sendiri lisensi template-nya atau ganti dengan template lain.
