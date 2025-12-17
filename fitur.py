# fitur.py (VERSI FINAL & STABIL)
import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, Canvas, StringVar, filedialog
from functools import partial
from PIL import Image, ImageTk
from PIL.Image import Resampling
import os
import sys
from datetime import date, timedelta, datetime
import calendar
import random
from customtkinter import CTkInputDialog
# --- IMPORT DB MANAGER ---
import db_manager 

# Pygame untuk Soundscapes (Opsional - Diperiksa untuk menghindari crash jika tidak terinstall)
try:
    import pygame 
except ImportError:
    print("Peringatan: Pygame library tidak ditemukan. Fitur Soundscapes akan dinonaktifkan.")
    pygame = None

# ----------------------------------------------------------------------
#             KONFIGURASI GLOBAL & UTILITY (DITEMPATKAN DI AWAL)
# ----------------------------------------------------------------------

# --- FUNGSI UTILITY DASAR ---

def resource_path(relative_path):
    """Dapatkan path absolut ke resource."""
    try:
        # Path untuk executable yang di-bundle (PyInstaller)
        base_path = sys._MEIPASS
    except Exception:
        # Path untuk development
        base_path = os.path.dirname(os.path.abspath(__file__)) 
    
    # Cek jika script dijalankan dari .vscode, naik satu tingkat
    if os.path.basename(base_path) == ".vscode":
        base_path = os.path.dirname(base_path)
        
    return os.path.join(base_path, relative_path)

def load_app_image(image_name, width, height):
    """Memuat gambar dari sub-folder 'assets' atau dari path absolut."""
    try:
        if os.path.exists(image_name) and not os.path.isdir(image_name):
            path = image_name
        else:
            path = resource_path(os.path.join("assets", image_name))
            
        # Gunakan Resampling.LANCZOS yang lebih baik untuk kualitas
        img = Image.open(path).resize((width, height), Resampling.LANCZOS)
        return ctk.CTkImage(light_image=img, size=(width, height))
    except FileNotFoundError:
        print(f"Error: File gambar '{image_name}' tidak ditemukan. Menggunakan placeholder.")
        img = Image.new('RGB', (width, height), color = 'red')
        return ctk.CTkImage(light_image=img, size=(width, height))
    except Exception as e:
        print(f"Error memuat gambar {image_name}: {e}")
        img = Image.new('RGB', (width, height), color = 'yellow')
        return ctk.CTkImage(light_image=img, size=(width, height))


# --- KONFIGURASI WARNA GLOBAL (Ditarik dari db_manager) ---
ctk.set_appearance_mode("Light") 

# Ambil konstanta dari db_manager
PINK_BG = db_manager.PINK_BG 
CARD_BG = db_manager.CARD_BG 
PINK_DARK = db_manager.PINK_DARK 
PINK_MEDIUM = db_manager.PINK_MEDIUM 
ACCENT_PINK = db_manager.ACCENT_PINK
PRIMARY_TEXT = db_manager.PRIMARY_TEXT
LIGHT_BG = db_manager.LIGHT_BG
BAR_COLOR = db_manager.PRIMARY_TEXT 

PINK_TEXT_CALENDAR = db_manager.PINK_TEXT_CALENDAR 
PINK_BG_CALENDAR = db_manager.PINK_BG_CALENDAR 
TODAY_COLOR = db_manager.TODAY_COLOR 
SELECTED_COLOR = db_manager.SELECTED_COLOR 

SOUNDSCAPE_BG = PINK_BG
DARK_THEME_COLOR = PINK_DARK 
FUN_FONT = "Comic Sans MS" 

# --- DATA POSE YOGA & MOOD QUOTES ---

yoga_poses_data = [
    {"name": "Butterfly Pose", "image_path": "butterfly_pose.jpg", "benefits": "Membantu melancarkan sirkulasi darah di daerah panggul | Memperbaiki ketidakteraturan siklus menstruasi.", "instructions": ["Duduk dengan tubuh tegak lurus ke atas.", "Perlahan satukan telapak kaki berlawanan, dan tarik tumit ke selangkangan.", "Tekan kedua lutut secara perlahan dengan pernapasan konstan dan tahan selama 30-60 detik.", "Kemudian tarik napas, perlahan angkat lutut, pegang bagian depan betis dengan kedua tangan, rilekskan punggung, dan ulangi latihan."]},
    {"name": "Cat Pose", "image_path": "cat_pose.jpg", "benefits": "Memperkuat kembalinya darah ke rongga perut | Melancarkan keluarnya darah haid | Meredakan nyeri haid dan ketidaknyamanan, serta meredakan sakit pinggang.", "instructions": ["Ambil posisi merangkak dengan paha tegak lurus dengan betis dan dada.", "Tahan telapak tangan di atas lantai, lengan tegak lurus dengan tanah, selebar bahu, dan ujung jari mengarah ke depan.", "Jaga pinggang agar tetap lurus, betis dan punggung kaki menyentuh lantai.", "Saat menarik napas, perlahan angkat pinggul, tekuk pinggang sedikit ke bawah, lihat ke depan, turunkan bahu, dan jaga tulang belakang, leher, serta tulang belakang dalam garis lurus."]},
    {"name": "Reclining Bound Angle Pose", "image_path": "reclining_bound_angle_pose.jpg", "benefits": "Mengatur tekanan darah | Meredakan nyeri punggung bawah | Meredakan nyeri haid.", "instructions": ["Berbaring telentang, letakkan salah satu ujung bantal di pantat dan letakkan selimut di ujung atas kepala (sebagai penyangga).", "Satukan kaki (seperti Butterfly Pose), tumit diselipkan ke selangkangan, paha mengarah ke samping luar.", "Rentangkan kedua tangan ke samping dengan siku di lantai, telapak tangan mengarah ke atas.", "Pada awal latihan, tetap dalam pose ini selama 1 menit. Dengan latihan terus menerus, waktu dapat diperpanjang menjadi 5-10 menit."]},
    {"name": "Pillow Baby Pose", "image_path": "pillow_baby_pose.jpg", "benefits": "Meregangkan otot-otot punggung bawah | Mengendurkan seluruh tubuh | Mengurangi stres mental.", "instructions": ["Ambil posisi berlutut, letakkan bantal di antara kedua kaki, dengan dua kaki saling bersentuhan.", "Baringkan kepala dan tubuh di atas bantal. Dahi atau pipi berada di atas bantal, dan leher sejajar dengan tulang belakang.", "Letakkan tangan di atas lantai atau di sisi tubuh.", "Bekerja sama dengan pernapasan perut, pertahankan pose ini untuk waktu yang tak terbatas. Ingat untuk beralih ke sisi lain untuk mempertahankan peregangan yang merata di kedua sisi leher."]}
]

MOOD_QUOTES = {
    "Angry": ["Jangan ambil keputusan saat marah.", "Marah itu seperti minum racun.", "Ambil napas dalam. Kemarahan berlalu.", "Kendalikan emosimu.", "Pilih ketenangan."],
    "Sad": ["Tidak apa-apa untuk tidak baik-baik saja.", "Anda kuat, dan ini hanya sementara.", "Setiap akhir adalah awal yang baru.", "Air mata adalah kata-kata yang tidak bisa diucapkan hati.", "Hal-hal yang baik akan datang."],
    "Happy": ["Terus pancarkan kebahagiaan itu!", "Senyummu hari ini adalah alasan bagi orang lain untuk tersenyum juga.", "Kebahagiaan bukan tentang memiliki.", "Nikmati hal-hal kecil.", "Rayakan setiap kemenangan kecil. Hidup layak dirayakan!"],
    "Worried": ["Fokus pada satu langkah kecil.", "Tarik napas. Ingat, kekhawatiran hari esok belum tentu terjadi hari ini.", "Anda tidak bisa mengendalikan semuanya.", "Kekhawatiran adalah pemakaian imajinasi yang salah.", "Apa yang harus ditakuti hari ini?"],
    "Bored": ["Waktunya mencoba sesuatu yang baru!", "Kehidupan adalah kanvas, ayo tambahkan warna baru.", "Rasa bosan adalah panggilan untuk bertindak.", "Tantang dirimu.", "Ubah rutinitasmu."],
}

# --- FUNGSI PERHITUNGAN SIKLUS DINAMIS ---

