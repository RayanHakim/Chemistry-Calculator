import tkinter as tk
import math
from tkinter import messagebox

def tampilkan_hidrolisis(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="HIDROLISIS GARAM", font=("Helvetica", 14, "bold"), bg="white", fg="#d35400").pack(pady=15)

    opsi = tk.StringVar(value="asam")
    frame_opsi = tk.Frame(container, bg="white")
    frame_opsi.pack(pady=5)
    tk.Radiobutton(frame_opsi, text="Garam Asam (dari Basa Lemah)", variable=opsi, value="asam", bg="white").grid(row=0, column=0, padx=10)
    tk.Radiobutton(frame_opsi, text="Garam Basa (dari Asam Lemah)", variable=opsi, value="basa", bg="white").grid(row=0, column=1, padx=10)

    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=3)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_k = create_input("Tetapan (Ka/Kb):", "1e-5")
    e_m = create_input("Konsentrasi Garam (M):")
    e_val = create_input("Valensi Garam:", "1")

    def hitung():
        try:
            kw = 1e-14
            k = float(e_k.get())
            m = float(e_m.get()) * float(e_val.get())
            
            # [H+/OH-] = sqrt((Kw/K) * M)
            kons = math.sqrt((kw / k) * m)
            log_val = -math.log10(kons)
            
            ph = log_val if opsi.get() == "asam" else 14 - log_val
            label_hasil.config(text=f"pH Garam = {ph:.2f}")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG pH HIDROLISIS", bg="#d35400", fg="white", font=("Helvetica", 10, "bold"),
              command=hitung, relief="flat", pady=10, width=25).pack(pady=20)
    label_hasil = tk.Label(container, text="pH 0.00", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()