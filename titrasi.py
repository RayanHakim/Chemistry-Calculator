import tkinter as tk
from tkinter import messagebox

def tampilkan_titrasi(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="TITRASI ASAM BASA", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#9b59b6").pack(pady=10)
    
    def create_input(label_text, def_val="1"):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=2)
        tk.Label(frame, text=label_text, font=("Helvetica", 9), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 10), bd=2, relief="groove")
        entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_ma = create_input("Molaritas Asam (Ma):", "")
    e_va = create_input("Volume Asam (Va):", "")
    e_na = create_input("Valensi Asam (na):", "1")
    e_vb = create_input("Volume Basa (Vb):", "")
    e_nb = create_input("Valensi Basa (nb):", "1")

    def hitung():
        try:
            # Mb = (Ma * Va * na) / (Vb * nb)
            res = (float(e_ma.get()) * float(e_va.get()) * float(e_na.get())) / (float(e_vb.get()) * float(e_nb.get()))
            label_hasil.config(text=f"Mb = {res:.4f} M")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG MOLARITAS BASA", font=("Helvetica", 11, "bold"), bg="#9b59b6", 
              fg="white", pady=10, width=25, command=hitung, relief="flat", cursor="hand2").pack(pady=15)
    
    label_hasil = tk.Label(container, text="0.0000 M", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()