import tkinter as tk
from tkinter import messagebox

def tampilkan_pembatas(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="PEREAKSI PEMBATAS", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#e67e22").pack(pady=10)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=2)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_mol_a = create_input("Mol Zat A:")
    e_koef_a = create_input("Koefisien A:")
    e_mol_b = create_input("Mol Zat B:")
    e_koef_b = create_input("Koefisien B:")

    def hitung():
        try:
            hasil_a = float(e_mol_a.get()) / float(e_koef_a.get())
            hasil_b = float(e_mol_b.get()) / float(e_koef_b.get())
            
            if hasil_a < hasil_b:
                res = "Zat A adalah Pereaksi Pembatas"
            elif hasil_b < hasil_a:
                res = "Zat B adalah Pereaksi Pembatas"
            else:
                res = "Kedua zat habis bereaksi"
            
            label_hasil.config(text=res)
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="CEK PEREAKSI", font=("Helvetica", 11, "bold"), bg="#e67e22", 
              fg="white", pady=10, width=25, command=hitung, relief="flat").pack(pady=20)
    
    label_hasil = tk.Label(container, text="...", font=("Helvetica", 12, "bold"), bg="white", fg="#c0392b")
    label_hasil.pack()