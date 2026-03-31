# Proyek Flask HEIC ke PNG 

Proyek ini adalah aplikasi web sederhana yang dibuat dengan Flask untuk mengonversi gambar berformat HEIC ke PNG tanpa mengorbankan kualitas. Aplikasi ini memiliki antarmuka yang minimalis dan responsif, sehingga mudah digunakan.

## Struktur Proyek

Berikut adalah struktur folder dan file dalam proyek ini:

```
flask-heic-to-png
├── app.py
├── static
│   └── style.css
├── templates
│   └── index.html
├── requirements.txt
└── README.md
```

## Deskripsi File

- **app.py**: Titik masuk aplikasi Flask. Di sini, Anda akan mengatur rute untuk mengunggah gambar HEIC dan mengonversinya menjadi PNG. Anda juga akan mengimpor pustaka yang diperlukan untuk menangani konversi gambar.

- **static/style.css**: File ini berisi gaya CSS untuk antarmuka pengguna. Aturan CSS ditulis di sini untuk menciptakan tampilan minimalis dan responsif.

- **templates/index.html**: Template HTML untuk antarmuka pengguna. Di dalamnya, Anda akan membuat formulir untuk mengunggah gambar HEIC dan menampilkan hasil konversi.

- **requirements.txt**: Daftar pustaka Python yang diperlukan untuk menjalankan aplikasi, seperti Flask dan pustaka untuk konversi HEIC ke PNG.

## Langkah-langkah untuk Menjalankan Aplikasi

1. **Buat Struktur Proyek**: Buat folder `flask-heic-to-png` dan buat file serta folder sesuai dengan struktur di atas.

2. **Instal Flask dan Pustaka Lain**: 
   - Buka terminal dan navigasikan ke folder proyek.
   - Jalankan perintah berikut untuk menginstal Flask dan pustaka lainnya:
     ```
     pip install Flask pillow pyheif
     ```
   - Tambahkan pustaka ini ke dalam `requirements.txt`.

3. **Tulis Kode di app.py**: 
   - Impor Flask dan pustaka yang diperlukan.
   - Buat rute untuk halaman utama yang menampilkan formulir unggah.
   - Buat rute untuk menangani unggahan gambar dan konversi.

4. **Buat Antarmuka di index.html**: 
   - Buat formulir untuk mengunggah file HEIC.
   - Tambahkan elemen untuk menampilkan gambar PNG setelah konversi.

5. **Tulis CSS di style.css**: 
   - Tambahkan gaya untuk membuat antarmuka responsif dan minimalis.

6. **Jalankan Aplikasi**: 
   - Jalankan aplikasi dengan perintah:
     ```
     python app.py
     ```
   - Buka browser dan akses aplikasi untuk menguji fungsionalitas.

7. **Perbarui README.md**: 
   - Tambahkan instruksi tentang cara menggunakan aplikasi dan informasi lainnya yang relevan.

## Cara Menggunakan Aplikasi

1. Buka aplikasi di browser Anda.
2. Unggah file gambar berformat HEIC menggunakan formulir yang disediakan.
3. Setelah gambar diunggah, aplikasi akan mengonversi gambar tersebut menjadi format PNG.
4. Gambar PNG yang dihasilkan akan ditampilkan di halaman.

Dengan mengikuti langkah-langkah di atas, Anda dapat dengan mudah membuat dan menjalankan aplikasi web untuk mengonversi gambar HEIC ke PNG menggunakan Flask. Selamat mencoba!
