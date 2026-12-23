# Profil Pribadi

Website profil satu halaman dengan Express.js. Altare dapat mendeteksi aplikasi Node.js dari `package.json` di root repo dan menjalankannya dengan `npm start`.

## Menjalankan lokal

```sh
npm install
npm start
```

Buka `http://localhost:3000`. Server memakai `PORT` (atau `APP_PORT`) yang disediakan hosting, lalu fallback ke port `3000`, dan bind ke `0.0.0.0`.

## Mengganti konten

Edit `public/index.html` untuk mengganti profesi, bio, lokasi, proyek, surel, dan tautan sosial. Nama dibaca dari TiDB melalui endpoint server. Ganti blok ilustrasi di bagian hero dengan foto Anda bila sudah siap. Tampilan dan gaya ada di `public/styles.css`.

## Konfigurasi TiDB

Atur environment variables berikut pada Altare (jangan commit kredensial ke GitHub):

- `TIDB_HOST`: hostname cluster TiDB
- `TIDB_PORT`: port cluster, default `4000`
- `TIDB_USER`: username database
- `TIDB_PASSWORD`: password database
- `TIDB_DATABASE`: nama database, default `webpro`

Untuk lokal, simpan nilai-nilai itu di `.env` pada root repo. Node.js 20.12+ memuat file tersebut saat server mulai. Pastikan `.env` tidak ikut di-commit. Saat deploy dari GitHub, isi variabel yang sama melalui pengaturan environment/secrets App di Altare karena file lokal tidak otomatis ikut ter-deploy.

Server menjalankan `SELECT * FROM profile WHERE \`key\` = 'name' LIMIT 1` pada database `webpro`. Nilai nama dibaca dari kolom `value` (atau `name` jika skema memakai kolom itu). Browser mengambil nama dari `/api/profile/name`; kredensial tetap berada di server.

## Deploy ke Altare

Push repo ini ke GitHub, lalu buat App di Altare dan pilih repository serta branch. Untuk project root, gunakan install command `npm install` dan start command `npm start`. Path pemeriksaan kesehatan tersedia di `/health`.
