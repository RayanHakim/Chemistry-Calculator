import tkinter as tk
from tkinter import messagebox

def tampilkan_organik(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="IDENTIFIKASI SENYAWA ORGANIK", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#d35400").pack(pady=20)

    # Opsi Gugus Fungsi
    gugus = tk.StringVar(value="alkohol")
    frame_opsi = tk.Frame(container, bg="white")
    frame_opsi.pack(pady=5)
    
    opsi = [
        ("Alkohol/Eter", "alkohol"),
        ("Aldehid/Keton", "aldehid"),
        ("Asam/Ester", "asam")
    ]
    
    for text, val in opsi:
        tk.Radiobutton(frame_opsi, text=text, variable=gugus, value=val, bg="white").pack(side="left", padx=10)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=10)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_n = create_input("Jumlah Atom Karbon (n):")

    def hitung():
        try:
            n = int(e_n.get())
            tipe = gugus.get()
            
            if tipe == "alkohol":
                # CnH2n+2O
                h = 2 * n + 2
                o = 1
                info = "Rumus Umum: CnH2n+2O\nGolongan: Alkohol atau Eter"
            elif tipe == "aldehid":
                # CnH2nO
                h = 2 * n
                o = 1
                info = "Rumus Umum: CnH2nO\nGolongan: Aldehid atau Keton"
            else:
                # CnH2nO2
                h = 2 * n
                o = 2
                info = "Rumus Umum: CnH2nO2\nGolongan: Asam Karboksilat atau Ester"
            
            res_formula = f"C{n}H{h}O{o}"
            label_hasil.config(text=res_formula)
            label_info.config(text=info)
            
        except:
            messagebox.showerror("Error", "Masukkan jumlah atom C dengan angka bulat!")

    tk.Button(container, text="GENERATE RUMUS MOLEKUL", font=("Helvetica", 11, "bold"), 
              bg="#d35400", fg="white", pady=12, width=25, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="Formula", 
                           font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()
    
    label_info = tk.Label(container, text="", font=("Helvetica", 10), bg="white", fg="#7f8c8d")
    label_info.pack(pady=10)