# Discord Agents Gateway

Gateway Discord bergaya **Hermes Agent** untuk mengontrol **Google Antigravity CLI (`agy`)** dan **OpenAI Codex CLI (`codex`)** langsung dari Discord (HP maupun desktop) lewat dedicated channel atau DM.

Kedua bot memakai satu instalasi Python. Setiap bot punya konfigurasi, sesi, dan service sendiri.

| Agen | Argumen | Konfigurasi | Sesi per channel | Unit systemd |
| --- | --- | --- | --- | --- |
| Antigravity | `--agent agy` | `.env.agy` | `state.agy.json` | `agy-gateway.service` |
| Codex | `--agent codex` | `.env.codex` | `state.codex.json` | `codex-gateway.service` |

## Fitur

- **Chat di server dan DM**. Isi `DISCORD_ALLOWED_USER_IDS` dengan ID pengguna yang diizinkan. Kosongkan `DISCORD_CHANNEL_IDS` untuk semua channel atau batasi ke ID tertentu. Atur DM dengan `DISCORD_ALLOW_DM`.
- **Beberapa bot di satu server**. Gunakan `DISCORD_REQUIRE_MENTION=true` agar bot merespons tag. Pengecualian dapat diatur lewat `DISCORD_FREE_RESPONSE_GUILD_IDS` dan `DISCORD_FREE_RESPONSE_CHANNEL_IDS`. Untuk menyertakan konteks channel lain, sebut `#nama-channel`. Jika riwayat terlalu panjang, bot memprioritaskan pesan terbaru dan menampilkannya secara kronologis.
- **Sesi dan progres**. Setiap agen menjalankan satu tugas per channel. Channel lain tetap bisa dipakai. Gunakan `/stop` untuk membatalkan dan `/new` untuk memulai sesi baru. Progres diperbarui langsung dan jawaban panjang dibagi mengikuti batas Discord.
- **Lampiran**. Bot menyimpan file masuk di `.gateway_uploads/`. Codex menerima gambar lewat `-i`. Baris `MEDIA:<path>` pada hasil akhir meminta bot mengirim file ke Discord.
- **Memori Hermes**. Keduanya mendukung `SOUL.md`, `USER.md`, dan `MEMORY.md` dalam mode `off`, `readonly`, atau `readwrite`. Antigravity juga menyediakan `AGY_MEMORY.md` dan server MCP di `agy_gateway/mcp_memory.py`.

| Perintah Discord (awalan `/` atau `!`) | Tersedia di |
| --- | --- |
| `/new`, `/stop`, `/status`, `/model`, `/workdir`, `/resume`, `/usage`, `/quota`, `/help` | Keduanya |
| `/mode`, `/compact`, `/reload`, `/curator`, `/search` | Antigravity |
| `/effort`, `/sandbox` | Codex |

Ketik `/model` tanpa argumen untuk membuka pilihan model. Di Antigravity, `/search` mencari histori Antigravity dan Hermes lewat SQLite FTS5. Perintah `/compact` memindahkan ringkasan ke sesi baru hanya setelah sesi itu berhasil dibuat.

## 1. Siapkan bot Discord

Jika menjalankan kedua agen, buat dua aplikasi Discord dan gunakan token yang berbeda.

1. Buka [Discord Developer Portal](https://discord.com/developers/applications) → **New Application**.
2. Masuk tab **Bot** → **Add Bot** → **Reset Token** → simpan token-nya.
3. Di tab **Bot**, aktifkan **Message Content Intent** di bagian *Privileged Gateway Intents*.
4. Masuk tab **OAuth2 → URL Generator**:
   - Scopes: `bot`, `applications.commands`
   - Bot Permissions: `View Channels`, `Send Messages`, `Read Message History`, `Attach Files`
5. Buka URL yang muncul dan invite bot ke server Discord kamu.
6. Aktifkan **Developer Mode** di Discord app (Settings → Advanced), lalu klik kanan profilmu → **Copy User ID**, dan klik kanan channel tujuan → **Copy Channel ID**.

---

## 2. Konfigurasi dan jalankan gateway

Gunakan Python 3.11+ dan login ke CLI yang akan dipakai, [Antigravity](https://antigravity.google) atau [Codex](https://developers.openai.com/codex/cli/). Jalankan dari root repo.

```bash
./setup.sh
```

Untuk instalasi baru, jalankan wizard sesuai agen. Alternatifnya, salin `.env.example` ke file konfigurasi agen dan isi secara manual.

```bash
./.venv/bin/python gateway.py --agent agy setup
./.venv/bin/python gateway.py --agent codex setup
```

Jalankan masing-masing bot di terminal terpisah.

```bash
./.venv/bin/python gateway.py --agent agy start
./.venv/bin/python gateway.py --agent codex start
```

Untuk konfigurasi khusus, kedua CLI menerima `--env` dan `--env-file` saat `setup`, `start`, dan `service`. Misalnya, gunakan `./.venv/bin/python gateway.py --agent codex --env /srv/bots/.env.codex start`.

### Upgrade dari versi lama

- Wizard baru menulis ke `.env.agy` atau `.env.codex`. Jika file tersebut belum ada, `start` dan `service` dapat memakai `.env` lama sesuai `GATEWAY_AGENT` atau pengaturan CLI. File lama tanpa penanda agen dianggap milik Antigravity.
- Saat pertama dijalankan, agen menyalin data dari `state.json` jika file sesi agen belum ada. Antigravity mengambil entri dengan `conversation_id` dan Codex mengambil entri dengan `thread_id`. File asal tetap utuh. ID yang sudah hilang dari file asal tidak dapat dipulihkan dari file itu.
- Nilai lama `GATEWAY_STATE_FILE=state.json` juga memakai pemisahan otomatis. File sesi bawaan berada di direktori konfigurasi. Jika instalasi lama menyimpan sesi di tempat lain, isi `GATEWAY_STATE_FILE` dengan path absolut ke `state.json` lama agar migrasi berjalan di direktori itu. Untuk nama file khusus, gunakan path absolut berbeda bagi setiap agen.

### Service systemd

Buat ulang unit saat memperbarui instalasi lama agar perintah start mengunci pilihan agen dan file konfigurasi. Jalankan hanya baris untuk agen yang dipakai.

```bash
./.venv/bin/python gateway.py --agent agy service
./.venv/bin/python gateway.py --agent codex service
sudo cp agy-gateway.service /etc/systemd/system/
sudo cp codex-gateway.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now agy-gateway
sudo systemctl enable --now codex-gateway
```

Jika service sudah aktif, jalankan `sudo systemctl restart agy-gateway` atau `sudo systemctl restart codex-gateway` untuk menerapkan perubahan. Pantau log dengan `sudo journalctl -u agy-gateway -u codex-gateway -f`.
