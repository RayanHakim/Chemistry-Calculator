import tkinter as tk
from tkinter import messagebox

def tampilkan_faraday(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="HUKUM FARADAY I (ELEKTROLISIS)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#2980b9").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_ar = create_input("Massa Atom (Ar):")
    e_biloks = create_input("Biloks/Valensi:")
    e_i = create_input("Arus (Ampere):")
    e_t = create_input("Waktu (Detik):")

    def hitung():
        try:
            # e = Ar / biloks
            berat_ekivalen = float(e_ar.get()) / float(e_biloks.get())
            # w = (e * i * t) / 96500
            w = (berat_ekivalen * float(e_i.get()) * float(e_t.get())) / 96500
            label_hasil.config(text=f"w = {w:.4f} gram")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG MASSA ENDAPAN", font=("Helvetica", 11, "bold"), bg="#2980b9", 
              fg="white", pady=10, width=25, command=hitung, relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.0000 gram", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()