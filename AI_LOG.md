# AI Log — Aplikasi Pelacak Lokasi Perangkat Real-Time

## AI yang Digunakan
- Asisten AI (Gemini)

## Ringkasan Penggunaan AI
AI digunakan sebagai teman diskusi dan asisten belajar untuk membantu:
- Memahami struktur alur aplikasi (backend Flask/SQLite, form & GPS di `index.html`, serta peta interaktif di `map.html`).
- Mengecek logika pembaruan data perangkat, pengurutan data, dan penanganan error/input.
- Merapikan draf dokumentasi (`README.md`, alur pseudocode/flowchart, dan poin presentasi).

## Contoh Prompt yang Digunakan
1. *"Bagaimana alur kerja aplikasi pelacak lokasi dengan Flask, SQLite, form HTML/GPS, dan peta interaktif?"*
2. *"Bagaimana cara menangani input yang tidak valid atau izin lokasi yang ditolak agar aplikasi tidak error?"*
3. *"Bagian kode mana saja yang paling penting untuk dijelaskan pada presentasi dan apa efeknya jika diubah?"*

## Bagian yang Dikerjakan / Disesuaikan Sendiri
- Menyesuaikan konfigurasi aplikasi, daftar kelas (`KELAS_XI`), dan tampilan antarmuka sesuai kebutuhan projek.
- Menjalankan program secara langsung (`python app.py`) dan menguji alur pendaftaran peserta, pengambilan lokasi, tampilan peta, serta penghapusan data.
- Menangani kendala/error nyata selama pengembangan dan memastikan setiap perubahan dipahami alurnya.

## Cara Verifikasi Hasil
- Menjalankan server lokal dan menguji skenario normal maupun skenario error (seperti form/email tidak valid atau izin lokasi ditolak).
- Memeriksa perubahan data pada database/tampilan peta dan memastikan tidak ada bug yang terlewat.

## Pembelajaran yang Didapat
- AI membantu mempercepat proses berpikir dan menemukan arah solusi, tetapi pemahaman kode, pengujian langsung, dan tanggung jawab terhadap hasil akhir tetap harus dilakukan sendiri.
