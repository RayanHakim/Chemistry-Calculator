import tkinter as tk
from tkinter import messagebox

def tampilkan_didih(container):
    # Bersihkan container sebelum mengisi
    for widget in container.winfo_children(): 
        widget.destroy()
    
    container.configure(bg="white")
    
    # Header
    tk.Label(container, text="KENAIKAN TITIK DIDIH (ΔTb)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#e67e22").pack(pady=20)
    
    # Fungsi Helper untuk Input
    def create_input(label_text, default_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if default_val:
            entry.insert(0, default_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    # Input Fields
    e_m = create_input("Molalitas (m):")
    e_kb = create_input("Tetapan Kb Air:", "0.52")

    # Fungsi Hitung
    def hitung():
        try:
            m = float(e_m.get())
            kb = float(e_kb.get())
            delta = m * kb
            titik_akhir = 100 + delta
            label_hasil.config(text=f"Tb = {titik_akhir:.2f} °C")
            label_delta.config(text=f"Kenaikan (ΔTb): {delta:.2f} °C")
        except: 
            messagebox.showerror("Error", "Input tidak valid! Pastikan angka.")

    # TOMBOL SUBMIT 
    btn_hitung = tk.Button(container, text="HITUNG TITIK DIDIH", 
                           font=("Helvetica", 11, "bold"), bg="#e67e22", 
                           fg="white", pady=12, width=25, command=hitung, 
                           relief="flat", cursor="hand2")
    btn_hitung.pack(pady=20)
    
    # Label Hasil
    label_delta = tk.Label(container, text="Kenaikan (ΔTb): 0.00 °C", font=("Helvetica", 10), bg="white", fg="#7f8c8d")
    label_delta.pack()
    
    label_hasil = tk.Label(container, text="100.00 °C", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack(pady=10)