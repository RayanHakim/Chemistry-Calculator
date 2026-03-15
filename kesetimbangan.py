import tkinter as tk
from tkinter import messagebox

def tampilkan_kesetimbangan(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="KESETIMBANGAN KIMIA (Kc)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#f39c12").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_prod = create_input("Konsentrasi Produk [P]:")
    e_kprod = create_input("Koefisien Produk:")
    e_reak = create_input("Konsentrasi Reaktan [R]:")
    e_kreak = create_input("Koefisien Reaktan:")

    def hitung():
        try:
            # Kc = [P]^n / [R]^m
            kc = (float(e_prod.get()) ** float(e_kprod.get())) / (float(e_reak.get()) ** float(e_kreak.get()))
            label_hasil.config(text=f"Kc = {kc:.4f}")
        except ZeroDivisionError:
            messagebox.showerror("Error", "Konsentrasi reaktan tidak boleh nol!")
        except:
            messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG Kc", font=("Helvetica", 11, "bold"), bg="#f39c12", 
              fg="white", pady=10, width=20, command=hitung, relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="Kc = 0.0000", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()