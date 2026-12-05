import koneksi
import customtkinter as ctk
from dashboard import buka_dashboard, hubungkan_db

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Sistem Kasir Toko Sembako - Login")
app.resizable(True, True)
app.after(100, lambda: app.state('zoomed'))

app.configure(fg_color="#F1F5F9")

app.grid_rowconfigure(0, weight=1)
app.grid_columnconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1)

left_frame = ctk.CTkFrame(
    app,
    fg_color="#1E3A8A",
    corner_radius=0
)
left_frame.grid(row=0, column=0, sticky="nsew")
left_frame.grid_propagate(False)

logo = ctk.CTkLabel(
    left_frame,
    text="🛒 UD Sembako",
    font=("Arial", 30, "bold"),
    text_color="white"
)
logo.pack(pady=(140, 20))

welcome = ctk.CTkLabel(
    left_frame,
    text="Solusi Kasir Toko Sembako\nMudah, Cepat, dan Terpercaya",
    font=("Arial", 17),
    text_color="#DBEAFE"
)
welcome.pack()

right_frame = ctk.CTkFrame(
    app,
    fg_color="#FFFFFF",
    corner_radius=0
)
right_frame.grid(row=0, column=1, sticky="nsew")

title = ctk.CTkLabel(
    right_frame,
    text="Selamat Datang!",
    font=("Arial", 28, "bold"),
    text_color="#1E293B"
)
title.pack(pady=(100, 5))

subtitle = ctk.CTkLabel(
    right_frame,
    text="Silakan login ke akun Anda",
    font=("Arial", 14),
    text_color="#64748B"
)
subtitle.pack(pady=(0, 30))

username = ctk.CTkEntry(
    right_frame,
    width=300,
    height=45,
    placeholder_text="Masukkan username"
)
username.pack(pady=10)

password = ctk.CTkEntry(
    right_frame,
    width=300,
    height=45,
    placeholder_text="Masukkan password",
    show="*"
)
password.pack(pady=10)

def login():
    user = username.get().strip()
    pw = password.get()

    # Cek username dan password ke tabel pengguna di database
    try:
        conn = hubungkan_db()
        cur = conn.cursor()
        cur.execute(
            "SELECT id_pengguna, nama_pengguna, role FROM pengguna WHERE username=%s AND password=%s",
            (user, pw)
        )
        data = cur.fetchone()
        cur.close()
        conn.close()
    except Exception as e:
        message.configure(text=f"Tidak bisa terhubung ke database: {e}", text_color="red")
        return

    if data:
        id_pengguna, nama, role = data
        message.configure(text="")
        app.withdraw()
        buka_dashboard(nama, role, id_pengguna)
    else:
        message.configure(
            text="Username atau password salah!",
            text_color="red"
        )

login_button = ctk.CTkButton(
    right_frame,
    text="LOGIN",
    width=300,
    height=45,
    font=("Arial", 15, "bold"),
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=login
)
login_button.pack(pady=(20, 10))

message = ctk.CTkLabel(
    right_frame,
    text="",
    font=("Arial", 12)
)
message.pack(pady=5)

app.mainloop()