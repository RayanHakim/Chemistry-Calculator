import tkinter as tk
from tkinter import messagebox

def tampilkan_rumus(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="RUMUS EMPIRIS & MOLEKUL", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#34495e").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_mr_re = create_input("Mr Rumus Empiris:")
    e_mr_asli = create_input("Mr Senyawa Asli (Molekul):")

    def hitung():
        try:
            n = round(float(e_mr_asli.get()) / float(e_mr_re.get()))
            label_hasil.config(text=f"Faktor Pengali (n) = {n}")
            label_info.config(text=f"Rumus Molekul = (Rumus Empiris) x {n}")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="CARI FAKTOR n", font=("Helvetica", 11, "bold"), bg="#34495e", 
              fg="white", pady=10, width=25, command=hitung, relief="flat").pack(pady=20)
    
    label_hasil = tk.Label(container, text="n = ?", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()
    label_info = tk.Label(container, text="", font=("Helvetica", 10), bg="white", fg="#7f8c8d")
    label_info.pack()