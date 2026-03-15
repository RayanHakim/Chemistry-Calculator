import tkinter as tk
from tkinter import messagebox

def tampilkan_beku(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="PENURUNAN TITIK BEKU (ΔTf)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#7f8c8d").pack(pady=20)
    
    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_m = create_input("Molalitas (m):")
    e_kf = create_input("Tetapan Kf Air:", "1.86")

    def hitung():
        try:
            tf = float(e_m.get()) * float(e_kf.get())
            titik_beku = 0 - tf
            label_hasil.config(text=f"Tf = {titik_beku:.2f} °C")
        except:
            messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG TITIK BEKU", font=("Helvetica", 11, "bold"), bg="#95a5a6", 
              fg="white", pady=10, width=25, command=hitung, relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.00 °C", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()