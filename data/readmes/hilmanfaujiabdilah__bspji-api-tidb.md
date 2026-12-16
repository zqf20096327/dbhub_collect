# API Data Rumah — FastAPI di atas TiDB Cloud (read-only)

Dibuat 7 Des 2026 untuk kelas BSPJI Pertemuan 2 (Selasa 8 Des 2026, §06 API Integration).
Arsitektur demo di kelas: n8n HTTP Request → API ini → TiDB Cloud (`rumah`).

## File
- `main.py` — aplikasi FastAPI (SELECT saja, user siswa read-only)
- `requirements.txt` — fastapi, uvicorn, mysql-connector-python
- `run.sh` — menjalankan API (pastikan tunnel socat jalan, password via env)
- `venv/` — virtualenv aplikasi
- `api.log` — log uvicorn · `tunnel.log` — log public tunnel

## Endpoint
- `GET /` — health + daftar endpoint
- `GET /rumah?kota=Bogor&limit=10` — daftar rumah (limit default 10, maks 100)
- `GET /rumah/{id}` — satu rumah (404 kalau tidak ada)
- `GET /wilayah` — 398 wilayah (opsional `?city=Bogor`)

## Menjalankan ulang (setelah VM restart / proses mati)
```bash
cd ~/workspace/bspji-n8n/api-tidb
nohup bash run.sh > api.log 2>&1 &
# lalu jalankan ulang public tunnel (lihat "URL publik" di bawah) dan catat URL barunya
```

## URL publik — BLOKIR (status 7 Des 2026, 18:45 WIB)
API lokal di `http://127.0.0.1:8000` sudah jalan dan terverifikasi.
URL publik BELUM ADA: semua tunnel gratis dari VM ini diblokir egress proxy:
- cloudflared quick tunnel: `api.trycloudflare.com` -> 403 (log: `tunnel.log`)
- localtunnel: `localtunnel.me` tidak terjangkau (curl 000)
- pinggy / localhost.run (SSH): proxy membuang koneksi non-TLS (log: `pinggy.log`)
Jalur yang disiapkan: deploy ke Render free tier (`render.yaml` — konek
langsung ke TiDB, tanpa tunnel; butuh repo GitHub + isi env var di dashboard
Render). Perintah percobaan tunnel: `start-public-tunnel.sh`.

## Risiko / catatan
- VM restart / redeploy mematikan API + tunnel. Jalankan ulang `run.sh`
  dan tunnel, lalu kirim URL baru ke peserta.
- User DB adalah siswa (SELECT-only): API tidak bisa mengubah data.
- Jangan commit / membagikan password: hanya lewat env var dari file
  `~/workspace/mysql-vm/tidb-siswa-password.txt` (mode 600).
