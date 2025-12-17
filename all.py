import customtkinter as ctk
import loading
import fitur

if __name__ == "__main__":
    # 1. Buat Jendela Utama (Satu-satunya di aplikasi)
    root = ctk.CTk()
    
    # Settingan awal (ukuran loading)
    root.geometry("400x600")
    root.title("HerDay")
    
    # 2. Panggil logika loading dan berikan 'root' ini kepadanya
    # Loading akan mengisi root ini dengan splash screen & login
    loading.main(root)
    
    # 3. Jalankan Loop Utama (Hanya ada satu mainloop di seluruh aplikasi)
    root.mainloop()