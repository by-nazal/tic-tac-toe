# Sunny Playful — Tic-Tac-Toe (Django)

Aplikasi permainan Tic-Tac-Toe berbasis web dengan antarmuka ceria (*Sunny Playful*) yang dibangun menggunakan kerangka kerja Django. Proyek ini mendukung mode permainan melawan komputer (AI) maupun dua pemain dalam satu perangkat.

## Prasyarat & Teknologi
- Python 3.14
- Django 6.1.4
- HTML5, CSS3, JavaScript

## Cara Menjalankan Proyek
1. Clone repositori ini:
    ```bash
    git clone https://github.com/by-nazal/tic-tac-toe.git
    cd tic-tac-toe
    ```
2. Install Django, siapkan database, lalu jalankan server:
    ```bash
    pip install django
    python manage.py migrate
    python manage.py runserver
    ```
3. Buka `http://127.0.0.1:8000/` di browser.

## Fitur Utama
- **Dua Tingkat Kesulitan:** Mode **Mudah** dan **Susah** dengan algoritma AI (`langkah_cpu`).
- **Deteksi Kemenangan & Seri Otomatis:** Mengecek baris, kolom, dan diagonal serta menyoroti garis kemenangan.
- **Skor Berbasis Session:** Mencatat menang (`X`), kalah (`O`), dan seri, dengan tombol *Ronde Baru* dan *Reset Skor*.
- **Antarmuka Sunny Playful & Responsif:** Desain cerah dengan pop-up modal hasil permainan yang mendukung layar kecil dan Safari.
- **Lokalisasi Indonesia:** Bahasa Indonesia (`id`) dan zona waktu WITA (`Asia/Makassar`).

## Pembagian Tugas Kelompok
- **Nazalah Fitri (#1):** Inisialisasi proyek dan arsitektur dasar Django, pengaturan bahasa/zona waktu, serta kerangka awal `README.md`.
- **Shofa (#2):** Integrasi modul logika (`tictactoe_logika.py`) dan fitur level Mudah/Susah.
- **Gadis (#3):** Logika `views.py`, sesi skor, dan giliran pemain/CPU.
- **Nanda (#4):** Desain papan 3x3 bertema *Sunny Playful* (`index.html`).
- **Latifa Naila (#5):** Pop-up modal pemenang (scroll layar kecil & efek blur Safari) dan finalisasi `README.md`.

## Hak Cipta
© 2026 Kelompok 3 (tidak terdaftar HaKI)

    Latifa Naila (C050425008)
    Nanda Novianty Fitria (C050425016)
    Nazalah Fitri (C050425043)
    Nazwa Sifana Gadis Karo Sinulingga (C050425048)
    Shofaa Nurghinaa (C050425033)

## Penggunaan AI
Pengerjaan proyek ini dibantu AI: Claude (Anthropic).