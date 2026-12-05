import customtkinter as ctk
from tkinter import ttk, messagebox

def render_beranda(main_area, hubungkan_db, nama_user):
    header = ctk.CTkFrame(main_area, fg_color="transparent")
    header.grid(row=0, column=0, sticky="ew", pady=(0, 20))
    ctk.CTkLabel(header, text="Beranda Ringkasan Toko", font=("Arial", 26, "bold"), text_color="#1E293B").pack(anchor="w")
    ctk.CTkLabel(header, text=f"Halo, {nama_user}! Berikut ringkasan stok dan penjualan UD Sembako.", font=("Arial", 14), text_color="#64748B").pack(anchor="w")

    tot_brg, tot_trx, tot_duit, menipis, terbaru = 0, 0, 0, [], []
    try:
        conn = hubungkan_db()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM barang"); tot_brg = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM transaksi"); tot_trx = cur.fetchone()[0]
        cur.execute("SELECT COALESCE(SUM(total_belanja), 0) FROM transaksi"); tot_duit = cur.fetchone()[0]
        cur.execute("SELECT b.nama_barang, k.nama_kategori, b.stok_barang FROM barang b JOIN kategori k ON b.id_kategori=k.id_kategori WHERE b.stok_barang < 10 ORDER BY b.stok_barang ASC")
        menipis = cur.fetchall()
        cur.execute("SELECT t.id_transaksi, p.nama_pengguna, t.total_belanja, pb.metode_pembayaran FROM transaksi t JOIN pengguna p ON t.id_pembuat=p.id_pengguna LEFT JOIN pembayaran pb ON t.id_transaksi=pb.id_transaksi ORDER BY t.tanggal_transaksi DESC LIMIT 5")
        terbaru = cur.fetchall()
        cur.close()
    except Exception as e:
        messagebox.showerror("Error Database", f"Gagal memuat data:\n{e}")

    cards = ctk.CTkFrame(main_area, fg_color="transparent")
    cards.grid(row=1, column=0, sticky="ew", pady=(0, 20))
    cards.grid_columnconfigure((0, 1, 2), weight=1)
    for idx, (jdl, nil, wrn) in enumerate([("Total Jenis Sembako", f"{tot_brg} Item", "#2563EB"), ("Total Nota", f"{tot_trx} Nota", "#059669"), ("Total Pendapatan", f"Rp {tot_duit:,.0f}".replace(",", "."), "#D97706")]):
        c = ctk.CTkFrame(cards, fg_color="white", corner_radius=12, height=100)
        c.grid(row=0, column=idx, sticky="ew", padx=5)
        c.grid_propagate(False)
        ctk.CTkFrame(c, width=6, fg_color=wrn).pack(side="left", fill="y", padx=12, pady=15)
        ctk.CTkLabel(c, text=f"{jdl}\n{nil}", font=("Arial", 16, "bold"), text_color="#1E293B", justify="left").pack(side="left", padx=10)

    tbl = ctk.CTkFrame(main_area, fg_color="transparent")
    tbl.grid(row=2, column=0, sticky="nsew")
    tbl.grid_rowconfigure(0, weight=1)
    tbl.grid_columnconfigure((0, 1), weight=1)

    kiri = ctk.CTkFrame(tbl, fg_color="white", corner_radius=12)
    kiri.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
    ctk.CTkLabel(kiri, text="⚠️ Stok Menipis (< 10)", font=("Arial", 16, "bold"), text_color="#DC2626").pack(anchor="w", padx=15, pady=10)
    t1 = ttk.Treeview(kiri, columns=("B", "K", "S"), show="headings")
    for c, t in [("B", "Barang"), ("K", "Kategori"), ("S", "Stok")]: t1.heading(c, text=t)
    t1.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    for r in menipis: t1.insert("", "end", values=r)

    kanan = ctk.CTkFrame(tbl, fg_color="white", corner_radius=12)
    kanan.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
    ctk.CTkLabel(kanan, text="🧾 5 Transaksi Terakhir", font=("Arial", 16, "bold"), text_color="#1E293B").pack(anchor="w", padx=15, pady=10)
    t2 = ttk.Treeview(kanan, columns=("N", "K", "T", "M"), show="headings")
    for c, t in [("N", "Nota"), ("K", "Kasir"), ("T", "Total"), ("M", "Bayar")]: t2.heading(c, text=t)
    t2.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    for r in terbaru: t2.insert("", "end", values=(f"#{r[0]}", r[1], f"Rp {r[2]:,.0f}".replace(",", "."), r[3] or "-"))