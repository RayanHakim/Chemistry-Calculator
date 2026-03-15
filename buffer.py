import tkinter as tk
import math
from tkinter import messagebox

def tampilkan_buffer(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="KALKULATOR LARUTAN PENYANGGA (BUFFER)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#27ae60").pack(pady=15)

    # Opsi Jenis Buffer
    jenis = tk.StringVar(value="asam")
    frame_opsi = tk.Frame(container, bg="white")
    frame_opsi.pack(pady=5)
    
    tk.Radiobutton(frame_opsi, text="Buffer Asam", variable=jenis, value="asam", 
                   bg="white", font=("Helvetica", 10)).grid(row=0, column=0, padx=10)
    tk.Radiobutton(frame_opsi, text="Buffer Basa", variable=jenis, value="basa", 
                   bg="white", font=("Helvetica", 10)).grid(row=0, column=1, padx=10)

    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=3)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_k = create_input("Tetapan (Ka/Kb):", "1e-5")
    e_lemah = create_input("Mol Asam/Basa Lemah:")
    e_garam = create_input("Mol Garam (Konjugasi):")

    def hitung():
        try:
            k = float(e_k.get())
            mol_l = float(e_lemah.get())
            mol_g = float(e_garam.get())
            
            if jenis.get() == "asam":
                # [H+] = Ka * (na / ng)
                h_plus = k * (mol_l / mol_g)
                ph = -math.log10(h_plus)
            else:
                # [OH-] = Kb * (nb / ng)
                oh_min = k * (mol_l / mol_g)
                poh = -math.log10(oh_min)
                ph = 14 - poh
            
            label_hasil.config(text=f"pH Buffer = {ph:.2f}")
            
        except ZeroDivisionError:
            messagebox.showerror("Error", "Mol garam tidak boleh nol!")
        except:
            messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG pH BUFFER", font=("Helvetica", 11, "bold"), 
              bg="#27ae60", fg="white", pady=10, width=25, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="pH 0.00", 
                           font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()
    
    tk.Label(container, text="*Gunakan format 1e-5 untuk 0.00001", 
             font=("Helvetica", 8, "italic"), bg="white", fg="#7f8c8d").pack(pady=10)