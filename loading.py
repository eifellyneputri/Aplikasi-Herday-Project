import customtkinter as ctk 
from tkinter import messagebox, Canvas, Toplevel
from PIL import Image, ImageTk
from datetime import datetime, timedelta
import sys
import os

# --- IMPORT DB MANAGER & FITUR ---
import db_manager 
import fitur 

# Pastikan Database Terinisialisasi
db_manager.init_db() 

# --- KONFIGURASI DAN PATH ---

def resource_path(relative_path):
    """Dapatkan path absolut ke resource."""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))
        
    return os.path.join(base_path, relative_path)

PATH_LOGO = resource_path("logo herday.png") 
PATH_ILUSTRASI = resource_path("assets/wanita haid.png") 
PATH_IKON_KALENDER = resource_path("logo herday.png") 

# Ambil Warna dari db_manager
WARNA_LATAR = db_manager.WARNA_LATAR      
WARNA_AKSEN = db_manager.WARNA_AKSEN      
WARNA_TEKS = db_manager.WARNA_TEKS        
WARNA_TOMBOL = db_manager.WARNA_TOMBOL    

ctk.set_appearance_mode("light") 

# --- VARIABEL GLOBAL ---
root = None 
entri_email_ref = None
entri_lama_periode = None 
entri_lama_siklus = None 
entri_tanggal_mulai = None 
entri_username_ref = None
entri_password_ref = None
entri_masuk_username_ref = None 
entri_masuk_password_ref = None 
var_tanggal = None

DATA_PENGGUNA = {
    "id_pengguna": None, 
    "username": "Pengguna Baru", 
    "email": "",
    "lama_periode": 5, 
    "lama_siklus": 28, 
    "tanggal_haid_terakhir": datetime.now() - timedelta(days=20), 
    "profile_image_path": 'dino_intip.png'
}

# ----------------------------------------------------------------------
#                         FUNGSI UTILITAS
# ----------------------------------------------------------------------

def lacak_input_tanggal(*args):
    global var_tanggal
    if not var_tanggal: return
    current_text = var_tanggal.get()
    digits_only = ''.join(filter(str.isdigit, current_text))
    formatted_text = ''
    if len(digits_only) > 8: digits_only = digits_only[:8]
    for i, char in enumerate(digits_only):
        if i == 2 or i == 4: formatted_text += '/'
        formatted_text += char
    if formatted_text != current_text:
        if hasattr(var_tanggal, '_trace_id'):
            var_tanggal.trace_remove('write', var_tanggal._trace_id)
        var_tanggal.set(formatted_text[:10])
        var_tanggal._trace_id = var_tanggal.trace_add('write', lacak_input_tanggal)

def bersihkan_jendela():
    if root:
        for widget in root.winfo_children():
            widget.destroy()

def buka_fitur_utama():
    bersihkan_jendela()
    fitur.App(root, DATA_PENGGUNA)

# ----------------------------------------------------------------------
#                     TAMPILAN HALAMAN (UI)
# ----------------------------------------------------------------------

def tampilkan_halaman_awal():
    root.deiconify() 
    root.title("HerDay - Halaman Awal")
    root.geometry("400x600")
    root.configure(fg_color="white")
    bersihkan_jendela()
    
    content_frame = ctk.CTkFrame(root, fg_color="white")
    content_frame.pack(pady=30, padx=20, fill="both", expand=True)
    try:
        illus_image = Image.open(PATH_ILUSTRASI).resize((250, 250), Image.Resampling.LANCZOS)
        illus = ImageTk.PhotoImage(illus_image)
        label_illus = ctk.CTkLabel(content_frame, image=illus, text="", fg_color="white")
        label_illus.image_ref = illus 
        label_illus.pack(pady=20)
    except:
        ctk.CTkLabel(content_frame, text="[Ilustrasi tidak ditemukan]").pack(pady=20)
    
    ctk.CTkButton(content_frame, text="Ayo mulai\nSaya anggota baru", command=aksi_mulai_baru, font=("Inter", 14, "bold"), fg_color=WARNA_LATAR, text_color=WARNA_AKSEN, hover_color="#E0B0B0", height=70, corner_radius=10).pack(fill="x", pady=(30, 10), padx=20)
    ctk.CTkButton(content_frame, text="Pulihkan data saya\nSaya pernah pakai aplikasi ini", command=aksi_pulihkan_data, font=("Inter", 14, "bold"), fg_color=WARNA_AKSEN, text_color="white", hover_color="#7A0825", height=70, corner_radius=10).pack(fill="x", pady=10, padx=20)

