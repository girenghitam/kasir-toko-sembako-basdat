import customtkinter as ctk
from tkinter import ttk, messagebox

def render_kasir(main_area, hubungkan_db, id_pengguna, refresh_callback):
    ctk.CTkLabel(main_area, text="Transaksi Kasir (Penjualan)", font=("Arial", 24, "bold"), text_color="#1E293B").grid(row=0, column=0, sticky="w", pady=(0, 15))

    konten = ctk.CTkFrame(main_area, fg_color="transparent")
    konten.grid(row=2, column=0, sticky="nsew")
    konten.grid_rowconfigure(0, weight=1)
    konten.grid_columnconfigure(1, weight=1)

    brg_map, keranjang = {}, []
    try:
        conn = hubungkan_db(); cur = conn.cursor()
        cur.execute("SELECT id_barang, nama_barang, harga_barang, stok_barang FROM barang WHERE stok_barang > 0 ORDER BY nama_barang ASC")
        for idb, nm, hrg, stk in cur.fetchall():
            brg_map[f"{nm} (Stok: {stk} | Rp {hrg:,.0f})"] = (idb, nm, float(hrg), int(stk))
        cur.close()
    except Exception as e:
        messagebox.showerror("Error", str(e))

    kiri = ctk.CTkFrame(konten, fg_color="white", corner_radius=12, width=340)
    kiri.grid(row=0, column=0, sticky="ns", padx=(0, 15))
    kiri.grid_propagate(False)

    cb_brg = ctk.CTkOptionMenu(kiri, width=300, height=38, values=list(brg_map.keys()) or ["Kosong"])
    cb_brg.pack(padx=20, pady=(20, 10))
    e_qty = ctk.CTkEntry(kiri, width=300, height=38, placeholder_text="Jumlah beli (contoh: 2)")
    e_qty.pack(padx=20, pady=(0, 10))

    lbl_tot = ctk.CTkLabel(kiri, text="Total: Rp 0", font=("Arial", 20, "bold"), text_color="#1E3A8A")
    lbl_kmb = ctk.CTkLabel(kiri, text="Kembalian: Rp 0", font=("Arial", 14, "bold"), text_color="#059669")

    def refresh_cart():
        for r in tree_c.get_children(): tree_c.delete(r)
        for i, x in enumerate(keranjang):
            tree_c.insert("", "end", iid=str(i), values=(x["nama"], f"Rp {x['harga']:,.0f}", x["qty"], f"Rp {x['sub']:,.0f}"))
        tot = sum(x["sub"] for x in keranjang)
        lbl_tot.configure(text=f"Total: Rp {tot:,.0f}".replace(",", "."))
        return tot

    def add_cart():
        if cb_brg.get() not in brg_map: return
        idb, nm, hrg, stk = brg_map[cb_brg.get()]
        try:
            q = int(e_qty.get())
            if q <= 0: raise ValueError
        except ValueError:
            messagebox.showwarning("Input", "Jumlah harus > 0"); return
        if q + sum(x["qty"] for x in keranjang if x["id"] == idb) > stk:
            messagebox.showwarning("Stok", f"Stok {nm} cuma {stk}!"); return
        for x in keranjang:
            if x["id"] == idb: x["qty"] += q; x["sub"] = x["qty"] * hrg; break
        else:
            keranjang.append({"id": idb, "nama": nm, "harga": hrg, "qty": q, "sub": q * hrg})
        e_qty.delete(0, "end"); refresh_cart()

    def del_cart():
        if tree_c.focus(): del keranjang[int(tree_c.focus())]; refresh_cart()

    ctk.CTkButton(kiri, text="➕ Masuk Keranjang", width=300, height=36, fg_color="#2563EB", command=add_cart).pack(padx=20, pady=4)
    ctk.CTkButton(kiri, text="🗑️ Hapus Item", width=300, height=34, fg_color="#DC2626", command=del_cart).pack(padx=20, pady=(0, 12))
    lbl_tot.pack(pady=5)
    cb_met = ctk.CTkOptionMenu(kiri, width=300, height=36, values=["Tunai", "QRIS", "Transfer"])
    cb_met.pack(padx=20, pady=5)
    e_byr = ctk.CTkEntry(kiri, width=300, height=38, placeholder_text="Nominal Uang Bayar")
    e_byr.pack(padx=20, pady=5)
    lbl_kmb.pack(pady=5)

    def bayar():
        tot = refresh_cart()
        if not keranjang: return
        try: byr = float(e_byr.get())
        except ValueError: messagebox.showwarning("Input", "Masukkan uang bayar!"); return
        if byr < tot: messagebox.showwarning("Kurang", "Uang bayar kurang!"); return
        try:
            conn = hubungkan_db(); cur = conn.cursor()
            cur.execute("INSERT INTO transaksi (id_pembuat, total_belanja) VALUES (%s, %s)", (id_pengguna, tot))
            id_t = cur.lastrowid
            for x in keranjang:
                cur.execute("INSERT INTO detail_transaksi VALUES (%s,%s,%s,%s,%s)", (id_t, x["id"], x["qty"], x["harga"], x["sub"]))
                cur.execute("UPDATE barang SET stok_barang = stok_barang - %s WHERE id_barang=%s", (x["qty"], x["id"]))
            cur.execute("INSERT INTO pembayaran (id_transaksi, jumlah_bayar, kembalian, metode_pembayaran) VALUES (%s,%s,%s,%s)", (id_t, byr, byr - tot, cb_met.get()))
            conn.commit(); cur.close()
            messagebox.showinfo("Sukses", f"Nota #{id_t} tersimpan!\nKembalian: Rp {byr - tot:,.0f}".replace(",", "."))
            refresh_callback()
        except Exception as e:
            conn.rollback(); messagebox.showerror("Gagal", str(e))

    ctk.CTkButton(kiri, text="✅ SIMPAN & BAYAR", width=300, height=42, fg_color="#059669", command=bayar).pack(padx=20, pady=12)

    kanan = ctk.CTkFrame(konten, fg_color="white", corner_radius=12)
    kanan.grid(row=0, column=1, sticky="nsew")
    tree_c = ttk.Treeview(kanan, columns=("N", "H", "Q", "S"), show="headings")
    for c, t in [("N", "Barang"), ("H", "Harga"), ("Q", "Qty"), ("S", "Subtotal")]: tree_c.heading(c, text=t)
    tree_c.pack(fill="both", expand=True, padx=15, pady=15)