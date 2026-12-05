-- =====================================================================
--  QUERY SQL - KASIR TOKO SEMBAKO (6 tabel)
--  Jalankan setelah project_database.sql.
--  Bagian A = query analitis, Bagian B = fungsi SQL dasar,
--  Bagian C = INSERT / UPDATE / DELETE (alur kasir lengkap).
-- =====================================================================
USE kasir_toko_sembako;

-- ================= A. QUERY ANALITIS (menjawab kebutuhan pemilik) =================

-- A1. Barang apa yang paling laku? (5 teratas)
SELECT b.nama_barang, SUM(d.jumlah_barang) AS total_terjual
FROM detail_transaksi d
JOIN barang b ON b.id_barang = d.id_barang
GROUP BY b.id_barang, b.nama_barang
ORDER BY total_terjual DESC
LIMIT 5;

-- A2. Berapa omzet, jumlah nota, dan rata-rata belanja per hari?
SELECT DATE(tanggal_transaksi) AS tanggal,
       COUNT(*)           AS jumlah_nota,
       SUM(total_belanja) AS omzet,
       AVG(total_belanja) AS rata_rata_nota
FROM transaksi
GROUP BY DATE(tanggal_transaksi)
ORDER BY tanggal;

-- A3. Barang apa yang stoknya menipis (kurang dari 10) dan harus segera dibeli?
SELECT nama_barang, stok_barang
FROM barang
WHERE stok_barang < 10
ORDER BY stok_barang;

-- A4. Kategori mana yang omzetnya paling besar?
SELECT k.nama_kategori, SUM(d.subtotal) AS omzet_kategori
FROM detail_transaksi d
JOIN barang   b ON b.id_barang   = d.id_barang
JOIN kategori k ON k.id_kategori = b.id_kategori
GROUP BY k.id_kategori, k.nama_kategori
ORDER BY omzet_kategori DESC;

-- A5. Barang apa yang belum pernah terjual? (LEFT JOIN)
SELECT b.nama_barang, b.stok_barang
FROM barang b
LEFT JOIN detail_transaksi d ON d.id_barang = b.id_barang
WHERE d.id_barang IS NULL;

-- A6. Kasir mana yang total penjualannya di atas Rp400.000? (GROUP BY + HAVING)
SELECT u.nama_pengguna, COUNT(*) AS jumlah_nota, SUM(t.total_belanja) AS total_penjualan
FROM transaksi t
JOIN pengguna u ON u.id_pengguna = t.id_pembuat
GROUP BY u.id_pengguna, u.nama_pengguna
HAVING SUM(t.total_belanja) > 400000
ORDER BY total_penjualan DESC;

-- A7. Metode pembayaran apa yang paling sering dipakai?
SELECT p.metode_pembayaran, COUNT(*) AS jumlah_nota, SUM(t.total_belanja) AS total
FROM pembayaran p
JOIN transaksi t ON t.id_transaksi = p.id_transaksi
GROUP BY p.metode_pembayaran
ORDER BY jumlah_nota DESC;

-- A8. Nota mana yang pernah diubah, siapa pembuat dan siapa pengubahnya? (join ke tabel pengguna dua kali)
SELECT t.id_transaksi, pembuat.nama_pengguna AS dibuat_oleh, t.tanggal_buat,
       pengubah.nama_pengguna AS diubah_oleh, t.tanggal_ubah
FROM transaksi t
JOIN pengguna pembuat  ON pembuat.id_pengguna  = t.id_pembuat
JOIN pengguna pengubah ON pengubah.id_pengguna = t.id_pengubah;

-- ================= B. FUNGSI SQL DASAR =================

-- B1. DISTINCT: kategori apa saja yang sudah pernah terjual?
SELECT DISTINCT k.nama_kategori
FROM detail_transaksi d
JOIN barang b   ON b.id_barang   = d.id_barang
JOIN kategori k ON k.id_kategori = b.id_kategori
ORDER BY k.nama_kategori;

-- B2. MIN dan MAX: nota termurah dan termahal
SELECT MIN(total_belanja) AS nota_termurah, MAX(total_belanja) AS nota_termahal FROM transaksi;

-- B3. WHERE + ORDER BY: nota tanggal 5 November 2026 ke atas
SELECT id_transaksi, tanggal_transaksi, total_belanja
FROM transaksi
WHERE tanggal_transaksi >= '2026-11-05'
ORDER BY tanggal_transaksi DESC;

-- ================= C. INSERT, UPDATE, DELETE (alur kasir) =================

-- C1. INSERT: kasir membuat nota baru, mengisi barang, lalu pembeli membayar lunas.
INSERT INTO transaksi (id_transaksi, id_pembuat, total_belanja) VALUES (101, 2, 12500);
INSERT INTO detail_transaksi (id_transaksi, id_barang, jumlah_barang, harga_saat_transaksi, subtotal)
VALUES (101, 7, 1, 3500, 3500), (101, 8, 1, 9000, 9000);
INSERT INTO pembayaran (id_transaksi, jumlah_bayar, kembalian, metode_pembayaran) VALUES (101, 20000, 7500, 'Tunai');
UPDATE barang SET stok_barang = stok_barang - 1 WHERE id_barang IN (7, 8);   -- stok berkurang (dilakukan aplikasi)
SELECT t.id_transaksi, t.total_belanja, p.jumlah_bayar, p.kembalian
FROM transaksi t JOIN pembayaran p ON p.id_transaksi = t.id_transaksi
WHERE t.id_transaksi = 101;

-- C2. UPDATE: pemilik mengubah metode pembayaran nota 101 dan mencatat perubahannya.
UPDATE pembayaran SET metode_pembayaran = 'QRIS' WHERE id_transaksi = 101;
UPDATE transaksi  SET id_pengubah = 1, tanggal_ubah = NOW() WHERE id_transaksi = 101;
SELECT t.id_transaksi, p.metode_pembayaran, t.id_pengubah, t.tanggal_ubah
FROM transaksi t
INNER JOIN pembayaran p ON p.id_transaksi = t.id_transaksi
WHERE t.id_transaksi = 101;

-- C3. UPDATE: harga barang naik (nota lama tidak ikut berubah karena memakai harga_saat_transaksi).
UPDATE barang SET harga_barang = 18000 WHERE nama_barang = 'Minyak Goreng 1 L';
SELECT b.nama_barang, b.harga_barang AS harga_sekarang, d.id_transaksi, d.harga_saat_transaksi
FROM barang b
INNER JOIN detail_transaksi d ON d.id_barang = b.id_barang
WHERE b.nama_barang = 'Minyak Goreng 1 L';
UPDATE barang SET harga_barang = 17000 WHERE nama_barang = 'Minyak Goreng 1 L';   -- kembalikan harga awal

-- C4. DELETE: koreksi nota 101 (hapus dari anak ke induk), lalu stok dikembalikan.
DELETE FROM pembayaran       WHERE id_transaksi = 101;
DELETE FROM detail_transaksi WHERE id_transaksi = 101;
DELETE FROM transaksi        WHERE id_transaksi = 101;
UPDATE barang SET stok_barang = stok_barang + 1 WHERE id_barang IN (7, 8);
