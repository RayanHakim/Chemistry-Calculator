import tkinter as tk
import math
from tkinter import messagebox

def tampilkan_ph(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    # Header
    tk.Label(container, text="KALKULATOR pH (ASAM & BASA)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#e74c3c").pack(pady=10)

    # Pilihan Jenis Larutan
    pilihan = tk.StringVar(value="asam")
    frame_opsi = tk.Frame(container, bg="white")
    frame_opsi.pack(pady=5)
    
    tk.Radiobutton(frame_opsi, text="Asam [H+]", variable=pilihan, value="asam", 
                   bg="white", font=("Helvetica", 10)).grid(row=0, column=0, padx=10)
    tk.Radiobutton(frame_opsi, text="Basa [OH-]", variable=pilihan, value="basa", 
                   bg="white", font=("Helvetica", 10)).grid(row=0, column=1, padx=10)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_molar = create_input("Konsentrasi Molar (M):")

    def hitung():
        try:
            molar = float(e_molar.get())
            if molar <= 0:
                raise ValueError
            
            # Hitung Logaritma
            log_val = -math.log10(molar)
            
            if pilihan.get() == "asam":
                ph = log_val
            else:
                # Untuk basa, log_val adalah pOH
                ph = 14 - log_val
            
            label_hasil.config(text=f"pH {ph:.2f}")
            
            # Deteksi Sifat Berdasarkan Skala pH 0-14
            if ph < 7:
                sifat = "Asam (Acidic)"
                warna = "#e74c3c"
            elif ph > 7:
                sifat = "Basa (Alkaline)"
                warna = "#3498db"
            else:
                sifat = "Netral"
                warna = "#2ecc71"
            
            label_info.config(text=f"Sifat Larutan: {sifat}", fg=warna)
            
        except ValueError:
            messagebox.showerror("Error", "Input harus angka positif lebih dari 0!")
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {e}")

    # Tombol
    tk.Button(container, text="CEK pH", bg="#e74c3c", fg="white", font=("Helvetica", 10, "bold"),
              command=hitung, relief="flat", pady=10, width=20, cursor="hand2").pack(pady=20)
    
    # Hasil
    label_hasil = tk.Label(container, text="pH 0.00", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()
    label_info = tk.Label(container, text="", font=("Helvetica", 10, "bold"), bg="white")
    label_info.pack(pady=5)