# SaaS Starter Midtrans

Starter kit open-source untuk membangun aplikasi SaaS dengan Next.js, Supabase, PostgreSQL, dan Midtrans Snap.

Repository ini menggabungkan autentikasi, dashboard, contoh paket, checkout, webhook pembayaran, dan pemberian akses setelah pembayaran. Tujuannya sederhana: menyediakan fondasi yang bisa dipelajari dan dikembangkan, bukan menjual produk SaaS siap pakai.

<p>
  <a href="https://saas-starter-midtrans.vercel.app/">Live demo</a> ·
  <a href="README.en.md">English README</a> ·
  <a href="https://github.com/Bagaas-ind/Saas-starter-midtrans/issues">Issues</a>
</p>

<p>
  <img src="https://img.shields.io/badge/Next.js-15-000000?logo=nextdotjs" alt="Next.js 15">
  <img src="https://img.shields.io/badge/React-19-149ECA?logo=react" alt="React 19">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?logo=typescript" alt="TypeScript">
  <img src="https://img.shields.io/badge/Supabase-3FCF8E?logo=supabase" alt="Supabase">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Midtrans-Snap-00A5E5" alt="Midtrans Snap">
</p>

**Status:** Sandbox MVP verified · Production not verified · MIT License

---

## Tentang project

SaaS Starter Midtrans dibuat sebagai contoh implementasi alur dasar aplikasi SaaS dengan pembayaran melalui Midtrans Snap.

Fitur yang tersedia:

- Registrasi, login, dan session menggunakan Supabase Auth.
- Dashboard untuk melihat paket dan aktivitas transaksi.
- Contoh paket Free, Pro, dan Enterprise.
- Pembuatan transaksi Midtrans Snap dengan harga yang dibaca dari database.
- Endpoint webhook untuk menerima notifikasi pembayaran dan memverifikasi signature.
- PostgreSQL RPC untuk memproses pemenuhan akses setelah pembayaran valid.
- Riwayat transaksi.
- Light mode dan dark mode.

Paket dan fitur di dalamnya merupakan contoh yang perlu disesuaikan dengan kebutuhan aplikasi yang akan dibangun.

## Alur pembayaran

```text
Pengguna memilih paket
        |
        v
POST /api/payment/create
        |
        v
Midtrans Snap Checkout
        |
        v
Midtrans mengirim notifikasi
        |
        v
POST /api/payment/webhook
        |
        v
Verifikasi notifikasi dan proses transaksi
        |
        v
PostgreSQL RPC memperbarui akses
        |
        v
Dashboard menampilkan status terbaru
```

Status pembayaran tidak ditentukan dari redirect browser. Akses diperbarui melalui proses server-side setelah notifikasi Midtrans diverifikasi.

## Hasil pengujian Sandbox

Pada 28 November 2026, satu transaksi Sandbox berhasil diuji dengan hasil berikut:

| Detail | Hasil |
| --- | --- |
| Paket | Pro Builder |
| Nominal | Rp149.000 |
| Status Midtrans | `settlement` |
| Status akun | Pro / Active |
| Akses Pro Analytics | Terbuka |
| Riwayat transaksi | Paid |

Catatan: ini membuktikan satu alur end-to-end Sandbox. Belum berarti semua variasi status, kondisi webhook, atau pembayaran Production telah teruji.

## Teknologi

| Teknologi | Penggunaan |
| --- | --- |
| Next.js 15, React 19 | Framework aplikasi dan UI |
| TypeScript | Type checking |
| Tailwind CSS | Styling |
| Supabase Auth | Autentikasi dan session |
| PostgreSQL | Penyimpanan data, RLS, dan RPC |
| Midtrans Snap | Checkout dan notifikasi pembayaran |
| Zod | Validasi input |
| Vitest | Unit test |

## Menjalankan secara lokal

### Prasyarat

- Node.js 22 atau lebih baru
- npm dan Git
- Project Supabase
- Akun Midtrans Sandbox untuk menguji pembayaran

### 1. Clone repository

```bash
git clone https://github.com/Bagaas-ind/Saas-starter-midtrans.git
cd Saas-starter-midtrans
npm install
```

### 2. Siapkan environment

Buat file `.env.local` dari `.env.example`.

PowerShell:

```powershell
Copy-Item .env.example .env.local
```

Windows CMD:

```cmd
copy .env.example .env.local
```

macOS atau Linux:

```bash
cp .env.example .env.local
```

Isi variabel berikut dengan kredensial project milikmu:

