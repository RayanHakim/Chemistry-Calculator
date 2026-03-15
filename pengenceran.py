import tkinter as tk
from tkinter import messagebox

def tampilkan_pengenceran(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="PENGENCERAN LARUTAN", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#f1c40f").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_m1 = create_input("Molaritas Awal (M1):")
    e_v1 = create_input("Volume Awal (V1):")
    e_m2 = create_input("Molaritas Akhir (M2):")

    def hitung():
        try:
            # V2 = (M1 * V1) / M2
            res = (float(e_m1.get()) * float(e_v1.get())) / float(e_m2.get())
            label_hasil.config(text=f"{res:.2f} mL/L")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG VOLUME AKHIR", font=("Helvetica", 11, "bold"), bg="#f1c40f", 
              fg="white", pady=10, width=20, command=hitung, relief="flat").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.00 V2", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()