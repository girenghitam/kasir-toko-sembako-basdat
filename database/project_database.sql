-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: kasir_toko_sembako
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `barang`
--

DROP TABLE IF EXISTS `barang`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `barang` (
  `id_barang` int NOT NULL AUTO_INCREMENT,
  `nama_barang` varchar(100) NOT NULL,
  `harga_barang` decimal(12,2) NOT NULL,
  `stok_barang` int NOT NULL DEFAULT '0',
  `id_kategori` int NOT NULL,
  PRIMARY KEY (`id_barang`),
  UNIQUE KEY `uq_barang_nama` (`nama_barang`),
  KEY `idx_barang_kategori` (`id_kategori`),
  CONSTRAINT `fk_barang_kategori` FOREIGN KEY (`id_kategori`) REFERENCES `kategori` (`id_kategori`),
  CONSTRAINT `chk_barang_harga` CHECK ((`harga_barang` > 0)),
  CONSTRAINT `chk_barang_stok` CHECK ((`stok_barang` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `barang`
--

LOCK TABLES `barang` WRITE;
/*!40000 ALTER TABLE `barang` DISABLE KEYS */;
INSERT INTO `barang` VALUES (1,'Beras Premium 5 kg',68000.00,37,1),(2,'Beras Medium 5 kg',60000.00,27,1),(3,'Gula Pasir 1 kg',17500.00,44,3),(4,'Tepung Terigu 1 kg',12000.00,22,3),(5,'Minyak Goreng 1 L',17000.00,57,2),(6,'Minyak Goreng 2 L',32000.00,7,2),(7,'Garam Dapur 250 g',3500.00,40,2),(8,'Kecap Manis 135 ml',9000.00,19,2),(9,'Mie Instan Goreng',3500.00,165,4),(10,'Mie Instan Kuah',3300.00,165,4),(11,'Teh Celup 25 sachet',7000.00,27,5),(12,'Kopi Bubuk 200 g',11500.00,14,5);
/*!40000 ALTER TABLE `barang` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `detail_transaksi`
--

DROP TABLE IF EXISTS `detail_transaksi`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `detail_transaksi` (
  `id_transaksi` int NOT NULL,
  `id_barang` int NOT NULL,
  `jumlah_barang` int NOT NULL,
  `harga_saat_transaksi` decimal(12,2) NOT NULL,
  `subtotal` decimal(12,2) NOT NULL,
  PRIMARY KEY (`id_transaksi`,`id_barang`),
  KEY `idx_detail_barang` (`id_barang`),
  CONSTRAINT `fk_detail_barang` FOREIGN KEY (`id_barang`) REFERENCES `barang` (`id_barang`),
  CONSTRAINT `fk_detail_transaksi` FOREIGN KEY (`id_transaksi`) REFERENCES `transaksi` (`id_transaksi`),
  CONSTRAINT `chk_detail_jumlah` CHECK ((`jumlah_barang` > 0)),
  CONSTRAINT `chk_detail_subtotal` CHECK ((`subtotal` = (`jumlah_barang` * `harga_saat_transaksi`)))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `detail_transaksi`
--

LOCK TABLES `detail_transaksi` WRITE;
/*!40000 ALTER TABLE `detail_transaksi` DISABLE KEYS */;
INSERT INTO `detail_transaksi` VALUES (1,1,1,68000.00,68000.00),(1,5,2,17000.00,34000.00),(1,9,5,3500.00,17500.00),(2,3,2,17500.00,35000.00),(2,4,1,12000.00,12000.00),(2,11,1,7000.00,7000.00),(3,2,1,60000.00,60000.00),(3,6,1,32000.00,32000.00),(3,8,1,9000.00,9000.00),(4,9,10,3500.00,35000.00),(4,10,10,3300.00,33000.00),(4,12,1,11500.00,11500.00),(5,1,2,68000.00,136000.00),(5,3,1,17500.00,17500.00),(5,5,1,17000.00,17000.00),(6,4,2,12000.00,24000.00),(6,11,2,7000.00,14000.00),(6,12,2,11500.00,23000.00),(7,2,2,60000.00,120000.00),(7,6,2,32000.00,64000.00),(8,3,3,17500.00,52500.00),(8,9,20,3500.00,70000.00),(8,10,5,3300.00,16500.00),(9,12,1,11500.00,11500.00);
/*!40000 ALTER TABLE `detail_transaksi` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `kategori`
--

DROP TABLE IF EXISTS `kategori`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `kategori` (
  `id_kategori` int NOT NULL AUTO_INCREMENT,
  `nama_kategori` varchar(100) NOT NULL,
  PRIMARY KEY (`id_kategori`),
  UNIQUE KEY `uq_kategori_nama` (`nama_kategori`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `kategori`
--

LOCK TABLES `kategori` WRITE;
/*!40000 ALTER TABLE `kategori` DISABLE KEYS */;
INSERT INTO `kategori` VALUES (1,'Beras'),(3,'Gula & Tepung'),(4,'Mie & Makanan Instan'),(5,'Minuman'),(2,'Minyak & Bumbu');
/*!40000 ALTER TABLE `kategori` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `pembayaran`
--

DROP TABLE IF EXISTS `pembayaran`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pembayaran` (
  `id_pembayaran` int NOT NULL AUTO_INCREMENT,
  `id_transaksi` int NOT NULL,
  `jumlah_bayar` decimal(12,2) NOT NULL,
  `kembalian` decimal(12,2) NOT NULL DEFAULT '0.00',
  `metode_pembayaran` enum('Tunai','QRIS','Transfer') NOT NULL DEFAULT 'Tunai',
  PRIMARY KEY (`id_pembayaran`),
  UNIQUE KEY `uq_pembayaran_transaksi` (`id_transaksi`),
  CONSTRAINT `fk_pembayaran_transaksi` FOREIGN KEY (`id_transaksi`) REFERENCES `transaksi` (`id_transaksi`),
  CONSTRAINT `chk_pembayaran_bayar` CHECK ((`jumlah_bayar` > 0)),
  CONSTRAINT `chk_pembayaran_kembali` CHECK ((`kembalian` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `pembayaran`
--

LOCK TABLES `pembayaran` WRITE;
/*!40000 ALTER TABLE `pembayaran` DISABLE KEYS */;
INSERT INTO `pembayaran` VALUES (1,1,120000.00,500.00,'Tunai'),(2,2,54000.00,0.00,'QRIS'),(3,3,110000.00,9000.00,'Tunai'),(4,4,80000.00,500.00,'Tunai'),(5,5,170500.00,0.00,'Transfer'),(6,6,70000.00,9000.00,'Tunai'),(7,7,200000.00,16000.00,'Tunai'),(8,8,140000.00,1000.00,'Transfer'),(9,9,12000.00,500.00,'QRIS');
/*!40000 ALTER TABLE `pembayaran` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `pengguna`
--

DROP TABLE IF EXISTS `pengguna`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pengguna` (
  `id_pengguna` int NOT NULL AUTO_INCREMENT,
  `nama_pengguna` varchar(100) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` enum('Pemilik','Kasir') NOT NULL,
  PRIMARY KEY (`id_pengguna`),
  UNIQUE KEY `uq_pengguna_username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `pengguna`
--

LOCK TABLES `pengguna` WRITE;
/*!40000 ALTER TABLE `pengguna` DISABLE KEYS */;
INSERT INTO `pengguna` VALUES (1,'Pemilik Toko','pemilik','pemilik123','Pemilik'),(2,'Kasir Satu','kasir1','kasir123','Kasir'),(3,'Kasir Dua','kasir2','kasir123','Kasir'),(4,'Pak Marti','Marti','Marti1122','Pemilik');
/*!40000 ALTER TABLE `pengguna` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `transaksi`
--

DROP TABLE IF EXISTS `transaksi`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `transaksi` (
  `id_transaksi` int NOT NULL AUTO_INCREMENT,
  `tanggal_transaksi` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `id_pembuat` int NOT NULL,
  `total_belanja` decimal(12,2) NOT NULL,
  `id_pengubah` int DEFAULT NULL,
  `tanggal_ubah` datetime DEFAULT NULL,
  `tanggal_buat` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id_transaksi`),
  KEY `idx_transaksi_pembuat` (`id_pembuat`),
  KEY `idx_transaksi_pengubah` (`id_pengubah`),
  CONSTRAINT `fk_transaksi_pembuat` FOREIGN KEY (`id_pembuat`) REFERENCES `pengguna` (`id_pengguna`),
  CONSTRAINT `fk_transaksi_pengubah` FOREIGN KEY (`id_pengubah`) REFERENCES `pengguna` (`id_pengguna`),
  CONSTRAINT `chk_transaksi_total` CHECK ((`total_belanja` > 0)),
  CONSTRAINT `chk_transaksi_ubah` CHECK ((((`id_pengubah` is null) and (`tanggal_ubah` is null)) or ((`id_pengubah` is not null) and (`tanggal_ubah` is not null))))
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `transaksi`
--

LOCK TABLES `transaksi` WRITE;
/*!40000 ALTER TABLE `transaksi` DISABLE KEYS */;
INSERT INTO `transaksi` VALUES (1,'2026-11-02 08:15:00',2,119500.00,NULL,NULL,'2026-11-02 08:15:00'),(2,'2026-11-02 10:40:00',3,54000.00,NULL,NULL,'2026-11-02 10:40:00'),(3,'2026-11-03 09:05:00',2,101000.00,1,'2026-11-03 17:00:00','2026-11-03 09:05:00'),(4,'2026-11-04 16:20:00',3,79500.00,NULL,NULL,'2026-11-04 16:20:00'),(5,'2026-11-05 07:50:00',2,170500.00,NULL,NULL,'2026-11-05 07:50:00'),(6,'2026-11-06 11:30:00',2,61000.00,NULL,NULL,'2026-11-06 11:30:00'),(7,'2026-11-07 14:10:00',3,184000.00,NULL,NULL,'2026-11-07 14:10:00'),(8,'2026-11-08 09:45:00',2,139000.00,1,'2026-12-05 12:34:49','2026-11-08 09:45:00'),(9,'2026-12-05 17:56:07',4,11500.00,NULL,NULL,'2026-12-05 17:56:07');
/*!40000 ALTER TABLE `transaksi` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-05 18:24:12
