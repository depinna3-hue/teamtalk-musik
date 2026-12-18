# TeamTalk Musik — Paket Terkunci

Robot musik TeamTalk 5 versi Rust v0.4.1, dibagikan sebagai binary terkunci:
tinggal pasang dan jalankan, isi programnya tidak dibuka.

**Developer: Emon**

## Cara pasang

1. Download paketnya dari halaman Release repo ini, lalu ekstrak.
2. Buka `config.env`, isi dengan milikmu sendiri:
   - `TT_HOST` alamat server TeamTalk kamu
   - `TT_TCP_PORT` dan `TT_UDP_PORT` port servernya
   - `TT_USERNAME` dan `TT_PASSWORD` akun robot kamu
   - `TT_CHANNEL` channel rumah robot, contoh `/gudang bot/`
   - `TT_CHANNEL_PASSWORD` sandi channel, kosongkan kalau tidak ada
   - `TT_NICKNAME` nama robot, bawaan `TeamTalk Musik`
3. Isi `admins.txt` dengan username TeamTalk kamu (satu baris satu username).
4. Jalankan:
   - Panel Pterodactyl: startup `python3 -u main.py` (main.py hanya penunjuk ke binary)
   - Linux biasa: `./teamtalk-musik`

Start pertama agak lama: library TeamTalk dirangkai dan ffmpeg diunduh
otomatis sekali saja. Sesudah itu robot login dan masuk channel sendiri.

## Catatan

- Linux x86-64 saja.
- Cookies YouTube opsional: taruh `cookies.txt` format Netscape di folder
  ini lalu aktifkan `TT_COOKIES=cookies.txt` di `config.env`.
- File inti robot terkunci dan dicek integritasnya saat start. Kalau file
  inti berubah atau rusak, robot menolak jalan — pasang ulang paket resminya.
- Jangan bagikan `config.env` dan `cookies.txt` kamu ke siapa pun.