def calculate_period_status(user_data, current_date):
    """Menghitung status siklus menstruasi (Haid, Akan Datang, Terlambat)."""
    
    last_start_date = user_data.get("tanggal_haid_terakhir", date.today())
    period_len = user_data.get("lama_periode", 5) 
    cycle_len = user_data.get("lama_siklus", 28)
    
    if isinstance(last_start_date, datetime):
        last_start_date = last_start_date.date()
    elif isinstance(last_start_date, str):
        try:
            last_start_date = datetime.strptime(last_start_date, "%Y-%m-%d").date()
        except ValueError:
            return "Pelacakan:", "Data Periode Tidak Ada", ""
    
    if period_len <= 0 or cycle_len <= 0:
        return "Pelacakan:", "Data Siklus Tidak Lengkap", ""

    days_since_last_period = (current_date - last_start_date).days
    next_expected_period = last_start_date + timedelta(days=cycle_len)

    if 0 <= days_since_last_period < period_len:
        period_day = days_since_last_period + 1
        status_text_main = "Menstruasi:"
        status_text_sub = f"Hari ke-{period_day}"
        cycle_info = f"Siklus terakhir {cycle_len} hari"

    elif days_since_last_period < cycle_len:
        days_until_next_period = (next_expected_period - current_date).days
        status_text_main = "Haid Akan Datang:"
        status_text_sub = f"H-{days_until_next_period} hari lagi"
        cycle_info = f"Siklus rata-rata {cycle_len} hari"

    else:
        days_late_num = max(0, days_since_last_period - cycle_len) 
        status_text_main = "Terlambat Haid:"
        status_text_sub = f"Telat {days_late_num} hari"
        cycle_info = f"Siklus rata-rata {cycle_len} hari"

    return status_text_main, status_text_sub, cycle_info

# --- FUNGSI HEADER UNTUK SETTINGS ---
def create_settings_header(parent_frame, title, controller, show_back_button=False):
    header = ctk.CTkFrame(parent_frame, fg_color=PINK_DARK, height=80, corner_radius=0)
    header.grid(row=0, column=0, sticky="nsew")
    header.grid_columnconfigure(0, weight=0 if show_back_button else 1)
    header.grid_columnconfigure(1, weight=1 if show_back_button else 0)

    if show_back_button:
        ctk.CTkButton(header, text="<", command=lambda: controller.show_page("MainSettingsFrame"), width=50, height=50, fg_color="transparent", hover_color=PINK_MEDIUM, text_color=CARD_BG, font=ctk.CTkFont(family=FUN_FONT, size=28, weight="bold")).grid(row=0, column=0, padx=(10, 0), pady=15, sticky="w")
        ctk.CTkLabel(header, text=title, font=ctk.CTkFont(family=FUN_FONT, size=28, weight="bold"), text_color=CARD_BG).grid(row=0, column=1, pady=25, sticky="w")
    else:
        ctk.CTkLabel(header, text=title, font=ctk.CTkFont(family=FUN_FONT, size=28, weight="bold"), text_color=CARD_BG).grid(row=0, column=0, padx=30, pady=25, sticky="w")
        ctk.CTkButton(header, text="X", command=lambda: controller.show_page("HomePage"), width=50, height=50, fg_color="transparent", hover_color=PINK_MEDIUM, text_color=CARD_BG, font=ctk.CTkFont(family=FUN_FONT, size=28, weight="bold")).grid(row=0, column=1, padx=(10, 20), pady=15, sticky="e")

# ----------------------------------------------------------------------
#                             KELAS FITUR
# ----------------------------------------------------------------------