def tampilkan_registrasi_email():
    bersihkan_jendela()
    root.title("HerDay - Registrasi")
    root.configure(fg_color="white")
    ctk.CTkButton(root, text="←", command=tampilkan_halaman_awal, font=("Inter", 20), fg_color="white", text_color=WARNA_AKSEN, hover_color="#EEEEEE", width=40, height=40).place(x=10, y=10)
    
    content_frame = ctk.CTkFrame(root, fg_color="white")
    content_frame.pack(pady=100, padx=20, fill="both", expand=True)
    try:
        cal_image = Image.open(PATH_IKON_KALENDER).resize((100, 100), Image.Resampling.LANCZOS)
        cal = ImageTk.PhotoImage(cal_image)
        label_cal = ctk.CTkLabel(content_frame, image=cal, text="", fg_color="white")
        label_cal.image_ref = cal 
        label_cal.pack(pady=20)
    except:
        ctk.CTkLabel(content_frame, text="📅").pack(pady=20)
    
    ctk.CTkLabel(content_frame, text="Daftar untuk mulai mencatat siklus Anda", font=("Inter", 16, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=10)
    ctk.CTkButton(content_frame, text="Lanjutkan dengan email", command=tampilkan_input_email, font=("Inter", 14, "bold"), fg_color=WARNA_TOMBOL, text_color=WARNA_AKSEN, hover_color="#E0B0B0", height=70, corner_radius=10).pack(pady=50, padx=20, fill="x")
    
    ctk.CTkLabel(content_frame, text="Sudah punya akun?", font=("Inter", 10), fg_color="white", text_color=WARNA_AKSEN).pack(pady=(50, 0))
    ctk.CTkButton(content_frame, text="Masuk", command=aksi_pulihkan_data, font=("Inter", 12, "bold"), fg_color="white", text_color=WARNA_AKSEN, hover_color="#EEEEEE", width=50, height=30).pack()

def tampilkan_input_email():
    global entri_email_ref
    bersihkan_jendela()
    root.title("HerDay - Masukkan Email")
    root.configure(fg_color="white")
    ctk.CTkButton(root, text="←", command=tampilkan_registrasi_email, font=("Inter", 20), fg_color="white", text_color=WARNA_AKSEN, hover_color="#EEEEEE", width=40, height=40).place(x=10, y=10)
    
    content_frame = ctk.CTkFrame(root, fg_color="white")
    content_frame.pack(pady=100, padx=20, fill="x")
    ctk.CTkLabel(content_frame, text="Masukkan email Anda", font=("Inter", 16, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=20, anchor="w", padx=20)
    entri_email_ref = ctk.CTkEntry(content_frame, font=("Inter", 14), corner_radius=10, border_color=WARNA_LATAR, border_width=2, fg_color="white", text_color="black", justify="left")
    entri_email_ref.pack(fill="x", ipady=10, padx=20)
    ctk.CTkButton(content_frame, text="Lanjut", command=aksi_lanjut_email, font=("Inter", 14, "bold"), fg_color=WARNA_LATAR, text_color=WARNA_AKSEN, hover_color="#E0B0B0", height=50, corner_radius=10).pack(pady=30, padx=20, fill="x")

def tampilkan_buat_akun():
    global entri_username_ref, entri_password_ref 
    bersihkan_jendela()
    root.title("HerDay - Buat Akun")
    root.configure(fg_color="white")
    ctk.CTkButton(root, text="←", command=tampilkan_input_email, font=("Inter", 20), fg_color="white", text_color=WARNA_AKSEN, hover_color="#EEEEEE", width=40, height=40).place(x=10, y=10)
    
    content_frame = ctk.CTkFrame(root, fg_color="white")
    content_frame.pack(pady=100, padx=20, fill="x")
    ctk.CTkLabel(content_frame, text="Buat nama pengguna", font=("Inter", 16, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=(20, 5), anchor="w", padx=20)
    entri_username_ref = ctk.CTkEntry(content_frame, font=("Inter", 14), corner_radius=10, border_color=WARNA_LATAR, border_width=2, fg_color="white", text_color="black", justify="left")
    entri_username_ref.pack(fill="x", ipady=10, padx=20)
    ctk.CTkLabel(content_frame, text="Buat kata sandi *minimal 6 karakter", font=("Inter", 16, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=(30, 5), anchor="w", padx=20)
    entri_password_ref = ctk.CTkEntry(content_frame, font=("Inter", 14), corner_radius=10, border_color=WARNA_LATAR, border_width=2, fg_color="white", text_color="black", justify="left", show="*")
    entri_password_ref.pack(fill="x", ipady=10, padx=20)
    ctk.CTkButton(content_frame, text="Lanjut", command=aksi_buat_akun, font=("Inter", 14, "bold"), fg_color=WARNA_LATAR, text_color=WARNA_AKSEN, hover_color="#E0B0B0", height=50, corner_radius=10).pack(pady=40, padx=20, fill="x")

def tampilkan_input_siklus_1():
    global entri_lama_periode
    bersihkan_jendela()
    root.title("HerDay - Input Siklus 1/3")
    root.configure(fg_color="white")
    ctk.CTkButton(root, text="←", command=tampilkan_buat_akun, font=("Inter", 20), fg_color="white", text_color=WARNA_AKSEN, hover_color="#EEEEEE", width=40, height=40).place(x=10, y=10)
    
    content_frame = ctk.CTkFrame(root, fg_color="white")
    content_frame.pack(pady=100, padx=20, fill="x")
    ctk.CTkLabel(content_frame, text="1/3", font=("Inter", 18, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=(20, 10))
    ctk.CTkLabel(content_frame, text="Berapa hari biasanya haid Anda berlangsung?", font=("Inter", 16, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=(0, 5))
    ctk.CTkLabel(content_frame, text="Pendarahan biasanya berlangsung antara 4-7 hari", font=("Inter", 10), fg_color="white", text_color="#888888").pack(pady=(0, 30))
    entri_lama_periode = ctk.CTkEntry(content_frame, font=("Inter", 18), corner_radius=10, border_color=WARNA_AKSEN, border_width=2, fg_color="white", text_color="black", justify="center")
    entri_lama_periode.pack(fill="x", ipady=15, padx=20)
    ctk.CTkButton(content_frame, text="Lanjut", command=aksi_siklus_1, font=("Inter", 14, "bold"), fg_color=WARNA_LATAR, text_color=WARNA_AKSEN, hover_color="#E0B0B0", height=50, corner_radius=10).pack(pady=50, padx=20, fill="x")

def tampilkan_input_siklus_2():
    global entri_lama_siklus
    bersihkan_jendela()
    root.title("HerDay - Input Siklus 2/3")
    root.configure(fg_color="white")
    ctk.CTkButton(root, text="←", command=tampilkan_input_siklus_1, font=("Inter", 20), fg_color="white", text_color=WARNA_AKSEN, hover_color="#EEEEEE", width=40, height=40).place(x=10, y=10)
    
    content_frame = ctk.CTkFrame(root, fg_color="white")
    content_frame.pack(pady=100, padx=20, fill="x")
    ctk.CTkLabel(content_frame, text="2/3", font=("Inter", 18, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=(20, 10))
    ctk.CTkLabel(content_frame, text="Berapa hari biasanya siklus Anda berlangsung?", font=("Inter", 16, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=(0, 5))
    ctk.CTkLabel(content_frame, text="Durasi antara dua tanggal mulai haid, biasanya 21-35 hari", font=("Inter", 10), fg_color="white", text_color="#888888").pack(pady=(0, 30))
    entri_lama_siklus = ctk.CTkEntry(content_frame, font=("Inter", 18), corner_radius=10, border_color=WARNA_AKSEN, border_width=2, fg_color="white", text_color="black", justify="center")
    entri_lama_siklus.pack(fill="x", ipady=15, padx=20)
    ctk.CTkButton(content_frame, text="Lanjut", command=aksi_siklus_2, font=("Inter", 14, "bold"), fg_color=WARNA_LATAR, text_color=WARNA_AKSEN, hover_color="#E0B0B0", height=50, corner_radius=10).pack(pady=50, padx=20, fill="x")

def tampilkan_input_siklus_3():
    global entri_tanggal_mulai, var_tanggal 
    bersihkan_jendela()
    root.title("HerDay - Input Siklus 3/3")
    root.configure(fg_color="white")
    ctk.CTkButton(root, text="←", command=tampilkan_input_siklus_2, font=("Inter", 20), fg_color="white", text_color=WARNA_AKSEN, hover_color="#EEEEEE", width=40, height=40).place(x=10, y=10)
    
    content_frame = ctk.CTkFrame(root, fg_color="white")
    content_frame.pack(pady=100, padx=20, fill="x")
    ctk.CTkLabel(content_frame, text="3/3", font=("Inter", 18, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=(20, 10))
    ctk.CTkLabel(content_frame, text="Kapan tanggal mulai haid terakhir Anda?", font=("Inter", 16, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=(0, 30))
    
    var_tanggal = ctk.StringVar(value="dd/mm/yyyy") 
    var_tanggal._trace_id = var_tanggal.trace_add('write', lacak_input_tanggal) 
    entri_tanggal_mulai = ctk.CTkEntry(content_frame, textvariable=var_tanggal, font=("Inter", 18), corner_radius=10, border_color=WARNA_AKSEN, border_width=2, fg_color="white", text_color="black", justify="center")
    entri_tanggal_mulai.pack(fill="x", ipady=15, padx=20)
    ctk.CTkButton(content_frame, text="Selesai", command=aksi_siklus_3, font=("Inter", 14, "bold"), fg_color=WARNA_LATAR, text_color=WARNA_AKSEN, hover_color="#E0B0B0", height=50, corner_radius=10).pack(pady=50, padx=20, fill="x")

def tampilkan_login_restore():
    global entri_masuk_username_ref, entri_masuk_password_ref 
    bersihkan_jendela()
    root.title("HerDay - Masuk/Pulihkan")
    root.configure(fg_color="white")
    ctk.CTkButton(root, text="←", command=tampilkan_halaman_awal, font=("Inter", 20), fg_color="white", text_color=WARNA_AKSEN, hover_color="#EEEEEE", width=40, height=40).place(x=10, y=10)
    
    content_frame = ctk.CTkFrame(root, fg_color="white")
    content_frame.pack(pady=100, padx=20, fill="x")
    ctk.CTkLabel(content_frame, text="Masukkan nama pengguna/email Anda", font=("Inter", 16, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=(20, 5), anchor="w", padx=20)
    entri_masuk_username_ref = ctk.CTkEntry(content_frame, font=("Inter", 14), corner_radius=10, border_color=WARNA_LATAR, border_width=2, fg_color="white", text_color="black", justify="left")
    entri_masuk_username_ref.pack(fill="x", ipady=10, padx=20)
    ctk.CTkLabel(content_frame, text="Masukkan kata sandi Anda *minimal 6", font=("Inter", 16, "bold"), fg_color="white", text_color=WARNA_AKSEN).pack(pady=(30, 5), anchor="w", padx=20)
    entri_masuk_password_ref = ctk.CTkEntry(content_frame, font=("Inter", 14), corner_radius=10, border_color=WARNA_LATAR, border_width=2, fg_color="white", text_color="black", justify="left", show="*")
    entri_masuk_password_ref.pack(fill="x", ipady=10, padx=20)
    ctk.CTkButton(content_frame, text="Masuk / Pulihkan Data", command=aksi_login_restore, font=("Inter", 14, "bold"), fg_color=WARNA_AKSEN, text_color="white", hover_color="#7A0825", height=50, corner_radius=10).pack(pady=40, padx=20, fill="x")

# --- PERBAIKAN TAMPILAN SUKSES LOGIN (DESIGN ASLI) ---
def tampilkan_halaman_sukses_login():
    bersihkan_jendela()
    root.title("HerDay - Berhasil Masuk")
    WARNA_LATAR_SUKSES = "#F7C3C9" 
    root.configure(fg_color=WARNA_LATAR_SUKSES) 
    content_frame = ctk.CTkFrame(root, fg_color=WARNA_LATAR_SUKSES)
    content_frame.pack(expand=True)
    
    # Canvas centang sesuai kode asli Anda
    canvas_check = Canvas(content_frame, width=120, height=120, bg=WARNA_LATAR_SUKSES, highlightthickness=0)
    canvas_check.create_oval(10, 10, 110, 110, fill="white", outline="white")
    canvas_check.create_line(35, 60, 55, 80, fill=WARNA_AKSEN, width=8, capstyle="round") 
    canvas_check.create_line(55, 80, 85, 40, fill=WARNA_AKSEN, width=8, capstyle="round") 
    canvas_check.pack(pady=50)
    
    ctk.CTkLabel(content_frame, text="Berhasil Masuk", font=("Inter", 16, "bold"), fg_color=WARNA_LATAR_SUKSES, text_color="white").pack(pady=20)
    root.after(1500, buka_fitur_utama)

# --- PERBAIKAN TAMPILAN SUKSES SIGN-IN (DESIGN ASLI) ---
def tampilkan_halaman_sukses():
    bersihkan_jendela()
    root.title("HerDay - Akun Sukses")
    root.configure(fg_color=WARNA_LATAR) 
    content_frame = ctk.CTkFrame(root, fg_color=WARNA_LATAR)
    content_frame.pack(expand=True)
    
    # Canvas centang sesuai kode asli Anda
    canvas_check = Canvas(content_frame, width=120, height=120, bg=WARNA_LATAR, highlightthickness=0)
    canvas_check.create_oval(10, 10, 110, 110, fill="white", outline="white")
    canvas_check.create_line(35, 60, 55, 80, fill=WARNA_AKSEN, width=8, capstyle="round") 
    canvas_check.create_line(55, 80, 85, 40, fill=WARNA_AKSEN, width=8, capstyle="round") 
    canvas_check.pack(pady=50)
    
    ctk.CTkLabel(content_frame, text="Akun Anda berhasil dibuat", font=("Inter", 16, "bold"), fg_color=WARNA_LATAR, text_color="white").pack(pady=20)
    root.after(1500, buka_fitur_utama)

# ----------------------------------------------------------------------
#                         LOGIKA LOADING BAR & SPLASH
# ----------------------------------------------------------------------

def update_progress(splash, canvas, bar_item, current_width, target_width, max_width, delay, step):
    if current_width < target_width:
        new_width = min(current_width + step, target_width)
        canvas.delete(bar_item)
        bar_item = canvas.create_rectangle((max_width - 200) / 2, 415, (max_width - 200) / 2 + new_width, 425, fill=WARNA_AKSEN, outline=WARNA_AKSEN)
        splash.after(delay, update_progress, splash, canvas, bar_item, new_width, target_width, max_width, delay, step)
    else:
        splash.after(500, splash.destroy) 
        tampilkan_halaman_awal() 

def tampilkan_splash():
    root.withdraw() 
    splash = Toplevel(root) 
    splash.title("HerDay Memuat")
    WINDOW_WIDTH = 500 
    WINDOW_HEIGHT = 500
    splash.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    splash.configure(bg=WARNA_LATAR) 
    splash.overrideredirect(True) 
    
    sw = root.winfo_screenwidth()
    sh = root.winfo_screenheight()
    splash.geometry(f"+{(sw-WINDOW_WIDTH)//2}+{(sh-WINDOW_HEIGHT)//2}")
    
    canvas = Canvas(splash, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg=WARNA_LATAR, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    
    try:
        logo_image = Image.open(PATH_LOGO).resize((150, 150), Image.Resampling.LANCZOS)
        logo = ImageTk.PhotoImage(logo_image)
        canvas.create_image(WINDOW_WIDTH/2, 170, image=logo)
        splash.logo_ref = logo 
    except:
        canvas.create_text(WINDOW_WIDTH/2, 170, text="HerDay", fill=WARNA_AKSEN, font=("Inter", 24, "bold"))
    
    canvas.create_text(WINDOW_WIDTH/2, 270, text="HerDay", fill=WARNA_TEKS, font=("Inter", 20, "bold"))
    
    MAX_BAR_LENGTH = 200 
    canvas.create_rectangle((WINDOW_WIDTH - MAX_BAR_LENGTH) / 2, 415, (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2 + MAX_BAR_LENGTH, 425, fill="white", outline="white")
    initial_bar = canvas.create_rectangle((WINDOW_WIDTH - MAX_BAR_LENGTH) / 2, 415, (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2, 425, fill=WARNA_AKSEN, outline=WARNA_AKSEN)
    
    DURATION_MS = 3000
    FRAME_RATE_MS = 30 
    TOTAL_FRAMES = DURATION_MS // FRAME_RATE_MS
    STEP_SIZE = MAX_BAR_LENGTH / TOTAL_FRAMES
    update_progress(splash, canvas, initial_bar, 0, MAX_BAR_LENGTH, WINDOW_WIDTH, FRAME_RATE_MS, STEP_SIZE)


# ----------------------------------------------------------------------
#                             LOGIKA AKSI
# ----------------------------------------------------------------------

def aksi_mulai_baru(): tampilkan_registrasi_email()
def aksi_pulihkan_data(): tampilkan_login_restore()

def aksi_lanjut_email():
    global entri_email_ref
    if entri_email_ref:
        email = entri_email_ref.get().strip()
        if "@" in email and "." in email:
            DATA_PENGGUNA["email"] = email
            tampilkan_buat_akun()
        else: messagebox.showerror("Error", "Format email tidak valid")
    else: messagebox.showerror("Error", "Entri email error")

def aksi_buat_akun():
    global entri_username_ref, entri_password_ref
    u = entri_username_ref.get().strip()
    p = entri_password_ref.get()
    if u and len(p) >= 6:
        DATA_PENGGUNA["username"], DATA_PENGGUNA["temp_password"] = u, p
        tampilkan_input_siklus_1()
    else: messagebox.showerror("Error", "Username kosong atau Password kurang dari 6 karakter")

def aksi_siklus_1():
    try:
        h = int(entri_lama_periode.get())
        if 1 <= h <= 15: DATA_PENGGUNA["lama_periode"] = h; tampilkan_input_siklus_2()
        else: raise ValueError
    except: messagebox.showerror("Error", "Masukkan angka 1-15")

def aksi_siklus_2():
    try:
        h = int(entri_lama_siklus.get())
        if 21 <= h <= 35: DATA_PENGGUNA["lama_siklus"] = h; tampilkan_input_siklus_3()
        else: raise ValueError
    except: messagebox.showerror("Error", "Masukkan angka 21-35")

def aksi_siklus_3():
    try:
        tgl_str = entri_tanggal_mulai.get()
        tgl_obj = datetime.strptime(tgl_str, '%d/%m/%Y')
        res = db_manager.daftar_pengguna_baru(DATA_PENGGUNA["username"], DATA_PENGGUNA["email"], DATA_PENGGUNA["temp_password"], DATA_PENGGUNA["lama_periode"], DATA_PENGGUNA["lama_siklus"], tgl_obj)
        if res > 0: 
            DATA_PENGGUNA["id_pengguna"] = res
            DATA_PENGGUNA["tanggal_haid_terakhir"] = tgl_obj
            tampilkan_halaman_sukses()
        else: messagebox.showerror("Gagal", "Username/Email sudah terdaftar")
    except: messagebox.showerror("Error", "Format tanggal salah (DD/MM/YYYY)")

def aksi_login_restore():
    u, p = entri_masuk_username_ref.get(), entri_masuk_password_ref.get()
    data = db_manager.cek_login_pengguna(u, p)
    if data: 
        DATA_PENGGUNA.update(data)
        tampilkan_halaman_sukses_login()
    else: messagebox.showerror("Gagal", "Username atau Password salah")

# ----------------------------------------------------------------------
#                             MAIN PROGRAM
# ----------------------------------------------------------------------

def main(root_window=None):
    global root
    if root_window: root = root_window
    else: root = ctk.CTk(); root.geometry("400x600")
    tampilkan_splash()
    if not root_window: root.mainloop()

if __name__ == "__main__": 
    main()