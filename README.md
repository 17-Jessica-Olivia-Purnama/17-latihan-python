# Aplikasi Pelacak Lokasi Perangkat Real-Time (Device Tracker)

Aplikasi web berbasis **Python (Flask & SQLAlchemy)**, **HTML/JavaScript**, dan **Leaflet.js** untuk verifikasi data peserta serta pemantauan lokasi perangkat secara real-time di peta.

## Deskripsi Singkat
Peserta mengisi formulir verifikasi pada halaman utama (`/`) beserta izin akses lokasi browser (`navigator.geolocation`). Data dan koordinat perangkat dikirim ke server Flask, disimpan ke database SQLite (`device_tracker.db`), dan ditampilkan secara langsung pada halaman peta (`/map`) lengkap dengan urutan kelas dan nama, jejak pergerakan, serta kontrol penghapusan data.

## Fitur Utama
- **Form Verifikasi Peserta (`/`):** Input nama lengkap, pilihan kelas (`KELAS_XI`), email, dan nomor telepon/WhatsApp.
- **Pelacakan Lokasi GPS Otomatis:** Mengambil koordinat `latitude` dan `longitude` perangkat dan mengirimkannya secara berkala ke endpoint `POST /api/device`.
- **Live Map Real-Time (`/map`):** Menampilkan marker perangkat, garis jejak pergerakan, mode tampilan Peta (OpenStreetMap) dan Satelit (Esri), nama lokasi/alamat, urutan kelas dan nama A–Z, serta tombol hapus peserta.

## Cara Menjalankan
1. Pastikan Python dan dependensi (`flask`, `flask-sqlalchemy`) sudah terpasang di lingkungan kerja kamu.
2. Masuk ke folder projek melalui terminal/CMD.
3. Jalankan server aplikasi:
   ```bash
   python app.py