class HomePage(ctk.CTkFrame):
    def __init__(self, master, controller): 
        super().__init__(master, fg_color=PINK_BG)
        self.controller = controller
        self.id_pengguna = self.controller.user_data.get("id_pengguna")
        self.username = self.controller.user_data.get("username", "Pengguna")
        self.user_data = controller.user_data
        
        self.today_date_str = date.today().isoformat()
        self.daily_log = db_manager.ambil_log_harian(self.id_pengguna, self.today_date_str)
        
        self.drink_count = self.daily_log.get('AsupanAirGelas', 0) 
        self.max_drinks = 8
        self.is_glass_marked = [True] * self.drink_count + [False] * (self.max_drinks - self.drink_count)
        self.quote_label = None 
        
        # Memuat gambar
        self.dino_img = load_app_image("dino_poppy-removebg-preview.png", 130, 160) 
        self.glass_default_img = load_app_image("gelas3_icon_filled.png", 80, 100) 
        self.glass_marked_img = load_app_image("gelas3_icon_star.png", 80, 120) 
        self.profile_pic_img = load_app_image(self.controller.profile_image_path, 120, 150) 
        self.mood_images = { 
             "Angry": load_app_image("mood_angry.png-removebg-preview.png", 50, 50),
             "Sad": load_app_image("mood_sad.png-removebg-preview.png", 50, 50),
             "Happy": load_app_image("mood_happy.png-removebg-preview.png", 50, 50),
             "Worried": load_app_image("mood_worried.png-removebg-preview.png", 50, 50),
             "Bored": load_app_image("mood_bored.png-removebg-preview.png", 50, 50),
        }

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(1, weight=1) 
        
        self.create_home_content()
        
        initial_mood = self.daily_log.get('Mood')
        if initial_mood:
             self.select_mood(initial_mood, is_initial=True)

    def create_home_content(self):
        self.create_header_content()
        self.create_left_panel()
        self.create_water_tracker()
        
    def create_header_content(self):
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(10, 20), padx=20)
        ctk.CTkButton(header_frame, text="☰", width=40, corner_radius=10, 
                      command=lambda: self.controller.show_page("MainSettingsFrame"), 
                      fg_color=PINK_MEDIUM, hover_color=PINK_DARK, text_color="white").pack(side="left")

    def create_left_panel(self):
        left_panel = ctk.CTkFrame(self, fg_color="transparent")
        left_panel.grid(row=1, column=0, sticky="nwe", padx=20, pady=10)
        
        period_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        period_frame.pack(anchor="nw", fill="x", pady=(0, 20), padx=0) 
        
        today_date = date.today() 
        status_main, status_sub, cycle_info = calculate_period_status(self.user_data, today_date)
        
        padding_kiri_periode = 80
        
        ctk.CTkLabel(period_frame, text=status_main, font=ctk.CTkFont(family=FUN_FONT, size=24, weight="bold"), text_color=PINK_DARK).pack(anchor="w", pady=(0, 0), padx=padding_kiri_periode)
        self.period_day_label = ctk.CTkLabel(period_frame, text=status_sub, font=ctk.CTkFont(family=FUN_FONT, size=30, weight="bold"), text_color=PINK_DARK)
        self.period_day_label.pack(anchor="w", pady=(0, 0), padx=padding_kiri_periode)
        ctk.CTkLabel(period_frame, text=cycle_info, text_color="#777", font=ctk.CTkFont(family=FUN_FONT, size=12)).pack(anchor="w", pady=(0, 0), padx=padding_kiri_periode)
        
        ctk.CTkButton(period_frame, text="Log Haid Baru", command=self.open_edit_period_dialog,
                      fg_color=PINK_MEDIUM, hover_color=PINK_DARK, font=ctk.CTkFont(family=FUN_FONT, weight="bold"), text_color="white").pack(anchor="w", pady=(5, 10), padx=padding_kiri_periode)

        # --- DINO & BUBBLE CHAT ---
        self.dino_label = ctk.CTkLabel(left_panel, text="", image=self.dino_img, fg_color="transparent")
        self.dino_label.place(relx=0.95, rely=0.01, anchor="ne") 
        self.bubble_label = ctk.CTkLabel(left_panel, text=f"Hi, {self.username}!", font=ctk.CTkFont(family="Inter", size=14, weight="bold"), text_color=BAR_COLOR, fg_color="white", corner_radius=10, pady=8, padx=15)
        self.bubble_label.place(relx=0.75, rely=0.08, anchor="ne") 

        # --- Mood Tracker ---
        ctk.CTkLabel(left_panel, text="How are you feeling today?", text_color=PINK_DARK, font=ctk.CTkFont(family=FUN_FONT, size=23, weight="bold")).pack(anchor="w", pady=(10, 5)) 
        ctk.CTkLabel(left_panel, text="Select one!", text_color="#777", font=ctk.CTkFont(family=FUN_FONT, size=15)).pack(anchor="w", pady=(0, 5)) 

        mood_frame = ctk.CTkFrame(left_panel, fg_color="#FCECF4")
        mood_frame.pack(fill="x", pady=12) 
        mood_frame.grid_columnconfigure((0, 1, 2, 3, 4), weight=1)
        
        moods = ["Angry", "Sad", "Happy", "Worried", "Bored"]
        for i, mood in enumerate(moods):
            mood_frame_container = ctk.CTkFrame(mood_frame, width=65, height=65, corner_radius=10, fg_color="transparent") 
            mood_frame_container.grid(row=0, column=i, padx=3)
            mood_image_label = ctk.CTkLabel(mood_frame_container, text="", 
                                            image=self.mood_images[mood], fg_color="transparent", cursor="hand2") 
            mood_image_label.pack(expand=True, padx=3, pady=3)
            mood_image_label.bind("<Button-1>", lambda event, m=mood: self.select_mood(m))
            ctk.CTkLabel(mood_frame, text=mood, font=ctk.CTkFont(family=FUN_FONT, size=12)).grid(row=1, column=i, padx=3)
            setattr(self, f"mood_btn_{mood}", mood_frame_container)
            
        self.quote_label = ctk.CTkLabel(left_panel, text="Pilih mood-mu untuk melihat quote...", 
                                        text_color="#888", wraplength=350, justify="center", font=ctk.CTkFont(family=FUN_FONT, size=14, slant="italic")) 
        self.quote_label.pack(fill="x", pady=(10, 20)) 
        
    def create_water_tracker(self):
        water_panel = ctk.CTkFrame(self, fg_color=CARD_BG, corner_radius=15)
        water_panel.grid(row=1, column=1, sticky="nsew", padx=20, pady=10)
        water_panel.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(water_panel, text="Drink your water!", font=ctk.CTkFont(family=FUN_FONT, size=22, weight="bold"), text_color="#00BCD4").pack(pady=(15, 10)) 
        
        self.glass_frame = ctk.CTkFrame(water_panel, fg_color="transparent")
        self.glass_frame.pack(pady=10, padx=10)
        
        self.glass_labels = []
        for i in range(self.max_drinks):
            row = 0 if i < 4 else 1 
            col = i % 4
            
            image_to_use = self.glass_marked_img if self.is_glass_marked[i] else self.glass_default_img
            color_to_use = PINK_DARK if self.is_glass_marked[i] else "#777"
            
            glass_label = ctk.CTkLabel(self.glass_frame, text="250ml", 
                                       image=image_to_use, compound="top", text_color=color_to_use)
            
            glass_label.bind("<Button-1>", lambda event, index=i: self.click_glass(event, index))
            
            glass_label.grid(row=row, column=col, padx=5, pady=5)
            self.glass_labels.append(glass_label)
            
        self.water_info_label = ctk.CTkLabel(water_panel, text="", font=ctk.CTkFont(family=FUN_FONT, size=14, weight="bold"))
        self.water_info_label.pack(pady=(10, 5))
        self.update_drink_info() 
        
        ctk.CTkButton(water_panel, text="Reset Air", command=self.reset_water_tracker, 
                      fg_color=PINK_MEDIUM, hover_color=PINK_DARK, font=ctk.CTkFont(family=FUN_FONT, weight="bold")).pack(fill="x", padx=20, pady=(5, 15))

        ctk.CTkLabel(water_panel, text="*Klik gelas yang sudah Anda minum untuk menandainya", 
                      text_color=PINK_MEDIUM, font=ctk.CTkFont(family=FUN_FONT, size=10)).pack(pady=(5, 15))

    def click_glass(self, event, index):
        if not self.is_glass_marked[index]:
            self.glass_labels[index].configure(image=self.glass_marked_img, text_color=PINK_DARK)
            self.is_glass_marked[index] = True
            
        else:
            if index == self.drink_count - 1:
                self.glass_labels[index].configure(image=self.glass_default_img, text_color="#777")
                self.is_glass_marked[index] = False
            else:
                 messagebox.showwarning("Perhatian", "Anda hanya bisa membatalkan gelas yang terakhir diminum secara berurutan.")
                 return

        self.drink_count = sum(self.is_glass_marked)
        self.update_drink_info()
        
        db_manager.log_data_harian(self.id_pengguna, self.today_date_str, asupan_air=self.drink_count)
        
        if self.drink_count == self.max_drinks:
            messagebox.showinfo("Target Tercapai!", "Selamat! Anda sudah mencapai target air minum harian.")

    def update_drink_info(self):
        self.water_info_label.configure(text=f"Sudah minum {self.drink_count} / {self.max_drinks} gelas hari ini.", font=ctk.CTkFont(family=FUN_FONT, size=14, weight="bold")) 
        
    def reset_water_tracker(self):
        if not messagebox.askyesno("Konfirmasi Reset", "Apakah Anda yakin ingin mereset hitungan air minum hari ini?"):
            return
            
        self.drink_count = 0
        self.is_glass_marked = [False] * self.max_drinks
        
        for label in self.glass_labels:
            label.configure(image=self.glass_default_img, text_color="#777")
            
        self.update_drink_info()
        db_manager.log_data_harian(self.id_pengguna, self.today_date_str, asupan_air=0)
        
        messagebox.showinfo("Reset Sukses", "Hitungan air minum telah direset!")

    def select_mood(self, mood, is_initial=False):
        moods = ["Angry", "Sad", "Happy", "Worried", "Bored"]
        for m in moods:
            btn_frame = getattr(self, f"mood_btn_{m}")
            btn_frame.configure(border_width=0, fg_color="transparent")
            
        selected_btn_frame = getattr(self, f"mood_btn_{mood}")
        selected_btn_frame.configure(border_color=PINK_DARK, border_width=3) 

        quotes = MOOD_QUOTES.get(mood, ["Tidak ada quote untuk mood ini."])
        quote = random.choice(quotes)
        
        if self.quote_label: 
            self.quote_label.configure(text=quote, text_color=PINK_DARK, font=ctk.CTkFont(family=FUN_FONT, size=14, slant="italic"))
            self.quote_label.update_idletasks() 
            
        if not is_initial:
            db_manager.log_data_harian(self.id_pengguna, self.today_date_str, mood=mood)

    def open_edit_period_dialog(self):
        """Mencatat tanggal mulai haid baru ke DB."""
        dialog = CTkInputDialog(text="Masukkan Tanggal Mulai Haid Terakhir Baru (YYYY-MM-DD):", title="Log Data Periode Baru")
        new_date_str = dialog.get_input()
        
        if new_date_str:
            try:
                new_date_obj = datetime.strptime(new_date_str, "%Y-%m-%d").date()
                
                success = db_manager.catat_log_haid_baru(
                    id_pengguna=self.id_pengguna,
                    tanggal_mulai_str=new_date_str,
                    lama_periode=self.user_data.get("lama_periode", 5) 
                )
                
                if success:
                    # Update state di RAM (controller)
                    self.controller.user_data["tanggal_haid_terakhir"] = datetime.combine(new_date_obj, datetime.min.time())
                    self.controller.show_page("HomePage") 
                    messagebox.showinfo("Sukses", f"Tanggal mulai haid baru di-log: {new_date_str}. Data telah diperbarui.")
                else:
                     messagebox.showerror("Error", "Gagal menyimpan data ke database.")
            
            except ValueError:
                messagebox.showerror("Error", "Input harus berupa format tanggal yang valid (YYYY-MM-DD).")
                
# ========================================================
# KELAS SETTINGS UTAMA
# ========================================================
class MainSettingsFrame(ctk.CTkFrame):
    def __init__(self, master, controller): 
        super().__init__(master, fg_color=CARD_BG)
        self.controller = controller
        
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        create_settings_header(self, title="Pengaturan", controller=controller, show_back_button=False)

        self.content_frame = ctk.CTkScrollableFrame(self, fg_color=CARD_BG, corner_radius=0)
        self.content_frame.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        self.content_frame.grid_columnconfigure(0, weight=1)

        self.create_settings_button(self.content_frame, "👤 Profil Pengguna", lambda: self.controller.show_page("ProfileSettingsFrame"), padx_value=30)
        self.create_settings_button(self.content_frame, "📱 Tentang Aplikasi", lambda: self.controller.show_page("AboutAppFrame"), padx_value=30)
        self.create_exit_button(self.content_frame, self.master.destroy)
        
    def create_settings_button(self, parent_frame, text, command, padx_value=60):
        btn = ctk.CTkButton(parent_frame, text=text, command=command, fg_color=PINK_MEDIUM, hover_color=PINK_DARK, text_color=CARD_BG, height=70, corner_radius=15, font=ctk.CTkFont(family=FUN_FONT, size=20, weight="bold"), anchor="w")
        arrow_label = ctk.CTkLabel(btn, text=">", text_color=CARD_BG, font=ctk.CTkFont(family=FUN_FONT, size=24, weight="bold"))
        arrow_label.place(relx=0.95, rely=0.5, anchor="center")
        btn.pack(fill="x", padx=padx_value, pady=20) 

    def create_exit_button(self, parent_frame, command):
        ctk.CTkButton(parent_frame, text="Keluar", command=command, fg_color=PINK_DARK, hover_color="red", text_color=CARD_BG, height=60, corner_radius=10, font=ctk.CTkFont(family=FUN_FONT, size=18, weight="bold")).pack(fill="x", padx=30, pady=50) 
        
