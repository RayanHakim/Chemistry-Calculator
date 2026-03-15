import tkinter as tk
from tkinter import messagebox

def tampilkan_molaritas(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: MOLARITAS (M)", font=("Helvetica", 14, "bold"), bg="white", fg="#3498db").pack(pady=20)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_mol = create_input("Jumlah Mol (n):")
    e_vol = create_input("Volume (Liter):")

    def hitung():
        try:
            m = float(e_mol.get()) / float(e_vol.get())
            label_hasil.config(text=f"{m:.2f} Molar")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG MOLARITAS", bg="#3498db", fg="white", font=("Helvetica", 10, "bold"),
              command=hitung, relief="flat", pady=10, width=20).pack(pady=20)
    label_hasil = tk.Label(container, text="0.00 M", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()