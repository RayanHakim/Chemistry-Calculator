import tkinter as tk
from tkinter import messagebox

def tampilkan_paruh(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="WAKTU PARUH (RADIOAKTIF)", font=("Helvetica", 14, "bold"), bg="white", fg="#7f8c8d").pack(pady=20)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_n0 = create_input("Massa Awal (N0):")
    e_t = create_input("Lama Waktu (t):")
    e_tp = create_input("Waktu Paruh (t1/2):")

    def hitung():
        try:
            # Nt = N0 * (1/2)^(t/tp)
            nt = float(e_n0.get()) * (0.5 ** (float(e_t.get()) / float(e_tp.get())))
            label_hasil.config(text=f"Massa Sisa: {nt:.4f}")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG SISA ZAT", bg="#7f8c8d", fg="white", font=("Helvetica", 10, "bold"),
              command=hitung, relief="flat", pady=10, width=25).pack(pady=20)
    label_hasil = tk.Label(container, text="0.0000", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()