# ========================================================
# KELAS EDIT PROFIL PENGGUNA
# ========================================================
class ProfileSettingsFrame(ctk.CTkFrame):
    def __init__(self, master, controller): 
        super().__init__(master, fg_color=CARD_BG)
        self.controller = controller
        self.id_pengguna = self.controller.user_data.get("id_pengguna")
        
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        current_image_path = self.controller.user_data.get('profile_image_path', 'dino_intip.png')
        self.profile_pic_img = load_app_image(current_image_path, 120, 150)

        create_settings_header(self, title="Informasi Profil", controller=controller, show_back_button=True)
        
        content = ctk.CTkFrame(self, fg_color=CARD_BG)
        content.grid(row=1, column=0, sticky="nsew", padx=30, pady=30)
        content.grid_columnconfigure(0, weight=1)
        
        self.image_label = ctk.CTkLabel(content, text="", image=self.profile_pic_img)
        self.image_label.pack(pady=(20, 10))
        
        ctk.CTkButton(content, text="Ganti Foto Profil", command=self.change_profile_picture,
                      fg_color=PINK_MEDIUM, hover_color=PINK_DARK, font=ctk.CTkFont(family=FUN_FONT, size=14)).pack(pady=(0, 20))
        
        self.username_var = StringVar(value=self.controller.user_data.get("username", "Pengguna"))
        self.password_var = StringVar(value="") 
        self.lama_periode_var = StringVar(value=str(self.controller.user_data.get("lama_periode", 5)))
        self.lama_siklus_var = StringVar(value=str(self.controller.user_data.get("lama_siklus", 28)))
        email_var = StringVar(value=self.controller.user_data.get("email", "user@example.com"))

        self.create_input_section(content, "Username", self.username_var)
        self.create_input_section(content, "Password Baru *Kosongkan jika tidak diubah", self.password_var, show_char="*") 
        self.create_input_section(content, "Lama Periode Default (Hari)", self.lama_periode_var)
        self.create_input_section(content, "Lama Siklus Default (Hari)", self.lama_siklus_var)
        self.create_input_section(content, "Email", email_var, readonly=True)
        
        ctk.CTkButton(content, text="Simpan Perubahan", command=self.save_profile_changes,
                      fg_color=PINK_DARK, hover_color=ACCENT_PINK, font=ctk.CTkFont(family=FUN_FONT, size=18, weight="bold"),
                      height=50).pack(fill="x", pady=40)
        
    def create_input_section(self, parent, title, var, show_char="", readonly=False):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", pady=(10, 5))
        frame.grid_columnconfigure(0, weight=0)
        frame.grid_columnconfigure(1, weight=1)
        
        ctk.CTkLabel(frame, text=title, font=ctk.CTkFont(family=FUN_FONT, size=16, weight="bold"), text_color=PINK_DARK, anchor="w").grid(row=0, column=0, padx=(0, 20), sticky="w")
        
        entry = ctk.CTkEntry(frame, textvariable=var, font=ctk.CTkFont(family=FUN_FONT, size=16), justify="left", height=40, show=show_char, fg_color=CARD_BG, border_color=PINK_MEDIUM, border_width=2)
        entry.grid(row=0, column=1, sticky="ew")
        
        if readonly:
            entry.configure(state=tk.DISABLED, text_color="#777")

    def save_profile_changes(self):
        """Menyimpan perubahan profil ke DB."""
        new_username = self.username_var.get().strip()
        new_password = self.password_var.get()
        new_lama_periode = self.lama_periode_var.get().strip()
        new_lama_siklus = self.lama_siklus_var.get().strip()
        
        try:
            lama_periode_int = int(new_lama_periode)
            lama_siklus_int = int(new_lama_siklus)
        except ValueError:
            messagebox.showerror("Error", "Lama Periode dan Lama Siklus harus berupa angka.")
            return

        if not new_username or (new_password and len(new_password) < 6):
            messagebox.showerror("Error", "Username tidak boleh kosong dan Password minimal 6 karakter (jika diubah).")
            return
        
        success = db_manager.update_profil_pengguna(
            id_pengguna=self.id_pengguna,
            new_username=new_username,
            new_password=new_password,
            lama_periode=lama_periode_int,
            lama_siklus=lama_siklus_int,
            profile_path=self.controller.profile_image_path
        )
        
        if success:
            self.controller.user_data["username"] = new_username
            self.controller.user_data["lama_periode"] = lama_periode_int
            self.controller.user_data["lama_siklus"] = lama_siklus_int
            
            messagebox.showinfo("Sukses", "Data profil berhasil disimpan!")
            self.controller.show_page("HomePage") 
            self.controller.show_page("MainSettingsFrame") 
        else:
            messagebox.showerror("Error", "Gagal menyimpan data ke database. Mungkin Username sudah digunakan.")

    def change_profile_picture(self):
        file_path = filedialog.askopenfilename(
            title="Pilih Foto Profil",
            filetypes=(("Image files", "*.png *.jpg *.jpeg"), ("All files", "*.*"))
        )
        
        if file_path:
            try:
                new_image_pil = Image.open(file_path)
                self.new_profile_photo_ref = ctk.CTkImage(light_image=new_image_pil, size=(120, 150)) 
                self.image_label.configure(image=self.new_profile_photo_ref)
                
                self.controller.profile_image_path = file_path 
                
                messagebox.showinfo("Sukses", "Foto profil berhasil diubah! Simpan perubahan untuk menyimpan permanen.")

            except Exception as e:
                messagebox.showerror("Error", f"Gagal memuat gambar: {e}. Pastikan file valid.")

# ========================================================
# KELAS TENTANG APLIKASI
# ========================================================
class AboutAppFrame(ctk.CTkFrame):
    def __init__(self, master, controller):
        super().__init__(master, fg_color=CARD_BG)
        self.controller = controller
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        create_settings_header(self, title="Tentang Aplikasi", controller=controller, show_back_button=True)
        
        self.grid_frame_about = ctk.CTkFrame(self, fg_color="transparent") 
        self.grid_frame_about.grid(row=1, column=0, sticky="nsew")
        self.grid_frame_about.grid_columnconfigure(0, weight=1)
        self.grid_frame_about.grid_rowconfigure(0, weight=1)

        content = ctk.CTkScrollableFrame(self.grid_frame_about, fg_color=CARD_BG, label_text="Informasi Penting", 
                                                label_fg_color=PINK_DARK, label_text_color=CARD_BG, 
                                                label_font=ctk.CTkFont(family=FUN_FONT, size=20, weight="bold"))
        content.grid(row=0, column=0, sticky="nsew", padx=30, pady=30) 
        content.grid_columnconfigure(0, weight=1)

        self.create_info_section(content, "✨ Penjelasan Singkat Aplikasi", 
                                    "Aplikasi ini adalah pendamping siklus menstruasi Anda, membantu melacak siklus, mood, pengingat minum, dan mendukung self-care.")
        
        self.create_info_section(content, "📄 Syarat Pengguna", 
                                    "Dengan menggunakan aplikasi ini, Anda setuju pada ketentuan penggunaan dan privasi data. Detail lengkap tersedia di situs web kami.")
        
        self.create_info_section(content, "🔒 Kebijakan Privasi", 
                                    "Data Anda adalah milik Anda. Kami berkomitmen untuk melindungi informasi pribadi Anda dan tidak akan membagikannya tanpa izin.")
        
    def create_info_section(self, parent, title, text):
        ctk.CTkLabel(parent, text=title, font=ctk.CTkFont(family=FUN_FONT, size=22, weight="bold"), text_color=PINK_DARK, anchor="w").pack(fill="x", pady=(15, 5)) 
        ctk.CTkLabel(parent, text=text, font=ctk.CTkFont(family=FUN_FONT, size=16), justify="left", wraplength=700).pack(fill="x", padx=10) 