```env
NEXT_PUBLIC_SUPABASE_URL=https://YOUR_PROJECT_ID.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=YOUR_SUPABASE_ANON_KEY
SUPABASE_SERVICE_ROLE_KEY=YOUR_SUPABASE_SERVICE_ROLE_KEY
MIDTRANS_SERVER_KEY=SB-Mid-server-YOUR_SANDBOX_SERVER_KEY
MIDTRANS_SIGNATURE_SECRET_KEY=YOUR_SANDBOX_SIGNATURE_SECRET_KEY
NEXT_PUBLIC_MIDTRANS_CLIENT_KEY=SB-Mid-client-YOUR_SANDBOX_CLIENT_KEY
MIDTRANS_IS_PRODUCTION=false
NEXT_PUBLIC_APP_URL=http://localhost:3000
```

Jangan commit `.env.local`. `SUPABASE_SERVICE_ROLE_KEY`, `MIDTRANS_SERVER_KEY`, dan `MIDTRANS_SIGNATURE_SECRET_KEY` adalah secret server-side. Jangan masukkan keduanya ke kode client atau membagikannya.

### 3. Siapkan database Supabase

1. Buat project Supabase.
2. Buka SQL Editor.
3. Jalankan isi `supabase/schema.sql`.
4. Pastikan tabel dan fungsi berhasil dibuat.

Schema mencakup tabel aplikasi, trigger profil saat signup, paket contoh, RLS, grants, dan RPC fulfillment. Jika database sudah berisi data, tinjau schema dan buat backup sebelum menjalankannya.

### 4. Atur URL autentikasi

Di **Supabase → Authentication → URL Configuration**, untuk pengembangan lokal gunakan:

- Site URL: `http://localhost:3000`
- Allowed Redirect URL: `http://localhost:3000/auth/callback`

Sesuaikan URL saat aplikasi dipasang di domain lain.

### 5. Jalankan aplikasi

```bash
npm run dev
```

Buka http://localhost:3000.

## Troubleshooting webhook HTTP 401

Jika Midtrans mengirim notifikasi tetapi endpoint membalas `401 Invalid signature`, request sudah mencapai route webhook, namun signature yang dihitung aplikasi tidak cocok dengan signature dari Midtrans. Selain perbedaan mode Sandbox/Production, penyebab penting lainnya adalah perubahan kredensial Midtrans pada 28 Oktober 2026: verifikasi notifikasi sekarang menggunakan **Signature Secret Key**, bukan selalu Server Key.

Atur environment variable server-side berikut di Vercel:

- `MIDTRANS_SERVER_KEY`: Server Key untuk membuat transaksi Snap / request API.
- `MIDTRANS_SIGNATURE_SECRET_KEY`: Signature Secret Key untuk memverifikasi `signature_key` notifikasi.
- `MIDTRANS_PREVIOUS_SIGNATURE_SECRET_KEY` (opsional): Signature Secret Key lama sementara saat rotasi agar retry notifikasi lama tetap dapat diverifikasi.

Untuk integrasi lama yang belum memisahkan kedua key, aplikasi masih memakai `MIDTRANS_SERVER_KEY` sebagai fallback jika `MIDTRANS_SIGNATURE_SECRET_KEY` belum diisi. Jika kedua key sudah berbeda, isi Signature Secret Key yang benar; jangan menaruh Server Key di variabel Signature Secret Key.

Langkah pemeriksaan:

1. Pastikan mode Sandbox atau Production di dashboard Midtrans sesuai dengan kredensial dan `MIDTRANS_IS_PRODUCTION` pada deployment Vercel.
2. Buka Midtrans Dashboard → Settings → Access Keys → Payment, lalu salin Signature Secret Key untuk mode yang sama ke `MIDTRANS_SIGNATURE_SECRET_KEY`. Jangan bagikan key ini.
3. Pastikan `MIDTRANS_SERVER_KEY` tetap berisi Server Key yang punya izin membuat transaksi Snap.
4. Jika baru merotasi Signature Secret Key, isi key lama sementara ke `MIDTRANS_PREVIOUS_SIGNATURE_SECRET_KEY`; hapus setelah retry dengan key lama tidak lagi masuk.
5. Terapkan environment variable pada environment Vercel yang benar dan redeploy.
6. Periksa Midtrans Dashboard → Settings → Configuration → See History untuk melihat request body, endpoint, response code, dan retry.

Webhook memverifikasi SHA-512 dari `order_id + status_code + gross_amount + Signature Secret Key`. Endpoint membalas 401 jika signature tidak cocok, 500 jika konfigurasi/database gagal, dan 200 setelah notifikasi berhasil diproses. Untuk transaksi lama yang gagal diproses, cocokkan status melalui dashboard atau GET Status API; email kegagalan webhook bukan bukti bahwa entitlement sudah diperbarui.

