import tkinter as tk
from tkinter import ttk

# --- 1. IMPORT SEMUA MODUL KIMIA ---
# Dasar & Stoikiometri
from struktur_atom import tampilkan_struktur
from bilangan_kuantum import tampilkan_kuantum
from mol import tampilkan_mol
from partikel import tampilkan_partikel
from kadar_zat import tampilkan_kadar
from rumus_empiris import tampilkan_rumus
from pembatas import tampilkan_pembatas

# Larutan
from molaritas import tampilkan_molaritas
from pengenceran import tampilkan_pengenceran
from ph import tampilkan_ph
from buffer import tampilkan_buffer
from hidrolisis import tampilkan_hidrolisis
from titrasi import tampilkan_titrasi
from kelarutan import tampilkan_kelarutan

# Sifat Koligatif
from tekanan_uap import tampilkan_uap
from titik_didih import tampilkan_didih
from penurunan_titik_beku import tampilkan_beku
from osmotik import tampilkan_osmotik

# Termokimia, Laju, & Redoks
from entalpi import tampilkan_entalpi
from laju_reaksi import tampilkan_laju
from laju_suhu import tampilkan_laju_suhu
from redoks import tampilkan_redoks
from faraday import tampilkan_faraday
from kesetimbangan import tampilkan_kesetimbangan

# Kimia Modern & Organik
from waktu_paruh import tampilkan_paruh
from organik import tampilkan_organik
from tabel_periodik import tampilkan_tabel

class ChemistrySuperApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Chemistry Calculator")
        self.root.geometry("1150x850")
        self.root.configure(bg="#f4f7f6")

        # --- HEADER ---
        header = tk.Frame(root, bg="#27ae60", height=100)
        header.pack(fill="x")
        tk.Label(header, text="🧪 CHEMISTRY CALCULATOR", font=("Helvetica", 22, "bold"), 
                 fg="white", bg="#27ae60", pady=20).pack()

        # --- CONTAINER UTAMA ---
        main_container = tk.Frame(root, bg="#f4f7f6")
        main_container.pack(fill="both", expand=True)

        # --- SIDEBAR NAVIGASI (Scrollable) ---
        sidebar_canvas = tk.Canvas(main_container, bg="#f4f7f6", width=260, highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_container, orient="vertical", command=sidebar_canvas.yview)
        self.nav_frame = tk.Frame(sidebar_canvas, bg="#f4f7f6")

        self.nav_frame.bind(
            "<Configure>",
            lambda e: sidebar_canvas.configure(scrollregion=sidebar_canvas.bbox("all"))
        )

        sidebar_canvas.create_window((0, 0), window=self.nav_frame, anchor="nw")
        sidebar_canvas.configure(yscrollcommand=scrollbar.set)

        sidebar_canvas.pack(side="left", fill="y", padx=10, pady=10)
        scrollbar.pack(side="left", fill="y")

        # --- CONTENT FRAME ---
        self.content_frame = tk.Frame(main_container, bg="white", relief="flat")
        self.content_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)
        
        self.welcome_label = tk.Label(self.content_frame, 
                                     text="Halo Rayan!\nLaboratorium Kimia Digital siap digunakan.\nPilih materi di samping untuk mulai menghitung.", 
                                     font=("Helvetica", 12), bg="white", fg="#7f8c8d")
        self.welcome_label.place(relx=0.5, rely=0.5, anchor="center")

        # --- GAYA TOMBOL ---
        self.btn_style = {"font": ("Helvetica", 9), "width": 24, "height": 1, "fg": "white", "relief": "flat", "cursor": "hand2"}
        
        self.build_menu()

    def create_category(self, title, color):
        lbl = tk.Label(self.nav_frame, text=title, font=("Helvetica", 10, "bold"), 
                       bg="#f4f7f6", fg=color, pady=10)
        lbl.pack(fill="x")
        frame = tk.Frame(self.nav_frame, bg="#f4f7f6")
        frame.pack(fill="x", padx=10)
        return frame

    def add_btn(self, parent, text, color, cmd):
        btn = tk.Button(parent, text=text, bg=color, **self.btn_style, 
                        command=lambda: cmd(self.content_frame))
        btn.pack(pady=2)

    def build_menu(self):
        # 1. DASAR & STOIKIOMETRI
        cat1 = self.create_category("⚛️ STOIKIOMETRI", "#2c3e50")
        self.add_btn(cat1, "Struktur Atom Dasar", "#2c3e50", tampilkan_struktur)
        self.add_btn(cat1, "Bilangan Kuantum", "#8e44ad", tampilkan_kuantum)
        self.add_btn(cat1, "Konsep Mol", "#27ae60", tampilkan_mol)
        self.add_btn(cat1, "Jumlah Partikel", "#1abc9c", tampilkan_partikel)
        self.add_btn(cat1, "Kadar Zat (%)", "#16a085", tampilkan_kadar)
        self.add_btn(cat1, "RE & RM", "#34495e", tampilkan_rumus)
        self.add_btn(cat1, "Pereaksi Pembatas", "#e67e22", tampilkan_pembatas)

        # 2. LARUTAN
        cat2 = self.create_category("💧 LARUTAN", "#2980b9")
        self.add_btn(cat2, "Molaritas", "#2980b9", tampilkan_molaritas)
        self.add_btn(cat2, "Pengenceran", "#3498db", tampilkan_pengenceran)
        self.add_btn(cat2, "pH Asam Basa", "#e74c3c", tampilkan_ph)
        self.add_btn(cat2, "Larutan Buffer", "#27ae60", tampilkan_buffer)
        self.add_btn(cat2, "Hidrolisis Garam", "#d35400", tampilkan_hidrolisis)
        self.add_btn(cat2, "Titrasi", "#9b59b6", tampilkan_titrasi)
        self.add_btn(cat2, "Kelarutan (KSP)", "#2980b9", tampilkan_kelarutan)

        # 3. SIFAT KOLIGATIF
        cat3 = self.create_category("🧊 SIFAT KOLIGATIF", "#7f8c8d")
        self.add_btn(cat3, "Tekanan Uap", "#3498db", tampilkan_uap)
        self.add_btn(cat3, "Titik Didih", "#e67e22", tampilkan_didih)
        self.add_btn(cat3, "Titik Beku", "#95a5a6", tampilkan_beku)
        self.add_btn(cat3, "Tekanan Osmotik", "#34495e", tampilkan_osmotik)

        # 4. TERMO, LAJU & REDOKS
        cat4 = self.create_category("🔥 REAKSI & ENERGI", "#c0392b")
        self.add_btn(cat4, "Termokimia (Q)", "#c0392b", tampilkan_entalpi)
        self.add_btn(cat4, "Laju Reaksi", "#d35400", tampilkan_laju)
        self.add_btn(cat4, "Laju & Suhu", "#c0392b", tampilkan_laju_suhu)
        self.add_btn(cat4, "Kesetimbangan Kc", "#f39c12", tampilkan_kesetimbangan)
        self.add_btn(cat4, "Potensial Sel (Redoks)", "#e67e22", tampilkan_redoks)
        self.add_btn(cat4, "Hukum Faraday", "#2980b9", tampilkan_faraday)

        # 5. MODERN & ORGANIK
        cat5 = self.create_category("🧬 ORGANIK & MODERN", "#2c3e50")
        self.add_btn(cat5, "Kimia Organik", "#d35400", tampilkan_organik)
        self.add_btn(cat5, "Waktu Paruh", "#7f8c8d", tampilkan_paruh)
        self.add_btn(cat5, "Tabel Periodik", "#2c3e50", tampilkan_tabel)

if __name__ == "__main__":
    root = tk.Tk()
    
    # --- POSISI TENGAH LAYAR ---
    w, h = 1150, 850
    ws = root.winfo_screenwidth()
    hs = root.winfo_screenheight()
    x = (ws/2) - (w/2)
    y = (hs/2) - (h/2)
    root.geometry('%dx%d+%d+%d' % (w, h, x, y))
    
    app = ChemistrySuperApp(root)
    root.mainloop()