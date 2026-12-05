import customtkinter as ctk
from tkinter import ttk
import mysql.connector
import koneksi, sys
from tab_beranda import render_beranda
from tab_kasir import render_kasir
from tab_barang import render_barang
from tab_admin import render_kategori, render_riwayat, render_pengguna

def hubungkan_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password='190407',
        database="kasir_toko_sembako"
    )

def buka_dashboard(nama_user="Pemilik Toko", role="Pemilik", id_pengguna=1):
    dash = ctk.CTkToplevel()
    dash.title("Dashboard - Sistem Kasir UD Sembako")
    dash.after(100, lambda: dash.state('zoomed'))
    dash.configure(fg_color="#F1F5F9")
    dash.grid_rowconfigure(0, weight=1)
    dash.grid_columnconfigure(1, weight=1)

    sidebar = ctk.CTkFrame(dash, width=250, fg_color="#1E3A8A", corner_radius=0)
    sidebar.grid(row=0, column=0, sticky="nsew")
    sidebar.grid_propagate(False)
    ctk.CTkLabel(sidebar, text="🛒 UD Sembako", font=("Arial", 24, "bold"), text_color="white").pack(pady=(30, 5))
    ctk.CTkLabel(sidebar, text=f"{nama_user} ({role})", font=("Arial", 13), text_color="#93C5FD").pack(pady=(0, 30))

    main_area = ctk.CTkFrame(dash, fg_color="#F1F5F9", corner_radius=0)
    main_area.grid(row=0, column=1, sticky="nsew", padx=25, pady=25)
    main_area.grid_rowconfigure(2, weight=1)
    main_area.grid_columnconfigure(0, weight=1)

    style = ttk.Style(); style.theme_use("default")
    style.configure("Treeview", background="white", foreground="#1E293B", rowheight=30, fieldbackground="white", font=("Arial", 11))
    style.configure("Treeview.Heading", background="#E2E8F0", foreground="#1E293B", font=("Arial", 11, "bold"))

    def bersih():
        for w in main_area.winfo_children(): w.destroy()

    def buka_beranda(): bersih(); render_beranda(main_area, hubungkan_db, nama_user)
    def buka_kasir(): bersih(); render_kasir(main_area, hubungkan_db, id_pengguna, buka_kasir)
    def buka_barang(): bersih(); render_barang(main_area, hubungkan_db, role)
    def buka_kat(): bersih(); render_kategori(main_area, hubungkan_db)
    def buka_riw(): bersih(); render_riwayat(main_area, hubungkan_db)
    def buka_usr(): bersih(); render_pengguna(main_area, hubungkan_db)
    def logout(): dash.destroy(); sys.exit()

    for teks, cmd in [("🏠  Beranda", buka_beranda), ("🛒  Transaksi Kasir", buka_kasir), ("📦  Data Barang", buka_barang)]:
        ctk.CTkButton(sidebar, text=teks, font=("Arial", 14, "bold"), fg_color="transparent", hover_color="#2563EB", anchor="w", height=42, command=cmd).pack(fill="x", padx=15, pady=4)

    if role == "Pemilik":
        for teks, cmd in [("📁  Kategori Barang", buka_kat), ("📊  Riwayat & Audit Nota", buka_riw), ("👤  Kelola Pengguna", buka_usr)]:
            ctk.CTkButton(sidebar, text=teks, font=("Arial", 14, "bold"), fg_color="transparent", hover_color="#2563EB", anchor="w", height=42, command=cmd).pack(fill="x", padx=15, pady=4)

    ctk.CTkButton(sidebar, text="🚪  Logout", font=("Arial", 14, "bold"), fg_color="#DC2626", hover_color="#B91C1C", height=40, command=logout).pack(side="bottom", fill="x", padx=15, pady=20)
    dash.protocol("WM_DELETE_WINDOW", logout)
    buka_beranda()