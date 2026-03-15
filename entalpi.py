import tkinter as tk
from tkinter import messagebox

def tampilkan_entalpi(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="TERMOKIMIA (KALORIMETER)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#c0392b").pack(pady=20)
    
    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_m = create_input("Massa Larutan (gram):")
    e_c = create_input("Kalor Jenis (J/g°C):", "4.18")
    e_dt = create_input("Perubahan Suhu (ΔT):")

    def hitung():
        try:
            # Q = m * c * deltaT
            q = float(e_m.get()) * float(e_c.get()) * float(e_dt.get())
            label_hasil.config(text=f"Q = {q:.2f} Joule")
            label_kj.config(text=f"({q/1000:.3f} kJ)")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG KALOR (Q)", font=("Helvetica", 11, "bold"), bg="#c0392b", 
              fg="white", pady=10, width=25, command=hitung, relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.00 Joule", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()
    label_kj = tk.Label(container, text="(0.000 kJ)", font=("Helvetica", 10), bg="white", fg="#7f8c8d")
    label_kj.pack()