# ========================================================
# KELAS CalendarPage
# ========================================================
class CalendarPage(ctk.CTkFrame):
    def __init__(self, master, controller): 
        super().__init__(master, fg_color=PINK_BG_CALENDAR)
        self.controller = controller
        self.id_pengguna = self.controller.user_data.get("id_pengguna") 
        self.current_date = date.today()
        self.today = date.today()
        self.selected_dates = [] 
        self.main_frame = ctk.CTkFrame(self, fg_color=PINK_BG_CALENDAR)
        self.main_frame.pack(fill="both", expand=True)
        
        self.load_period_history() 

        self.create_header()
        self.create_day_labels()
        self.create_calendar_container() 

    def load_period_history(self):
        """Memuat riwayat haid (tanggal mulai) dari DB."""
        if self.id_pengguna:
            self.selected_dates = db_manager.ambil_semua_riwayat_siklus(self.id_pengguna)
        else:
            self.selected_dates = []

    def create_header(self):
        header_frame = ctk.CTkFrame(self.main_frame, fg_color=PINK_BG_CALENDAR, height=100)
        header_frame.pack(fill="x", padx=30, pady=(40, 10))
        month_nav_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        month_nav_frame.pack(fill="x", pady=10) 
        prev_month_btn = ctk.CTkButton(month_nav_frame, text="<", width=40, height=40, fg_color="transparent", text_color=PINK_TEXT_CALENDAR, hover_color=LIGHT_BG, font=ctk.CTkFont(size=28), command=lambda: self.change_month(-1))
        prev_month_btn.pack(side="left", padx=10)
        self.month_label = ctk.CTkLabel(month_nav_frame, text="", font=ctk.CTkFont(size=36, weight="bold"), text_color=PINK_TEXT_CALENDAR)
        self.month_label.pack(side="left", fill="x", expand=True)
        next_month_btn = ctk.CTkButton(month_nav_frame, text=">", width=40, height=40, fg_color="transparent", text_color=PINK_TEXT_CALENDAR, hover_color=LIGHT_BG, font=ctk.CTkFont(size=28), command=lambda: self.change_month(1))
        next_month_btn.pack(side="right", padx=10)

    def create_day_labels(self):
        day_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        day_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        day_frame.pack(fill="x", padx=30, pady=(0, 5))
        for i in range(7):
            day_frame.grid_columnconfigure(i, weight=1)
            label = ctk.CTkLabel(day_frame, text=day_names[i], font=ctk.CTkFont(size=14, weight="bold"), text_color=PRIMARY_TEXT)
            label.grid(row=0, column=i, sticky="ew")

    def create_calendar_container(self):
        self.calendar_container = ctk.CTkFrame(self.main_frame, fg_color=CARD_BG, corner_radius=20)
        self.calendar_container.pack(fill="both", expand=True, padx=30, pady=20)
        self.calendar_container.grid_columnconfigure(0, weight=1)
        self.calendar_container.grid_rowconfigure(0, weight=1)
        self.calendar_grid_frame = ctk.CTkFrame(self.calendar_container, fg_color="transparent")
        self.calendar_grid_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        for i in range(7):
            self.calendar_grid_frame.grid_columnconfigure(i, weight=1)
        for i in range(6):
            self.calendar_grid_frame.grid_rowconfigure(i, weight=1)
            
    def update_calendar_view(self):
        for widget in self.calendar_grid_frame.winfo_children():
            widget.destroy()
        year = self.current_date.year
        month = self.current_date.month
        month_name = calendar.month_name[month].upper()
        self.month_label.configure(text=f'{month_name} {year}')
        cal = calendar.monthcalendar(year, month) 
        row = 0
        for week in cal:
            col = 0
            for day in week:
                if day == 0:
                    btn = ctk.CTkLabel(self.calendar_grid_frame, text="", fg_color="transparent")
                else:
                    date_obj = date(year, month, day)
                    is_selected = date_obj in self.selected_dates
                    is_today = (date_obj == self.today)
                    if is_selected:
                        btn_fg_color = SELECTED_COLOR 
                        btn_text_color = CARD_BG 
                        btn_hover_color = SELECTED_COLOR
                    elif is_today:
                        btn_fg_color = TODAY_COLOR 
                        btn_text_color = CARD_BG
                        btn_hover_color = TODAY_COLOR
                    else:
                        btn_fg_color = "transparent"
                        btn_text_color = PRIMARY_TEXT
                        btn_hover_color = LIGHT_BG
                    btn = ctk.CTkButton(self.calendar_grid_frame, text=str(day), width=40, height=40, corner_radius=40, font=ctk.CTkFont(size=14, weight="bold"), fg_color=btn_fg_color, text_color=btn_text_color, hover_color=btn_hover_color, command=lambda d=date_obj: self.on_date_press(d))
                    btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
                    col += 1
            row += 1

    def change_month(self, direction):
        year = self.current_date.year
        month = self.current_date.month
        new_month = month + direction
        new_year = year
        if new_month > 12:
            new_month = 1
            new_year += 1
        elif new_month < 1:
            new_month = 12
            new_year -= 1
        self.current_date = date(new_year, new_month, 1)
        self.update_calendar_view()

    def on_date_press(self, selected_date):
        if selected_date in self.selected_dates:
            messagebox.showinfo("Riwayat", f"Tanggal {selected_date} adalah Hari Pertama Haid yang tercatat.")
        else:
             messagebox.showinfo("Riwayat", f"Tanggal {selected_date} tidak tercatat sebagai Hari Pertama Haid.")
        self.update_calendar_view() 

# ========================================================
# KELAS LovePage
# ========================================================

class LovePage(ctk.CTkFrame):
    def __init__(self, master, controller): 
        super().__init__(master, fg_color=PINK_BG)
        self.controller = controller
        content_frame = ctk.CTkFrame(self, fg_color="transparent")
        content_frame.pack(expand=True, padx=20, pady=50)
        ctk.CTkLabel(content_frame, text="Pilih Kegiatan ❤", font=ctk.CTkFont(size=36, weight="bold"), text_color=PINK_DARK).pack(pady=40) 
        selfkare = ctk.CTkButton(content_frame, text="✨ Self-Care", font=ctk.CTkFont(size=24, weight="bold"), fg_color=PINK_MEDIUM, hover_color=PINK_DARK, width=350, height=80, corner_radius=15, command=lambda: self.controller.show_page("SelfCareMenuPage"))
        selfkare.pack(pady=30)
        self.btn_soundscapes = ctk.CTkButton(content_frame, text="🎧 Soundscapes", font=ctk.CTkFont(size=24, weight="bold"), fg_color="#4FC3F7", hover_color="#03A9F4", width=350, height=80, corner_radius=15, command=lambda: self.controller.show_page("SoundscapesMenuPage"))
        self.btn_soundscapes.pack(pady=30)
        ctk.CTkLabel(content_frame, text="Rawat Diri, Temukan Ketenangan.", text_color="#777", font=ctk.CTkFont(size=18)).pack(pady=50)


class SelfCareMenuPage(ctk.CTkFrame):
    def __init__(self, master, controller): 
        super().__init__(master, fg_color=PINK_BG)
        self.controller = controller
        ctk.CTkLabel(self, text="Pilih Kegiatan Self-Care", font=ctk.CTkFont(size=30, weight="bold"), text_color=PINK_DARK).pack(pady=40)
        self.btn_yoga = ctk.CTkButton(self, text="🧘‍♀ Yoga Pose", font=ctk.CTkFont(size=24, weight="bold"), fg_color=PINK_MEDIUM, hover_color=PINK_DARK, width=300, height=60, command=lambda: self.controller.show_page("YogaPosePage"))
        self.btn_yoga.pack(pady=20)
        ctk.CTkButton(self, text="← Kembali ke Pilihan Utama", command=lambda: self.controller.show_page("LovePage"), fg_color=PINK_DARK, hover_color=ACCENT_PINK, font=ctk.CTkFont(size=18)).pack(pady=50)


