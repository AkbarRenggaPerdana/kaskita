# Kas Kita, Catatan Keuangan Sederhana

Aplikasi web sederhana untuk mencatat pemasukan dan pengeluaran lalu menghitung saldo secara otomatis. Dibangun untuk Tugas Terstruktur Kompre: Implementasi Fundamental Pemrograman, Arsitektur API, dan Containerization Docker.

## Identitas Mahasiswa

Nama: Akbar Rengga Perdana
NIM: 2371020124
Kelas: 7B
Repositori GitHub: https://github.com/AkbarRenggaPerdana/kaskita.git
Video Tutorial Google Drive: https://drive.google.com/file/d/1uqi1VvCa59tDWgg9Bop9aB0yMtAtsr69/view?usp=sharing

## Fitur

Catat pemasukan dan pengeluaran dengan keterangan, jumlah, tanggal, dan kategori.
Lihat saldo saat ini, total pemasukan, dan total pengeluaran di halaman utama.
Cari transaksi berdasarkan keterangan atau kategori, dan saring berdasarkan jenis.
Hapus transaksi yang salah catat.
Halaman demo sederhana di alamat utama yang memakai API ini.

## Data Awal

Total pemasukan Rp70.000 dari dua pemasukan: Uang saku mingguan Rp50.000 dan Uang saku tambahan Rp20.000.
Total pengeluaran Rp60.000 dari empat pengeluaran: Jajan kantin Rp15.000, Beli buku tulis Rp20.000, Ongkos ojek Rp10.000, dan Beli pulsa Rp15.000.
Saldo awal Rp10.000.

## Konsep yang diterapkan untuk rubrik

Variabel, operator, percabangan, perulangan: ada di app/main.py untuk validasi, filter, dan hitung saldo, serta di app/model.py.
Function dan method terstruktur: wajib_isi, parse_jumlah, parse_tanggal, seed_data, buat_transaksi, hitung_saldo, dan method di tiap class.
Struktur data List dan Dictionary: transaksi_db berupa Dictionary, daftar hasil filter berupa List.
Encapsulation: jumlah disimpan privat sebagai _jumlah, dibaca lewat property jumlah.
Inheritance: Pemasukan dan Pengeluaran mewarisi Transaksi.
Polymorphism: efek_saldo dan jenis_transaksi berbeda per jenis, Pemasukan menambah saldo, Pengeluaran mengurangi saldo.
REST API dan JSON: semua endpoint mengembalikan JSON.
Error handling: try except di tiap route, 400 untuk input kosong atau salah, 404 untuk data tidak ditemukan, 500 untuk error server.

## Struktur repositori

Backend, folder app:
app/main.py: Flask API, error handling, dan titik masuk aplikasi
app/__init__.py: Penanda package backend
app/database.py: Penyimpanan sementara dan data awal
app/model.py: Class Transaksi, Pemasukan, dan Pengeluaran
app/schemas.py: Validasi bentuk dan isi data masuk
app/swagger.json: Spesifikasi OpenAPI untuk Swagger UI

Frontend:
frontend/index.html: Halaman demo
frontend/api.js: Konektor ke backend, semua fetch ke API ada di file ini
frontend/style.css: Tampilan halaman demo, terpisah dari HTML

Lainnya:
requirements.txt: Flask dan flask-swagger-ui, di luar kedua folder
Dockerfile: Membungkus aplikasi ke container
docker-compose.yml: Menjalankan aplikasi dengan satu perintah, nilai tambah
README.md: Dokumen ini

## Endpoint API

GET / : Halaman demo
GET /api/docs : Dokumentasi Swagger UI, bisa coba endpoint langsung dari browser
GET /api/swagger.json : Spesifikasi OpenAPI
GET /api/health : Cek server hidup
GET /api/ringkasan : Total pemasukan, total pengeluaran, saldo, dan total transaksi
GET /api/transaksi?cari=&jenis= : Daftar transaksi, bisa cari dan saring
GET /api/transaksi/T001 : Detail satu transaksi
POST /api/transaksi : Tambah transaksi, isi keterangan, jumlah, jenis, tanggal, kategori
DELETE /api/transaksi/T001 : Hapus transaksi

Contoh isi POST tambah pemasukan:
{"keterangan": "Uang saku mingguan", "jumlah": 50000, "jenis": "pemasukan", "tanggal": "2026-11-30", "kategori": "Uang Saku"}

## Menjalankan di lokal tanpa Docker

pip install -r requirements.txt
python app/main.py
Buka http://localhost:5000

## Menjalankan dengan Docker

docker build -t kaskita-app .
docker run -p 5000:5000 kaskita-app
Buka http://localhost:5000

Atau dengan compose:
docker compose up --build

Catatan: Uji docker build dan docker run di laptop sendiri sebelum merekam video.

## Contoh uji cepat dengan curl

Daftar transaksi:
curl http://localhost:5000/api/transaksi

Ringkasan saldo:
curl http://localhost:5000/api/ringkasan

Tambah pemasukan, berhasil 201:
curl -X POST http://localhost:5000/api/transaksi -H "Content-Type: application/json" -d '{"keterangan": "Uang saku tambahan", "jumlah": 20000, "jenis": "pemasukan"}'

Error: transaksi tidak ditemukan, 404:
curl http://localhost:5000/api/transaksi/T999

Error: input kosong, 400:
curl -X POST http://localhost:5000/api/transaksi -H "Content-Type: application/json" -d '{"keterangan": "", "jumlah": 10000, "jenis": "pengeluaran"}'

Error: jenis salah, 400:
curl -X POST http://localhost:5000/api/transaksi -H "Content-Type: application/json" -d '{"keterangan": "Jajan", "jumlah": 10000, "jenis": "lain"}'

Error: jumlah bukan angka, 400:
curl -X POST http://localhost:5000/api/transaksi -H "Content-Type: application/json" -d '{"keterangan": "Jajan", "jumlah": "sepuluh ribu", "jenis": "pengeluaran"}'

## Rencana commit 7 bertahap

1. Inisialisasi proyek dan README
2. Tambah model, database, dan schemas dengan OOP
3. Tambah REST API dan penanganan error
4. Tambah halaman demo frontend
5. Tambah data awal dan ringkasan saldo
6. Tambah Dockerfile
7. Tambah docker compose dan lengkapi README

## Cara push supaya riwayatnya bertahap

Buat repositori publik kosong di GitHub, tanpa README dari GitHub.
Di laptop sendiri, atur nama dan email Git ke nama dan email sendiri, lalu init di folder proyek.
Tambah file dan commit satu satu sesuai rencana 7 di atas, jangan upload semua sekaligus.
Jalankan dan uji tiap tahap sebelum commit berikutnya, supaya tiap commit memang jalan.
Push di akhir, atau push tiap selesai satu commit, supaya riwayat di GitHub terlihat bertahap dan sesuai tanggal pengerjaan sendiri.