## Menguji pembayaran Sandbox

Gunakan kredensial Sandbox dari dashboard Midtrans. Jangan gunakan uang sungguhan untuk pengujian.

1. Pastikan akun Midtrans berada pada mode Sandbox.
2. Masukkan Sandbox Server Key dan Client Key ke `.env.local`.
3. Pastikan `MIDTRANS_IS_PRODUCTION=false`.
4. Atur Payment Notification URL ke `https://YOUR_PUBLIC_HOST/api/payment/webhook`.
5. Jika aplikasi berjalan di localhost, gunakan HTTPS tunnel agar Midtrans dapat mengirim notifikasi.
6. Jalankan ulang aplikasi, login, lalu pilih paket berbayar.
7. Selesaikan checkout menggunakan data simulasi Sandbox.
8. Periksa status transaksi dan akses paket setelah webhook diproses.

## Pemeriksaan lokal

```bash
npm test
npx tsc --noEmit
npm run build
```

| Perintah | Fungsi |
| --- | --- |
| `npm run dev` | Menjalankan development server |
| `npm test` | Menjalankan unit test |
| `npx tsc --noEmit` | Memeriksa TypeScript |
| `npm run build` | Membuat production build |
| `npm run start` | Menjalankan production build |

## Struktur repository

```text
.
├── .github/workflows/
├── docs/assets/
├── src/
│   ├── app/api/payment/
│   ├── app/auth/
│   ├── app/dashboard/
│   ├── components/
│   ├── lib/midtrans/
│   ├── lib/supabase/
│   └── types/
├── supabase/schema.sql
├── .env.example
├── CONTRIBUTING.md
├── SECURITY.md
└── package.json
```

## Batasan saat ini

- Pembayaran menggunakan one-time checkout dengan masa akses 30 hari. Recurring billing dan auto-debit belum tersedia.
- Paket dan fitur dashboard adalah contoh, bukan layanan SaaS lengkap yang otomatis aktif untuk setiap kebutuhan.
- Refund otomatis, prorata, invoice pajak, usage metering, manajemen tim, dan billing portal lengkap belum tersedia.
- Pengujian yang dicatat di repository ini adalah satu transaksi Sandbox. Pembayaran Live/Production belum diverifikasi.

## Verifikasi yang sudah berhasil

Berdasarkan hasil GitHub Actions dan pengujian Sandbox yang tercatat di repository:

- [x] Unit test yang tersedia berhasil dijalankan melalui GitHub Actions.
- [x] Pemeriksaan TypeScript berhasil.
- [x] Production build berhasil dibuat.
- [x] Pengujian webhook untuk signature tidak valid, notifikasi valid, dan notifikasi duplikat berhasil.
- [x] Satu transaksi Midtrans Sandbox Pro Builder senilai Rp149.000 berhasil mencapai status `settlement`, mengaktifkan paket Pro, dan tercatat di riwayat transaksi.

**Catatan:** tanda centang di atas hanya mencakup pengujian yang memang sudah memiliki bukti. Ini bukan bukti bahwa seluruh skenario integrasi, keamanan, atau Production sudah lulus.

## Checklist sebelum Production

Jangan aktifkan Production keys hanya karena pengujian Sandbox berhasil. Selesaikan pemeriksaan berikut terlebih dahulu:

- [ ] Review keamanan independen untuk auth, API, RLS, RPC, dan pengelolaan secret.
- [ ] Integration test pada project Supabase terpisah dengan database baru.
- [ ] Uji webhook duplikat, notifikasi tidak berurutan, retry, dan concurrency.
- [ ] Verifikasi status transaksi Midtrans yang relevan.
- [ ] Terapkan rate limiting, batas ukuran request, monitoring, dan alerting.
- [ ] Siapkan proses refund, dispute, rekonsiliasi, dan customer support.
- [ ] Siapkan HTTPS, domain, callback Production, backup, rotasi secret, dan privacy policy.
- [ ] Lakukan pengujian end-to-end Production secara aman sebelum menerima pelanggan.

Lihat juga [SECURITY.md](SECURITY.md).

## Kontribusi

Bug report, saran, dan perbaikan dokumentasi sangat diterima. Silakan buka issue terlebih dahulu untuk membahas perubahan besar. Untuk kontribusi kode:

1. Fork repository.
2. Buat branch untuk perubahan.
3. Jalankan test dan pemeriksaan yang relevan.
4. Buat Pull Request dengan ringkasan perubahan dan hasil pengujian.

Panduan tambahan tersedia di [CONTRIBUTING.md](CONTRIBUTING.md).

## Lisensi

Didistribusikan di bawah [MIT License](LICENSE).
