<div align="center">

# Wanda Khoirunnisa · Portofolio

**Web Developer & UI/UX** · Mahasiswa S1 Sistem Informasi, Telkom University Purwokerto

[**Lihat live demo →**](https://portofolio-wandakhoirunnisa.vercel.app/)

![Preview portofolio](assets/og-image.png)

![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?logo=supabase&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?logo=vercel&logoColor=white)

</div>

## Tentang

Website portofolio pribadi yang aku buat untuk menunjukkan proyek web, desain database, dan UI/UX. Desainnya berangkat dari portofolio Figma-ku sendiri dengan identitas visual bertema database dan terminal, bukan template. Gaya visual ini kupilih supaya struktur halamannya langsung mencerminkan hal yang paling sering kukerjakan: merancang tabel, query SQL, dan antarmuka yang tetap mudah dibaca. Saat ini aku mencari magang di bidang web, backend, full stack, atau UI/UX.

## Fitur

- **Hero langsung informatif** dengan query SQL khas, ringkasan peran, status ketersediaan magang, dan tautan cepat ke proyek serta CV
- **Proyek dengan studi kasus terstruktur & lightbox zoom**: latar belakang, pendekatan, fitur utama, hasil nyata, serta tab sertifikat dengan pratinjau penuh
- **Keahlian interaktif**: klik satu skill berangka untuk melompat ke proyek yang memakainya
- **Playground** dengan tiga tab: Query SQL, ERD interaktif, dan simulasi User Flow
- **Pengalaman & pendidikan** dengan rincian accordion dan item terbaru terbuka default
- **Form kontak** (Web3Forms) dan **buku tamu/komentar** (Supabase) dalam panel lipat agar fokus kontak tetap rapi
- Responsif, ramah aksesibilitas (skip link, focus state, dukungan `prefers-reduced-motion`, label ARIA)

## Proyek yang ditampilkan

| Proyek | Teknologi | Tautan |
|---|---|---|
| **Pigura Matahari**: sistem informasi operasional & portal pelanggan bengkel bingkai | Laravel 13, PHP 8.3, Tailwind CSS, MySQL, REST API Sanctum, Vite | [Demo Live](https://pigura-matahari-kel6-eight.vercel.app/) · [GitHub](https://github.com/wandakh/pigura-matahari-kel6) |
| **Visual Data**: monitoring & visualisasi data penjualan | Laravel, PHP, MySQL, Bootstrap, Chart.js | [GitHub](https://github.com/wandakh/visual-data/tree/rombak-v12) |
| **Catering Database**: basis data layanan catering sehat | MySQL, DBeaver, phpMyAdmin, Laragon | [GitHub](https://github.com/wandakh/healthy-catering-database) |
| **Nugasin**: manajemen tugas & pencegah burnout | Figma, FigJam | [Prototype & desain di Figma](https://www.figma.com/design/q1J5PwrZ7FQYCFnihoTZy5/Nugasin?node-id=0-1) |

## Tech stack

| Bagian | Teknologi |
|---|---|
| Frontend | HTML, CSS, JavaScript (tanpa framework) |
| Font | Inter, Space Grotesk, Plus Jakarta Sans, JetBrains Mono |
| Form kontak | Web3Forms |
| Komentar | Supabase (Postgres + Row Level Security) |
| Analitik | Microsoft Clarity, Vercel Web Analytics |
| Hosting | Vercel |

## Struktur folder

```
.
├── index.html            # markup halaman
├── css/
│   └── style.css         # seluruh styling
├── js/
│   ├── config.js         # konfigurasi publik (Web3Forms, Supabase)
│   ├── hero.js           # mode hero, smooth scroll, parallax
│   ├── projects.js       # carousel, tab, filter, kartu proyek
│   ├── nav.js            # navigasi melayang
│   ├── skills.js         # keahlian interaktif
│   ├── experience.js     # timeline pengalaman
│   ├── contact.js        # form kontak
│   ├── comments.js       # komentar pengunjung
│   ├── effects.js        # warna kontur & riak klik
│   └── analytics.js      # Microsoft Clarity
├── assets/               # gambar, logo, sertifikat, CV
└── supabase/
    └── comments-rls.sql  # kebijakan akses tabel komentar
```

## Menjalankan di lokal

Tidak perlu build. Cukup sajikan foldernya:

```bash
git clone https://github.com/wandakh/portofolio.git
cd portofolio
npx serve .
```

Lalu buka alamat yang muncul di terminal (biasanya `http://localhost:3000`).

## Konfigurasi

Nilai di `js/config.js` memang bersifat publik dan aman terlihat di browser:

- **Web3Forms access key** berfungsi seperti alias email, bukan secret.
- **Supabase publishable key** dibatasi oleh Row Level Security. Terapkan kebijakan di `supabase/comments-rls.sql` supaya pengunjung hanya bisa membaca dan menambah komentar, tidak bisa mengubah atau menghapusnya.

Jangan pernah menaruh `service_role` key atau secret lain di repo ini.

## Kontak

- LinkedIn: [wanda-khoirunnisa](https://www.linkedin.com/in/wanda-khoirunnisa/)
- GitHub: [@wandakh](https://github.com/wandakh)
- Email: wandakh172@gmail.com
