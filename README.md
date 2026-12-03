# Nama: Khoirunnisa
# NPM : 2371020085
# Kelas : C
# Kelompok : 12

# Sistem Manajemen Pesanan Buket Beauti Craft

## 1. Deskripsi Proyek

Beauti Craft merupakan aplikasi berbasis REST API yang dibuat untuk membantu proses pengelolaan katalog dan pemesanan produk buket. Aplikasi ini dikembangkan menggunakan bahasa pemrograman Python dengan framework Flask serta menerapkan konsep Object-Oriented Programming (OOP).

Proyek ini dibuat sebagai implementasi fundamental pemrograman, arsitektur API, pengolahan data JSON, GitHub, dan containerization menggunakan Docker.

## 2. Fitur Aplikasi

- Menampilkan katalog produk buket.
- Menampilkan informasi harga dan stok buket.
- Membuat pesanan buket.
- Menghitung total harga pesanan.
- Menampilkan daftar pesanan.
- Memvalidasi jumlah pesanan dan ketersediaan stok.
- Memberikan respons kesalahan berdasarkan HTTP status code.

## 3. Teknologi yang Digunakan

- Python
- Flask
- REST API
- JSON
- Object-Oriented Programming (OOP)
- Git dan GitHub
- Docker

## 4. Konsep Pemrograman

Proyek ini menerapkan beberapa konsep fundamental pemrograman:

- Variabel dan tipe data.
- Percabangan dan perulangan.
- Fungsi dan metode.
- Struktur data List dan Dictionary.
- Encapsulation.
- Inheritance.
- Exception Handling.

## 5. Daftar Endpoint API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | / | Menampilkan halaman utama |
| GET | /buket | Menampilkan katalog buket |
| POST | /pesan | Membuat pesanan |
| GET | /pesanan | Menampilkan daftar pesanan |

## 6. HTTP Status Code

| Kode | Keterangan |
|---|---|
| 200 | Permintaan berhasil |
| 201 | Pesanan berhasil dibuat |
| 400 | Data atau permintaan tidak valid |
| 404 | Buket tidak ditemukan |
| 500 | Kesalahan pada server |

## 7. Cara Menjalankan Aplikasi Menggunakan Docker

Pastikan Docker Desktop sudah berjalan.

### Membuat Docker Image

```bash
docker build -t beauticraft .
```

### Menjalankan Container

```bash
docker run -d -p 5000:5000 --name beauticraft-app beauticraft
```

### Mengakses API

```text
http://localhost:5000/
http://localhost:5000/buket
http://localhost:5000/pesanan
```

### Memeriksa Container

```bash
docker ps
```

## 8. Pengujian Aplikasi

Pengujian dilakukan menggunakan Postman dan browser dengan beberapa skenario, yaitu:

- Menampilkan katalog produk.
- Membuat pesanan buket.
- Menampilkan daftar pesanan.
- Menguji jumlah pesanan melebihi stok.
- Menguji nama buket yang tidak tersedia.
- Menguji jumlah pesanan bernilai nol.

## 9. Repository GitHub

Repository proyek: https://github.com/Khoirunnisaaaaa/BeautiCraft
Link video : https://drive.google.com/file/d/1Tf20IKjtvCwkShLfBq6nzTzuWcZP_Fpl/view

## 10. Pengembang

Nama: Khoirunnisa

Program Studi: Sistem Informasi

Proyek: Tugas Terstruktur Fundamental Pemrograman, Arsitektur API, dan Containerization (Docker)
