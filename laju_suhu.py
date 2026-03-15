import tkinter as tk
from tkinter import messagebox

def tampilkan_laju_suhu(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="LAJU REAKSI TERHADAP SUHU", font=("Helvetica", 14, "bold"), bg="white", fg="#c0392b").pack(pady=20)

    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_t1 = create_input("Waktu Awal (t1):")
    e_dt = create_input("Kenaikan Suhu (ΔT):")
    e_n = create_input("Kenaikan Laju (n) kali:", "2")
    e_x = create_input("Setiap Kenaikan (x) °C:", "10")

    def hitung():
        try:
            # t2 = (1/n)^(dT/x) * t1
            pangkat = float(e_dt.get()) / float(e_x.get())
            res = ( (1/float(e_n.get())) ** pangkat ) * float(e_t1.get())
            label_hasil.config(text=f"Waktu Akhir: {res:.2f} s")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG WAKTU AKHIR", bg="#c0392b", fg="white", font=("Helvetica", 10, "bold"),
              command=hitung, relief="flat", pady=10, width=25).pack(pady=20)
    label_hasil = tk.Label(container, text="0.00 s", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()