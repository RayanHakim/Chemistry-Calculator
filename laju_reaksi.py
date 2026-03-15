import tkinter as tk
from tkinter import messagebox

def tampilkan_laju(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="LAJU REAKSI (v)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#d35400").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_m1 = create_input("Konsentrasi Awal (M1):")
    e_m2 = create_input("Konsentrasi Akhir (M2):")
    e_t = create_input("Waktu (detik):")

    def hitung():
        try:
            # v = delta M / delta t
            dm = abs(float(e_m2.get()) - float(e_m1.get()))
            dt = float(e_t.get())
            v = dm / dt
            label_hasil.config(text=f"v = {v:.4f} M/s")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG LAJU REAKSI", font=("Helvetica", 11, "bold"), bg="#d35400", 
              fg="white", pady=10, width=25, command=hitung, relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.0000 M/s", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()