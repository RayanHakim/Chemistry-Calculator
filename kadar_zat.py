import tkinter as tk
from tkinter import messagebox

def tampilkan_kadar(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="KADAR ZAT DALAM CAMPURAN", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#16a085").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_zat = create_input("Massa Zat Terlarut (gram):")
    e_total = create_input("Massa Total Campuran (gram):")

    def hitung():
        try:
            m_zat = float(e_zat.get())
            m_total = float(e_total.get())
            
            persen = (m_zat / m_total) * 100
            ppm = (m_zat / m_total) * 1e6
            
            label_hasil.config(text=f"{persen:.2f} %")
            label_info.config(text=f"Kadar PPM: {ppm:.0f} ppm")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG KADAR", font=("Helvetica", 11, "bold"), bg="#16a085", 
              fg="white", pady=10, width=25, command=hitung, relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.00 %", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()
    label_info = tk.Label(container, text="0 ppm", font=("Helvetica", 10), bg="white", fg="#7f8c8d")
    label_info.pack()