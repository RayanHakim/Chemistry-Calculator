import tkinter as tk
from tkinter import messagebox

def tampilkan_partikel(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="JUMLAH PARTIKEL (Avogadro)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#1abc9c").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_n = create_input("Jumlah Mol (n):")

    def hitung():
        try:
            # L = 6.022e23
            res = float(e_n.get()) * 6.022e23
            label_hasil.config(text=f"{res:.3e} Partikel")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG PARTIKEL", font=("Helvetica", 11, "bold"), bg="#1abc9c", 
              fg="white", pady=10, width=25, command=hitung, relief="flat").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.00e+00", font=("Helvetica", 20, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()