import tkinter as tk
from tkinter import messagebox

def tampilkan_osmotik(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="TEKANAN OSMOTIK (π)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#34495e").pack(pady=20)
    
    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_m = create_input("Molaritas (M):")
    e_t = create_input("Suhu (Kelvin):")
    e_r = create_input("Konstanta R:", "0.082")

    def hitung():
        try:
            # pi = M * R * T
            res = float(e_m.get()) * float(e_r.get()) * float(e_t.get())
            label_hasil.config(text=f"π = {res:.2f} atm")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG TEKANAN OSMOTIK", font=("Helvetica", 11, "bold"), bg="#34495e", 
              fg="white", pady=10, width=25, command=hitung, relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.00 atm", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()