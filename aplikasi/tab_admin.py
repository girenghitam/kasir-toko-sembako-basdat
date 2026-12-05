import customtkinter as ctk
from tkinter import ttk, messagebox

def render_kategori(main_area, hubungkan_db):
    ctk.CTkLabel(main_area, text="Kelola Kategori Barang", font=("Arial", 24, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 15))
    box = ctk.CTkFrame(main_area, fg_color="white", corner_radius=12)
    box.grid(row=2, column=0, sticky="nsew")
    top = ctk.CTkFrame(box, fg_color="transparent"); top.pack(fill="x", padx=15, pady=15)
    e_k = ctk.CTkEntry(top, width=250, height=36, placeholder_text="Nama kategori"); e_k.pack(side="left", padx=5)
    t_k = ttk.Treeview(box, columns=("ID", "Nama"), show="headings")
    t_k.heading("ID", text="ID"); t_k.heading("Nama", text="Nama Kategori"); t_k.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    def ld():
        for r in t_k.get_children(): t_k.delete(r)
        conn = hubungkan_db(); cur = conn.cursor(); cur.execute("SELECT * FROM kategori")
        for r in cur.fetchall(): t_k.insert("", "end", values=r)
        cur.close()
    def add():
        if e_k.get().strip():
            try:
                conn = hubungkan_db(); cur = conn.cursor(); cur.execute("INSERT INTO kategori (nama_kategori) VALUES (%s)", (e_k.get().strip(),))
                conn.commit(); cur.close(); e_k.delete(0, "end"); ld()
            except Exception as e:
                messagebox.showerror("Gagal", f"Kategori tidak bisa ditambahkan (mungkin nama sudah ada).\n({e})")
    ctk.CTkButton(top, text="➕ Tambah", command=add).pack(side="left", padx=5); ld()

def render_riwayat(main_area, hubungkan_db, id_pengguna=None):
    ctk.CTkLabel(main_area, text="Riwayat Transaksi & Audit Nota", font=("Arial", 24, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 15))
    box = ctk.CTkFrame(main_area, fg_color="white", corner_radius=12); box.grid(row=2, column=0, sticky="nsew")
    t_n = ttk.Treeview(box, columns=("ID", "Tgl", "Kasir", "Total", "Ubah"), show="headings")
    for c, t in [("ID", "Nota"), ("Tgl", "Tanggal"), ("Kasir", "Kasir"), ("Total", "Total Belanja"), ("Ubah", "Diubah Oleh")]: t_n.heading(c, text=t)
    t_n.pack(fill="both", expand=True, padx=15, pady=15)
    conn = hubungkan_db(); cur = conn.cursor()
    cur.execute("SELECT t.id_transaksi, t.tanggal_transaksi, p1.nama_pengguna, t.total_belanja, p2.nama_pengguna FROM transaksi t JOIN pengguna p1 ON t.id_pembuat=p1.id_pengguna LEFT JOIN pengguna p2 ON t.id_pengubah=p2.id_pengguna ORDER BY t.id_transaksi DESC")
    for r in cur.fetchall(): t_n.insert("", "end", values=(r[0], str(r[1]), r[2], f"Rp {r[3]:,.0f}".replace(",", "."), r[4] or "-"))
    cur.close()

def render_pengguna(main_area, hubungkan_db):
    ctk.CTkLabel(main_area, text="Kelola Pengguna", font=("Arial", 24, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 15))
    box = ctk.CTkFrame(main_area, fg_color="white", corner_radius=12); box.grid(row=2, column=0, sticky="nsew")
    top = ctk.CTkFrame(box, fg_color="transparent"); top.pack(fill="x", padx=15, pady=15)
    en = ctk.CTkEntry(top, width=160, placeholder_text="Nama"); en.pack(side="left", padx=4)
    eu = ctk.CTkEntry(top, width=140, placeholder_text="Username"); eu.pack(side="left", padx=4)
    ep = ctk.CTkEntry(top, width=140, placeholder_text="Password"); ep.pack(side="left", padx=4)
    cr = ctk.CTkOptionMenu(top, width=110, values=["Kasir", "Pemilik"]); cr.pack(side="left", padx=4)
    t_u = ttk.Treeview(box, columns=("ID", "Nama", "User", "Role"), show="headings")
    for c, t in [("ID", "ID"), ("Nama", "Nama"), ("User", "Username"), ("Role", "Role")]: t_u.heading(c, text=t)
    t_u.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    def ld():
        for r in t_u.get_children(): t_u.delete(r)
        conn = hubungkan_db(); cur = conn.cursor(); cur.execute("SELECT id_pengguna, nama_pengguna, username, role FROM pengguna")
        for r in cur.fetchall(): t_u.insert("", "end", values=r)
        cur.close()
    def add():
        if en.get() and eu.get() and ep.get():
            try:
                conn = hubungkan_db(); cur = conn.cursor()
                cur.execute("INSERT INTO pengguna (nama_pengguna, username, password, role) VALUES (%s,%s,%s,%s)", (en.get(), eu.get(), ep.get(), cr.get()))
                conn.commit(); cur.close(); en.delete(0, "end"); eu.delete(0, "end"); ep.delete(0, "end"); ld()
            except Exception as e:
                messagebox.showerror("Gagal", f"Pengguna tidak bisa ditambahkan (mungkin username sudah dipakai).\n({e})")
    ctk.CTkButton(top, text="➕ Simpan", width=90, command=add).pack(side="left", padx=4); ld()