class YogaPosePage(ctk.CTkFrame):
    def __init__(self, master, controller): 
        super().__init__(master, fg_color=PINK_BG)
        self.controller = controller
        self.grid_rowconfigure(1, weight=1) 
        self.grid_columnconfigure(0, weight=1) 
        self.current_ctk_image = None
        self.tk_image_ref = None 

        header_frame = ctk.CTkFrame(self, fg_color=PINK_BG)
        header_frame.grid(row=0, column=0, sticky="ew", pady=(10, 0))
        header_frame.grid_columnconfigure(0, weight=0) 
        header_frame.grid_columnconfigure(1, weight=1) 

        ctk.CTkButton(header_frame, text="← Kembali ke Menu Self-Care", command=lambda: self.controller.show_page("SelfCareMenuPage"), fg_color=PINK_DARK, hover_color=ACCENT_PINK, font=ctk.CTkFont(size=14)).grid(row=0, column=0, padx=15, pady=10, sticky="w")
        self.title_label = ctk.CTkLabel(header_frame, text="Yoga Pose untuk Kenyamanan Saat Haid", font=('Segoe UI', 20, 'bold'), text_color=PRIMARY_TEXT, fg_color=PINK_BG)
        self.title_label.grid(row=0, column=1, pady=10, sticky="w")

        main_content = ctk.CTkFrame(self, fg_color=PINK_BG)
        main_content.grid(row=1, column=0, sticky="nsew", padx=15, pady=15)
        main_content.grid_columnconfigure(0, weight=3, uniform="group1") 
        main_content.grid_columnconfigure(1, weight=7, uniform="group1") 
        main_content.grid_rowconfigure(0, weight=1) 

        self.pose_list_container = ctk.CTkScrollableFrame(main_content, fg_color=LIGHT_BG, label_text="Pilih Pose:", label_font=('Segoe UI', 14, 'bold'), label_text_color=PRIMARY_TEXT)
        self.pose_list_container.grid(row=0, column=0, sticky="nsew", padx=(0, 15), pady=0)
        self.pose_list_container.grid_columnconfigure(0, weight=1)

        self.detail_frame = ctk.CTkFrame(main_content, fg_color=LIGHT_BG, corner_radius=10)
        self.detail_frame.grid(row=0, column=1, sticky="nsew", pady=0)
        self.detail_frame.grid_columnconfigure(0, weight=1)
        self.detail_frame.grid_rowconfigure(0, weight=0) 
        self.detail_frame.grid_rowconfigure(1, weight=0) 
        self.detail_frame.grid_rowconfigure(2, weight=0) 
        self.detail_frame.grid_rowconfigure(3, weight=1) 

        self.pose_name_label = ctk.CTkLabel(self.detail_frame, text="Pilih pose dari daftar di kiri", font=('Segoe UI', 20, 'bold'), text_color=ACCENT_PINK, wraplength=500)
        self.pose_name_label.grid(row=0, column=0, pady=15)
        self.image_canvas = Canvas(self.detail_frame, width=300, height=300, bg=LIGHT_BG, highlightbackground=PINK_BG, highlightthickness=2)
        self.image_canvas.grid(row=1, column=0, pady=10)
        self.benefits_label = ctk.CTkLabel(self.detail_frame, text="Manfaat:", font=('Segoe UI', 14, 'italic'), text_color=PRIMARY_TEXT, wraplength=600, justify=tk.LEFT)
        self.benefits_label.grid(row=2, column=0, pady=10, sticky="w", padx=25)

        instructions_scroll = ctk.CTkScrollableFrame(self.detail_frame, fg_color="transparent", label_text="Cara Melakukan:", label_font=('Segoe UI', 14, 'bold'), label_text_color=PINK_DARK)
        instructions_scroll.grid(row=3, column=0, sticky="nsew", padx=20, pady=(0, 20)) 
        instructions_scroll.grid_columnconfigure(0, weight=1)
        self.instructions_label = ctk.CTkLabel(instructions_scroll, text="", font=('Segoe UI', 12), text_color='#333', wraplength=550, justify=tk.LEFT)
        self.instructions_label.grid(row=0, column=0, sticky="w")
        self.footer_label = ctk.CTkLabel(self, text="Penting: Selalu dengarkan tubuh Anda. Jika rasa sakit bertambah, segera hentikan gerakan.", font=('Segoe UI', 10, 'italic'), text_color='#c2185b', fg_color=PINK_BG, wraplength=850)
        self.footer_label.grid(row=2, column=0, sticky="ew", pady=(0, 10))
        self.create_pose_buttons()
        self.after(100, lambda: self.display_pose_details(0))

    def create_pose_buttons(self):
        for index, pose in enumerate(yoga_poses_data):
            button = ctk.CTkButton(self.pose_list_container, text=pose["name"], command=partial(self.display_pose_details, index), font=('Segoe UI', 14), fg_color=ACCENT_PINK, text_color='white', hover_color=PRIMARY_TEXT, corner_radius=10, height=50, anchor="w")
            button.grid(row=index, column=0, padx=10, pady=8, sticky="ew")

    def display_pose_details(self, index):
        pose = yoga_poses_data[index]
        self.pose_name_label.configure(text=pose["name"])
        
        try:
            full_path = resource_path(os.path.join("assets", pose["image_path"]))
            
            img = Image.open(full_path)
            max_size = 400
            width, height = img.size
            if width > height:
                new_width = max_size
                new_height = int(height * (max_size / width))
            else:
                new_height = max_size
                new_width = int(width * (max_size / height))
            
            img = img.resize((new_width, new_height), Resampling.LANCZOS) 
            self.tk_image_ref = ImageTk.PhotoImage(img) 
            self.image_canvas.delete("all") 
            self.image_canvas.config(width=self.tk_image_ref.width(), height=self.tk_image_ref.height())
            self.image_canvas.create_image(0, 0, anchor=tk.NW, image=self.tk_image_ref)
            
        except FileNotFoundError:
            self.image_canvas.delete("all") 
            self.image_canvas.config(width=300, height=300) 
            self.image_canvas.create_text(150, 150, text="Gambar tidak ditemukan!", fill="red")
            self.tk_image_ref = None
        except Exception as e:
            self.image_canvas.delete("all")
            self.image_canvas.config(width=300, height=300)
            self.image_canvas.create_text(150, 150, text=f"Error: {e}", fill="red")
            self.tk_image_ref = None


        self.benefits_label.configure(text=f"Manfaat:\n{pose['benefits']}")
        
        instructions_text = "\n\n".join([f"{i+1}. {instr}" for i, instr in enumerate(pose["instructions"])])
        self.instructions_label.configure(text=instructions_text)


class SoundscapesMenuPage(ctk.CTkFrame):
    
    RAIN_IMAGE_PATH = "assets/Hujan.png" 
    FOREST_IMAGE_PATH = "assets/Hutan.png" 
    RAIN_AUDIO_PATH = "assets/Hujan.mp3" 
    FOREST_AUDIO_PATH = "assets/Hutan.mp3"

    def __init__(self, master, controller):
        super().__init__(master, fg_color=SOUNDSCAPE_BG)
        self.controller = controller
        
        if pygame:
            try:
                if not pygame.mixer.get_init():
                    pygame.mixer.init()
            except pygame.error as e:
                print(f"Error menginisialisasi Pygame Mixer: {e}")
                
        self.current_page_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.current_page_frame.pack(fill="both", expand=True)

        self.current_audio_path = None
        self.is_playing = False
        self.play_pause_button = None
        
        self.show_main_page()

    def show_main_page(self):
        if pygame and pygame.mixer.get_init():
            pygame.mixer.music.stop()
            self.is_playing = False
            
        for widget in self.current_page_frame.winfo_children():
            widget.destroy()
            
        main_frame = ctk.CTkFrame(self.current_page_frame, fg_color=LIGHT_BG, corner_radius=15)
        main_frame.pack(fill="both", expand=True, padx=40, pady=60)
        
        ctk.CTkLabel(main_frame, text="", height=20, fg_color="transparent").pack(pady=(20, 0))

        ctk.CTkLabel(main_frame, text="Choose your calm music 🌿", font=ctk.CTkFont(size=24, weight="bold"), text_color=DARK_THEME_COLOR).pack(pady=20)
        
        ctk.CTkButton(main_frame, text="🌧 Sound of Rain 🌧", width=300, height=50, font=ctk.CTkFont(size=18, weight="bold"), fg_color=DARK_THEME_COLOR, hover_color=ACCENT_PINK, command=lambda: self.show_music_player("Rain", self.RAIN_IMAGE_PATH, self.RAIN_AUDIO_PATH)).pack(pady=15)
        
        ctk.CTkButton(main_frame, text="🌳 Morning Athmosphere 🐦", width=300, height=50, font=ctk.CTkFont(size=18, weight="bold"), fg_color=DARK_THEME_COLOR, hover_color=ACCENT_PINK, command=lambda: self.show_music_player("Forest", self.FOREST_IMAGE_PATH, self.FOREST_AUDIO_PATH)).pack(pady=15)
        
        ctk.CTkButton(main_frame, text="← Kembali ke Menu Love", width=200, height=30, fg_color=PINK_MEDIUM, hover_color=ACCENT_PINK, command=lambda: self.controller.show_page("LovePage")).pack(pady=30)
        
    def show_music_player(self, theme_name, image_path, audio_path):
        if not pygame:
            messagebox.showerror("Error", "Pygame library not found. Soundscapes disabled.")
            return

        for widget in self.current_page_frame.winfo_children():
            widget.destroy()
            
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()
        self.current_audio_path = audio_path

        player_frame = ctk.CTkFrame(self.current_page_frame, fg_color="transparent")
        player_frame.pack(fill="both", expand=True)

        self.after_idle(lambda: self._place_background_and_controls(player_frame, theme_name, image_path))
        
        self.is_playing = False
        self.control_music(theme_name)


    def _place_background_and_controls(self, player_frame, theme_name, image_path):
        try:
            window_width = self.winfo_width()
            window_height = self.winfo_height()
            
            full_path = resource_path(image_path)

            img = Image.open(full_path)
            img = img.resize((window_width, window_height), Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)

            bg_label = ctk.CTkLabel(player_frame, text="", image=photo)
            bg_label.image = photo 
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        except FileNotFoundError:
             bg_label = ctk.CTkLabel(player_frame, text=f"ERROR: Gambar '{image_path}' tidak ditemukan.", fg_color=PINK_DARK, text_color=CARD_BG)
             bg_label.place(relx=0.5, rely=0.5, anchor="center")
        except Exception:
            bg_label = ctk.CTkLabel(player_frame, text="Tunggu sebentar...", fg_color=PINK_DARK, text_color=CARD_BG)
            bg_label.place(relx=0.5, rely=0.5, anchor="center")


        control_frame = ctk.CTkFrame(
            player_frame, 
            fg_color=CARD_BG, 
            width=350, height=180, 
            corner_radius=20
        )
        control_frame.place(relx=0.5, rely=0.75, anchor="center") 

        ctk.CTkLabel(control_frame, text=f"🎶 {theme_name} Soundscape 🎶", font=ctk.CTkFont(size=20, weight="bold"), text_color=ACCENT_PINK).pack(pady=15)
        
        self.play_pause_button = ctk.CTkButton(control_frame, text="▶ Mainkan", width=200, height=45, fg_color=PINK_DARK, hover_color=ACCENT_PINK, command=lambda: self.control_music(theme_name))
        self.play_pause_button.pack(pady=5)
        
        ctk.CTkButton(control_frame, text="⬅ Kembali ke Menu", width=200, height=30, fg_color=PINK_MEDIUM, hover_color=ACCENT_PINK, command=self.show_main_page).pack(pady=10)
    
    def control_music(self, theme):
        if not pygame or not pygame.mixer.get_init():
            return

        if not self.is_playing:
            try:
                full_path = resource_path(self.current_audio_path)
                
                pygame.mixer.music.load(full_path)
                pygame.mixer.music.play(-1)
                self.is_playing = True
                if self.play_pause_button:
                    self.play_pause_button.configure(text="⏸ Jeda")
            except pygame.error as e:
                print(f"Gagal memuat atau memutar audio: {e}")
                
        else:
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.pause()
                self.is_playing = False
                if self.play_pause_button:
                    self.play_pause_button.configure(text="▶ Lanjutkan")
            else:
                pygame.mixer.music.unpause()
                self.is_playing = True
                if self.play_pause_button:
                    self.play_pause_button.configure(text="⏸ Jeda")


