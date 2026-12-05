# Aplikasi Kasir Toko Sembako (Python + customtkinter)

## Cara menjalankan
1. Import `project_database.sql` ke MySQL (database `kasir_toko_sembako`, 6 tabel).
2. `pip install customtkinter mysql-connector-python`
3. Jika MySQL memakai password, ubah `password=''` di `koneksi.py` dan `dashboard.py` (fungsi `hubungkan_db`).
4. `python main.py`

## Akun login (dari tabel `pengguna`)
| Username | Password | Role |
|---|---|---|
| pemilik | pemilik123 | Pemilik (semua menu) |
| kasir1 / kasir2 | kasir123 | Kasir (Beranda, Transaksi Kasir, Data Barang) |

## Perubahan dari versi sebelumnya (3 file berubah: main.py, tab_admin.py, dan dashboard.py)
- `main.py`: login sekarang memeriksa tabel `pengguna` di database (sebelumnya memakai teks tetap
  `admin` / `12345`). Nama, role, dan id pengguna yang login diteruskan ke dashboard, sehingga menu mengikuti
  role dan kolom `id_pembuat` pada nota berisi kasir yang benar (sebelumnya selalu pengguna id 1).
  Akun `admin` / `12345` tidak berlaku lagi.
- `tab_admin.py`: menambah kategori atau pengguna yang namanya sudah ada kini menampilkan pesan error
  (sebelumnya gagal diam-diam, error hanya muncul di terminal).
- `tab_admin.py`: fungsi `render_riwayat` kini menerima argumen ketiga yang boleh dikosongkan, sehingga halaman
  Riwayat tidak kosong walaupun `dashboard.py` yang dipakai berbeda versi.
- `dashboard.py`: ikon menu Kategori Barang diganti (karakter tersembunyi pada ikon lama membuat teksnya bergeser).
- File lain tidak diubah (`koneksi.py`, `tab_kasir.py`, `tab_barang.py`, `tab_beranda.py`).
