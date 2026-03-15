import tkinter as tk
from tkinter import messagebox

def tampilkan_redoks(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="POTENSIAL SEL VOLTA (E° sel)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#e67e22").pack(pady=20)
    
    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_katode = create_input("E° Katode (Reduksi Tinggi):")
    e_anode = create_input("E° Anode (Reduksi Rendah):")

    def hitung():
        try:
            kat = float(e_katode.get())
            ano = float(e_anode.get())
            
            e_sel = kat - ano
            status = "SPONTAN" if e_sel > 0 else "TIDAK SPONTAN"
            warna = "#27ae60" if e_sel > 0 else "#c0392b"
            
            label_hasil.config(text=f"E° sel = {e_sel:.2f} V", fg=warna)
            label_status.config(text=f"Reaksi: {status}", fg=warna)
            
        except:
            messagebox.showerror("Error", "Input harus berupa angka (gunakan titik untuk desimal)!")

    tk.Button(container, text="HITUNG POTENSIAL SEL", font=("Helvetica", 11, "bold"), 
              bg="#e67e22", fg="white", pady=10, width=25, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="E° sel = 0.00 V", 
                           font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()
    
    label_status = tk.Label(container, text="", font=("Helvetica", 12, "bold"), bg="white")
    label_status.pack(pady=10)