# db_manager.py
import sqlite3
from datetime import date, datetime, timedelta
from werkzeug.security import generate_password_hash, check_password_hash
import os

DATABASE_NAME = "herday_data.db"
ASSETS_DIR = "assets"

# =================================================================
# --- SEKSI WARNA (WAJIB ADA UNTUK FITUR.PY & LOADING.PY) ---
# =================================================================
PINK_BG = "#FFE0F0" 
CARD_BG = "#FFFFFF" 
PINK_DARK = "#E91E63" 
PINK_MEDIUM = "#F48FB1" 
ACCENT_PINK = '#ad1457'
PRIMARY_TEXT = '#880e4f'
LIGHT_BG = '#fff8fb'

# --- ALIAS UNTUK fitur.py (Mencegah AttributeError _APP) ---
PINK_BG_APP = PINK_BG
CARD_BG_APP = CARD_BG
PINK_DARK_APP = PINK_DARK
PINK_MEDIUM_APP = PINK_MEDIUM
ACCENT_PINK_APP = ACCENT_PINK
PRIMARY_TEXT_APP = PRIMARY_TEXT
LIGHT_BG_APP = LIGHT_BG

# --- ALIAS UNTUK KALENDER (Mencegah AttributeError baris 87) ---
PINK_TEXT_CALENDAR_APP = PINK_DARK 
PINK_BG_CALENDAR_APP = PINK_BG 
TODAY_COLOR_APP = PINK_MEDIUM
SELECTED_COLOR_APP = PINK_DARK 

# Nama variabel standar (untuk loading.py)
WARNA_LATAR = "#F4C2C2"
WARNA_AKSEN = "#A00B32"
WARNA_TEKS = WARNA_AKSEN 
WARNA_TOMBOL = WARNA_LATAR 
PINK_TEXT_CALENDAR = PINK_DARK 
PINK_BG_CALENDAR = PINK_BG 
TODAY_COLOR = PINK_MEDIUM
SELECTED_COLOR = PINK_DARK 

# =================================================================
# --- LOGIKA DATABASE ---
# =================================================================

def get_db_connection():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row 
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Pengguna (
            ID_Pengguna INTEGER PRIMARY KEY AUTOINCREMENT,
            Username TEXT NOT NULL UNIQUE,
            Email TEXT UNIQUE,
            PasswordHash TEXT NOT NULL, 
            TglDaftar DATE NOT NULL,
            LamaPeriodeDefault INTEGER, 
            LamaSiklusDefault INTEGER,
            FotoProfilPath TEXT
        );
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS RiwayatSiklus (
            ID_Siklus INTEGER PRIMARY KEY AUTOINCREMENT,
            ID_Pengguna INTEGER NOT NULL,
            TglMulai DATE NOT NULL,
            LamaPeriode INTEGER NOT NULL,
            PanjangSiklusActual INTEGER, 
            Keterangan TEXT,
            FOREIGN KEY (ID_Pengguna) REFERENCES Pengguna (ID_Pengguna)
        );
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS PelacakanHarian (
            ID_LogHarian INTEGER PRIMARY KEY AUTOINCREMENT,
            ID_Pengguna INTEGER NOT NULL,
            Tanggal DATE NOT NULL,
            Mood TEXT, 
            AsupanAirGelas INTEGER DEFAULT 0, 
            Catatan TEXT, 
            UNIQUE (ID_Pengguna, Tanggal),
            FOREIGN KEY (ID_Pengguna) REFERENCES Pengguna (ID_Pengguna)
        );
    """)
    conn.commit()
    conn.close()

def cek_login_pengguna(username_atau_email, password):
    conn = get_db_connection()
    user_row = conn.execute("SELECT * FROM Pengguna WHERE Username = ? OR Email = ?", 
                            (username_atau_email, username_atau_email)).fetchone()
    conn.close()
    
    if user_row and check_password_hash(user_row['PasswordHash'], password):
        # PERBAIKAN UTAMA: Konversi ke dict agar .get() berfungsi
        user = dict(user_row)
        tgl_haid_terakhir_str = ambil_data_haid_terakhir(user['ID_Pengguna'])
        
        return { 
            "id_pengguna": user['ID_Pengguna'],
            "username": user['Username'], 
            "email": user['Email'],
            "password": password, 
            "lama_periode": user['LamaPeriodeDefault'], 
            "lama_siklus": user['LamaSiklusDefault'], 
            "tanggal_haid_terakhir": datetime.strptime(tgl_haid_terakhir_str, '%Y-%m-%d') if tgl_haid_terakhir_str else datetime.now(),
            "profile_image_path": user.get('FotoProfilPath', 'dino_intip.png')
        } 
    return None

def ambil_data_haid_terakhir(id_pengguna):
    conn = get_db_connection()
    tgl_terakhir = conn.execute("SELECT TglMulai FROM RiwayatSiklus WHERE ID_Pengguna = ? ORDER BY TglMulai DESC LIMIT 1", (id_pengguna,)).fetchone()
    conn.close()
    return tgl_terakhir[0] if tgl_terakhir else None

def ambil_semua_riwayat_siklus(id_pengguna):
    conn = get_db_connection()
    riwayat = conn.execute("SELECT TglMulai FROM RiwayatSiklus WHERE ID_Pengguna = ? ORDER BY TglMulai ASC", (id_pengguna,)).fetchall()
    conn.close()
    return [date.fromisoformat(r['TglMulai']) for r in riwayat]

def ambil_log_harian(id_pengguna, tanggal_str):
    conn = get_db_connection()
    log = conn.execute("SELECT Mood, AsupanAirGelas FROM PelacakanHarian WHERE ID_Pengguna = ? AND Tanggal = ?", 
                       (id_pengguna, tanggal_str)).fetchone()
    conn.close()
    return dict(log) if log else {'Mood': None, 'AsupanAirGelas': 0}

def daftar_pengguna_baru(username, email, password, lama_periode, lama_siklus, tgl_haid_terakhir):
    conn = get_db_connection()
    hashed_pw = generate_password_hash(password)
    tgl_registrasi = date.today().isoformat()
    try:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Pengguna (Username, Email, PasswordHash, TglDaftar, LamaPeriodeDefault, LamaSiklusDefault, FotoProfilPath) 
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (username, email, hashed_pw, tgl_registrasi, lama_periode, lama_siklus, 'dino_intip.png'))
        id_pengguna = cursor.lastrowid
        conn.execute("""
            INSERT INTO RiwayatSiklus (ID_Pengguna, TglMulai, LamaPeriode)
            VALUES (?, ?, ?)
        """, (id_pengguna, tgl_haid_terakhir.strftime('%Y-%m-%d'), lama_periode))
        conn.commit()
        return id_pengguna 
    except:
        return 0 
    finally:
        conn.close()

if __name__ == '__main__':
    init_db()