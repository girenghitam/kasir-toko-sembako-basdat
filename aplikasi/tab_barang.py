import customtkinter as ctk
from tkinter import ttk, messagebox

def render_barang(main_area, hubungkan_db, role):
    ctk.CTkLabel(main_area, text="Manajemen Data Barang Sembako", font=("Arial", 24, "bold"), text_color="#1E293B").grid(row=0, column=0, sticky="w", pady=(0, 15))

    konten = ctk.CTkFrame(main_area, fg_color="transparent")
    konten.grid(row=2, column=0, sticky="nsew")
    konten.grid_rowconfigure(0, weight=1)
    konten.grid_columnconfigure(1, weight=1)

    kat_map, sel_id = {}, [None]
    try:
        conn = hubungkan_db(); cur = conn.cursor()
        cur.execute("SELECT id_kategori, nama_kategori FROM kategori ORDER BY nama_kategori ASC")
        for idk, nmk in cur.fetchall(): kat_map[nmk] = idk
        cur.close()
    except Exception as e:
        messagebox.showerror("Error", str(e))

    if role == "Pemilik":
        fb = ctk.CTkFrame(konten, fg_color="white", corner_radius=12, width=320)
        fb.grid(row=0, column=0, sticky="ns", padx=(0, 15))
        fb.grid_propagate(False)
        ctk.CTkLabel(fb, text="Form Barang", font=("Arial", 16, "bold")).pack(pady=15)
        e_nm = ctk.CTkEntry(fb, width=280, height=36, placeholder_text="Nama Barang"); e_nm.pack(pady=5, padx=20)
        cb_kt = ctk.CTkOptionMenu(fb, width=280, height=36, values=list(kat_map.keys()) or ["Kosong"]); cb_kt.pack(pady=5, padx=20)
        e_hg = ctk.CTkEntry(fb, width=280, height=36, placeholder_text="Harga Jual"); e_hg.pack(pady=5, padx=20)
        e_st = ctk.CTkEntry(fb, width=280, height=36, placeholder_text="Stok"); e_st.pack(pady=5, padx=20)

        def simpan_brg(mode):
            try:
                nm, h, s, idk = e_nm.get().strip(), float(e_hg.get()), int(e_st.get()), kat_map[cb_kt.get()]
                conn = hubungkan_db(); cur = conn.cursor()
                if mode == "add":
                    cur.execute("INSERT INTO barang (nama_barang, harga_barang, stok_barang, id_kategori) VALUES (%s,%s,%s,%s)", (nm, h, s, idk))
                elif mode == "edit" and sel_id[0]:
                    cur.execute("UPDATE barang SET nama_barang=%s, harga_barang=%s, stok_barang=%s, id_kategori=%s WHERE id_barang=%s", (nm, h, s, idk, sel_id[0]))
                conn.commit(); cur.close(); sel_id[0] = None; e_nm.delete(0, "end"); e_hg.delete(0, "end"); e_st.delete(0, "end"); load_brg()
            except Exception as e:
                messagebox.showerror("Gagal", str(e))

        def hapus_brg():
            if not sel_id[0]: return
            try:
                conn = hubungkan_db(); cur = conn.cursor()
                cur.execute("DELETE FROM barang WHERE id_barang=%s", (sel_id[0],))
                conn.commit(); cur.close(); sel_id[0] = None; load_brg()
            except Exception as e:
                messagebox.showerror("Gagal Hapus", f"Barang sudah ada di nota transaksi!\n({e})")

        ctk.CTkButton(fb, text="➕ Tambah", width=280, height=36, fg_color="#2563EB", command=lambda: simpan_brg("add")).pack(pady=4, padx=20)
        ctk.CTkButton(fb, text="✏️ Ubah", width=280, height=36, fg_color="#059669", command=lambda: simpan_brg("edit")).pack(pady=4, padx=20)
        ctk.CTkButton(fb, text="🗑️ Hapus", width=280, height=36, fg_color="#DC2626", command=hapus_brg).pack(pady=4, padx=20)

    tb = ctk.CTkFrame(konten, fg_color="white", corner_radius=12)
    tb.grid(row=0, column=1 if role == "Pemilik" else 0, columnspan=1 if role == "Pemilik" else 2, sticky="nsew")
    tree_b = ttk.Treeview(tb, columns=("ID", "Nama", "Kat", "Harga", "Stok"), show="headings")
    for c, t, w in [("ID", "ID", 50), ("Nama", "Nama Barang", 200), ("Kat", "Kategori", 140), ("Harga", "Harga", 110), ("Stok", "Stok", 70)]:
        tree_b.heading(c, text=t); tree_b.column(c, width=w)
    tree_b.pack(fill="both", expand=True, padx=15, pady=15)

    def load_brg():
        for r in tree_b.get_children(): tree_b.delete(r)
        conn = hubungkan_db(); cur = conn.cursor()
        cur.execute("SELECT b.id_barang, b.nama_barang, k.nama_kategori, b.harga_barang, b.stok_barang FROM barang b JOIN kategori k ON b.id_kategori=k.id_kategori ORDER BY b.id_barang ASC")
        for r in cur.fetchall(): tree_b.insert("", "end", values=(r[0], r[1], r[2], int(r[3]), r[4]))
        cur.close()

    def klik_b(e):
        if role == "Pemilik" and tree_b.focus():
            v = tree_b.item(tree_b.focus(), "values")
            sel_id[0] = v[0]; e_nm.delete(0, "end"); e_nm.insert(0, v[1]); cb_kt.set(v[2])
            e_hg.delete(0, "end"); e_hg.insert(0, v[3]); e_st.delete(0, "end"); e_st.insert(0, v[4])

    tree_b.bind("<<TreeviewSelect>>", klik_b)
    load_brg()