# Sistem Kasir Toko Sembako

Proyek Basis Data Terintegrasi. Isinya database MySQL untuk kasir toko sembako dan aplikasi desktop
(Python) yang terhubung ke database itu.

Anggota kelompok:

- I Ketut Yogi Apriana Merta (2515101024)
- Gede Maha Pradipta Senjaya (2515101001)
- Rosen Pardingatan Sitinjak (2515101083)

Repository ini diunggah oleh Rosen.

## Isi folder

- `laporan/` : Laporan I (rancangan) dan Laporan II (implementasi), format PDF
- `database/` : `project_database.sql` (6 tabel dan data contoh) dan `query_analitis.sql` (query SQL)
- `aplikasi/` : source code aplikasi kasir

## Tentang databasenya

Ada 6 tabel: `kategori`, `barang`, `pengguna`, `transaksi`, `detail_transaksi`, dan `pembayaran`.

Satu nota (`transaksi`) bisa berisi banyak barang, jadi isi notanya disimpan di `detail_transaksi`
sebagai tabel penghubung antara nota dan barang. Pembayaran di toko selalu lunas saat itu juga, tidak ada
cicilan, jadi tiap nota hanya punya satu data di `pembayaran`.

## Cara menjalankan

Yang dibutuhkan: Python 3.10 ke atas, dan MySQL 8.0.16 ke atas (atau MariaDB 10.2 ke atas).

1. Buka MySQL Workbench, lalu buka `database/project_database.sql` dan jalankan seluruh isinya.
   Script ini membuat database `kasir_toko_sembako`, dan boleh dijalankan berulang kali.
2. Pasang library:
   ```
   pip install customtkinter mysql-connector-python
   ```
3. Kalau MySQL kamu memakai password, isi di `koneksi.py` dan di fungsi `hubungkan_db` pada
   `dashboard.py` (ada dua tempat, bagian `password=''`).
4. Jalankan aplikasinya:
   ```
   cd aplikasi
   python main.py
   ```

Akun untuk login (dari tabel `pengguna`):

| Username | Password   | Role    |
| -------- | ---------- | ------- |
| pemilik  | pemilik123 | Pemilik |
| kasir1   | kasir123   | Kasir   |
| kasir2   | kasir123   | Kasir   |

Password sengaja disimpan sebagai teks biasa supaya gampang diganti langsung di tabel, karena ini hanya
untuk keperluan tugas.

## Fitur aplikasi

- Login memakai tabel `pengguna`. Pemilik bisa membuka semua menu, kasir hanya Beranda, Transaksi Kasir,
  dan Data Barang.
- Beranda menampilkan ringkasan nota, pendapatan, dan stok yang menipis.
- Transaksi Kasir: pilih barang, hitung total, terima pembayaran, hitung kembalian, lalu simpan nota.
  Pembayaran yang kurang dari total ditolak, dan stok barang berkurang otomatis setelah nota tersimpan.
- Data Barang bisa ditambah, diubah, dan dihapus oleh pemilik. Barang yang sudah pernah terjual tidak bisa
  dihapus.
- Kategori Barang dan Kelola Pengguna bisa dilihat dan ditambah oleh pemilik.
- Riwayat dan Audit Nota menampilkan daftar nota beserta pembuat dan pengubahnya.

## File query

`database/query_analitis.sql` berisi query untuk Tahap 5, misalnya 5 barang terlaris, omzet per hari,
stok yang menipis, omzet per kategori, dan barang yang belum pernah terjual. Di bagian akhir ada contoh
INSERT, UPDATE, dan DELETE. Jalankan setelah `project_database.sql`, satu query satu kali.

## Catatan

Data di database adalah data dummy. Kajian studi kasus dilakukan lewat studi literatur. Database kami uji
di MariaDB (kompatibel dengan MySQL) memakai MySQL Workbench.