class ChatPage(ctk.CTkFrame):
    ANSWERS = {
        "Haid aku telat, wajar nggak?": "Wajar, tapi perlu dilihat seberapa telatnya. Siklus haid normal berkisar antara 21 hingga 35 hari. ",
        "Haid aku sedikit, normal?": "Bisa normal, bisa juga tidak. Normal jika volume darah memang selalu sedikit atau terjadi di awal/akhir siklus.",
        "Darah haid warnanya coklat, kenapa?": "Itu sangat normal! Darah coklat adalah darah haid lama yang membutuhkan waktu lebih lama untuk keluar dari rahim. Warna coklat berarti darah tersebut telah teroksidasi.",
        "Normal nggak kalau ada gumpalan darah?": "Ya, normal, selama ukurannya tidak terlalu besar...",
        "Hari pertama/terakhir darahnya sedikit banget, wajar?": "Wajar banget! Di awal dan akhir siklus, aliran darah memang cenderung lebih sedikit.",
        "Hari pertama haid sakit banget, normal?": "Nyeri haid itu umum, tapi jika sangat mengganggu dan tidak membaik dengan obat biasa, ada kemungkinan dismenore sekunder seperti endometriosis.",
        "Kenapa mood gampang jelek pas mau haid?": "Perubahan hormon estrogen dan progesteron memengaruhi serotonin, sehingga mood bisa naik turun.",
        "Kenapa perut kembung waktu haid?": "Kembung adalah keluhan umum PMS dan haid akibat retensi cairan serta perubahan hormon.",
        "Minum es pas haid boleh nggak?": "Boleh! Itu hanya mitos. Tidak ada bukti ilmiah bahwa minuman dingin memengaruhi siklus haid.",
        "Olahraga pas haid boleh?": "Boleh, bahkan membantu meredakan kram dan memperbaiki mood.",
        "Apa lagi yang ingin Anda tanyakan?": "Silakan pilih kategori atau ketik pertanyaan lain.",
        "Kembali ke Kategori Utama": "Silakan pilih kategori di bawah untuk melanjutkan."
    }

    def __init__(self, master, controller): 
        super().__init__(master, fg_color=PINK_BG)
        self.controller = controller
        self.primary_pink_chat = PINK_BG
        self.secondary_pink_chat = PINK_DARK
        self.light_pink_chat = LIGHT_BG
        self.dark_pink_chat = PRIMARY_TEXT
        
        self.luna_icon_ref = load_app_image("dino_icon.png", 30, 30)
        self.dino_start_image_ref = load_app_image("dino_melet-removebg-preview.png", 300, 330)

        self.content_container = ctk.CTkFrame(self, fg_color="transparent")
        self.content_container.grid(row=0, column=0, sticky="nsew")
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.setup_start_page() 
        
    def setup_start_page(self):
        for w in self.content_container.winfo_children(): w.destroy()
        self.content_container.grid_rowconfigure((0, 4), weight=1) 
        self.content_container.grid_rowconfigure((1, 2, 3), weight=0)
        self.content_container.grid_columnconfigure(0, weight=1)
        
        dino_container = ctk.CTkFrame(self.content_container, fg_color="transparent")
        dino_container.grid(row=1, column=0, pady=(50, 20))
        
        ctk.CTkLabel(dino_container, image=self.dino_start_image_ref, text="").pack()
        
        ctk.CTkLabel(self.content_container, text="Halo! Aku Bot Luna, siap menjawab pertanyaanmu.", font=ctk.CTkFont(size=24, weight="bold"), text_color=self.dark_pink_chat).grid(row=2, column=0, pady=10)
        self.start_button = ctk.CTkButton(self.content_container, text="Start Chat", font=ctk.CTkFont(size=20, weight="bold"), text_color="white", fg_color=self.secondary_pink_chat, hover_color=PINK_DARK, corner_radius=15, height=60, width=300, command=self.show_chat_content)
        self.start_button.grid(row=3, column=0, pady=30, padx=50, sticky="ew")
        
    def setup_chat_content_page(self):
        for w in self.content_container.winfo_children(): w.destroy()
        self.content_container.grid_rowconfigure(0, weight=0) 
        self.content_container.grid_rowconfigure(1, weight=1) 
        self.content_container.grid_columnconfigure(0, weight=1)
        self.setup_top_chat_header(self.content_container)
        main_chat_container = ctk.CTkFrame(self.content_container, fg_color=self.primary_pink_chat)
        main_chat_container.grid(row=1, column=0, sticky="nsew")
        main_chat_container.grid_rowconfigure(0, weight=1)
        main_chat_container.grid_columnconfigure(0, weight=1)
        self.chat_area_canvas = Canvas(main_chat_container, bg=self.primary_pink_chat, highlightthickness=0)
        self.chat_area_canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar = ctk.CTkScrollbar(main_chat_container, command=self.chat_area_canvas.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.chat_area_canvas.config(yscrollcommand=scrollbar.set)
        self.chat_area_frame = ctk.CTkFrame(self.chat_area_canvas, fg_color=self.primary_pink_chat)
        self.canvas_window = self.chat_area_canvas.create_window((0, 0), window=self.chat_area_frame, anchor="nw")
        self.chat_area_frame.bind("<Configure>", lambda e: self.chat_area_canvas.configure(scrollregion=self.chat_area_canvas.bbox("all")))
        self.chat_area_canvas.bind("<Configure>", self._resize_frame_width)

    def setup_top_chat_header(self, parent_frame):
        top_frame = ctk.CTkFrame(parent_frame, fg_color="white", height=70)
        top_frame.grid(row=0, column=0, sticky="ew")
        top_frame.grid_propagate(False)
        top_frame.grid_columnconfigure(1, weight=1)
        luna_container = ctk.CTkFrame(top_frame, fg_color="white")
        luna_container.grid(row=0, column=0, padx=15, pady=10, sticky="w")
        ctk.CTkLabel(luna_container, image=self.luna_icon_ref, text="").pack(side="left")
        text_frame = ctk.CTkFrame(luna_container, fg_color="white")
        text_frame.pack(side="left", padx=10)
        ctk.CTkLabel(text_frame, text="Bot Luna", font=ctk.CTkFont(size=18, weight="bold"), text_color=self.dark_pink_chat).pack(anchor="w")
        ctk.CTkLabel(text_frame, text="Online", font=ctk.CTkFont(size=12), text_color=self.secondary_pink_chat).pack(anchor="w")
        ctk.CTkLabel(top_frame, text="...", font=ctk.CTkFont(size=30)).grid(row=0, column=2, padx=20, sticky="e")
    
    def _resize_frame_width(self, event):
        self.chat_area_canvas.itemconfig(self.canvas_window, width=event.width)

    def _create_chat_bubble(self, parent, text, is_bot=True):
        container = ctk.CTkFrame(parent, fg_color=self.primary_pink_chat)
        container.pack(anchor="w" if is_bot else "e", padx=20, pady=(10, 0), fill="x" if is_bot else "none")
        ctk.CTkLabel(container, text=text, font=ctk.CTkFont(size=14), text_color=self.dark_pink_chat, fg_color=self.light_pink_chat if is_bot else "#FFC0CB", justify="left", wraplength=400, padx=20, pady=15, corner_radius=15).pack(fill="both")
        self.chat_area_canvas.update_idletasks()
        self.chat_area_canvas.yview_moveto(1.0)
    
    def handle_category_click(self, name):
        for w in self.chat_area_frame.winfo_children():
            if isinstance(w, ctk.CTkButton): w.destroy() 
        self._create_chat_bubble(self.chat_area_frame, f"Saya ingin tahu tentang {name}", is_bot=False)
        if name == "Pelacakan Siklus":
            q = ["Haid aku telat, wajar nggak?", "Haid aku sedikit, normal?", "Darah haid warnanya coklat, kenapa?", "Normal nggak kalau ada gumpalan darah?", "Hari pertama/terakhir darahnya sedikit banget, wajar?"]
        elif name == "Keluhan Fisik & PMS":
            q = ["Hari pertama haid sakit banget, normal?", "Kenapa mood gampang jelek pas mau haid?", "Kenapa perut kembung waktu haid?"]
        else:
            q = ["Minum es pas haid boleh nggak?", "Olahraga pas haid boleh?"]
        self._create_chat_bubble(self.chat_area_frame, "Tentu! Silakan pilih pertanyaan berikut:", is_bot=True)
        for question in q:
            btn = ctk.CTkButton(self.chat_area_frame, text=question, fg_color="white", text_color=self.dark_pink_chat, hover_color=self.light_pink_chat, corner_radius=10, command=partial(self.handle_question_click, question))
            btn.pack(anchor="w", padx=40, pady=5)

    def handle_question_click(self, question):
        for w in self.chat_area_frame.winfo_children():
            if isinstance(w, ctk.CTkButton): w.destroy()
        self._create_chat_bubble(self.chat_area_frame, question, is_bot=False)
        self._create_chat_bubble(self.chat_area_frame, self.ANSWERS.get(question), is_bot=True)
        self.show_categories()

    def show_categories(self):
        cats = ["Pelacakan Siklus", "Keluhan Fisik & PMS", "Aktivitas & Kebiasaan Saat Haid"]
        for c in cats:
            btn = ctk.CTkButton(self.chat_area_frame, text=c, fg_color=self.secondary_pink_chat, text_color="white", corner_radius=10, command=partial(self.handle_category_click, c))
            btn.pack(anchor="w", padx=40, pady=10)

    def show_chat(self):
        self.setup_start_page() 
        
    def show_chat_content(self):
        self.setup_chat_content_page()
        self._create_chat_bubble(self.chat_area_frame, "Hi! Welcome to Period Care Assistant 🌸\nSilakan pilih kategori di bawah ini untuk memulai.", is_bot=True)
        self.show_categories()


# ========================================================
# KELAS APLIKASI UTAMA (APP)
# ========================================================
class App(ctk.CTkFrame): 
    def __init__(self, master, user_data=None):
        super().__init__(master)

        self.master.title("Aplikasi Self-Care (HerDay)")
        self.master.geometry("800x600")
        self.master.minsize(600, 500)
        
        self.pack(fill="both", expand=True) 
        
        self.user_data = user_data if user_data is not None else {}
        self.username = self.user_data.get("username", "Pengguna") 
        self.profile_image_path = self.user_data.get("profile_image_path", "dino_intip.png") 
        
        self.grid_rowconfigure(0, weight=1) 
        self.grid_rowconfigure(1, weight=0) 
        self.grid_columnconfigure(0, weight=1) 

        self.content_container = ctk.CTkFrame(self, fg_color="transparent")
        self.content_container.grid(row=0, column=0, sticky="nsew")
        self.content_container.grid_rowconfigure(0, weight=1)
        self.content_container.grid_columnconfigure(0, weight=1)

        self.pages = {}
        
        PageClasses = (
            HomePage, CalendarPage, ChatPage, LovePage, SelfCareMenuPage, YogaPosePage, SoundscapesMenuPage,
            MainSettingsFrame, ProfileSettingsFrame, AboutAppFrame
        )
        
        for F in PageClasses:
            page_name = F.__name__
            frame = F(master=self.content_container, controller=self)
            self.pages[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew") 

        self.create_navbar()

        self.show_page("HomePage") 
        
        self.update() 
        self.after(100, self.update)
        

    def show_page(self, page_name, data=None):
        frame = self.pages.get(page_name)
        
        if frame:
            if page_name == "HomePage":
                old_frame = self.pages.get("HomePage")
                if old_frame: old_frame.destroy() 
                frame = HomePage(master=self.content_container, controller=self)
                self.pages["HomePage"] = frame
                frame.grid(row=0, column=0, sticky="nsew") 
                self.username = self.user_data.get("username", "Pengguna") 

            elif page_name == "ProfileSettingsFrame":
                old_frame = self.pages.get("ProfileSettingsFrame")
                if old_frame: old_frame.destroy()
                frame = ProfileSettingsFrame(master=self.content_container, controller=self)
                self.pages["ProfileSettingsFrame"] = frame
                frame.grid(row=0, column=0, sticky="nsew")

            elif page_name == "ChatPage":
                frame.show_chat() 
            elif page_name == "CalendarPage":
                frame.load_period_history()
                frame.update_calendar_view()
            elif page_name == "SoundscapesMenuPage":
                frame.show_main_page()
                
            if page_name in ["HomePage", "CalendarPage", "LovePage", "ChatPage", "SelfCareMenuPage", "YogaPosePage", "SoundscapesMenuPage"]:
                self.navbar.grid(row=1, column=0, sticky="ew")
                self.set_active_nav_button(page_name)
            else:
                self.navbar.grid_forget()
                
            frame.tkraise()
        else:
            print(f"Error: Halaman '{page_name}' tidak ditemukan.")

    def create_navbar(self):
        self.navbar = ctk.CTkFrame(self, height=80, fg_color="white", corner_radius=0)
        self.navbar.grid_columnconfigure((0, 1, 2, 3), weight=1)

        nav_buttons = {
            "Home": ("HomePage", "🏠"),
            "Calendar": ("CalendarPage", "🗓"), 
            "Love": ("LovePage", "❤"),
            "Chat": ("ChatPage", "💬"), 
        }
        
        self.nav_widgets = {}

        for i, (name, (page, icon)) in enumerate(nav_buttons.items()):
            btn = ctk.CTkButton(
                self.navbar, 
                text=icon, 
                command=lambda p=page: self.show_page(p),
                width=80, 
                height=70, 
                fg_color="transparent",
                hover_color="#FFF0F5",
                text_color="#999", 
                font=ctk.CTkFont(size=24)
            )
            btn.grid(row=0, column=i, padx=5, pady=5)
            self.nav_widgets[page] = btn
            
    def set_active_nav_button(self, current_page):
        is_love_related = current_page in ["LovePage", "SelfCareMenuPage", "YogaPosePage", "SoundscapesMenuPage"]
        is_chat_related = current_page == "ChatPage"
        is_calendar_related = current_page == "CalendarPage"
        is_home_related = current_page == "HomePage"
        
        active_key = None
        if is_love_related: active_key = "LovePage"
        elif is_chat_related: active_key = "ChatPage"
        elif is_calendar_related: active_key = "CalendarPage"
        elif is_home_related: active_key = "HomePage"

        for page, btn in self.nav_widgets.items():
            if page == active_key:
                btn.configure(text_color=PINK_DARK) 
            else:
                btn.configure(text_color="#999") 


def run_app(root_window, user_data):
    """
    Fungsi eksternal yang dipanggil dari loading.py.
    """
    for widget in root_window.winfo_children():
        widget.destroy()
        
    root_window.geometry("800x600")
    root_window.title("Aplikasi Self-Care (HerDay)")
    root_window.minsize(600, 500)
    
    App(root_window, user_data)
    
if __name__ == "__main__":
    app_root = ctk.CTk()
    db_manager.init_db() 
    
    user_data_test = {
        "id_pengguna": 1, 
        "username": "Poppy Test",
        "email": "test@herday.com", 
        "lama_periode": 5, 
        "lama_siklus": 28, 
        "tanggal_haid_terakhir": datetime.now() - timedelta(days=20), 
        "profile_image_path": 'dino_intip.png'
    }
    
    run_app(app_root, user_data_test)
    app_root.mainloop()