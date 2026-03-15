import tkinter as tk
from tkinter import messagebox

def tampilkan_struktur(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="STRUKTUR ATOM (P, E, N)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#34495e").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_nama = create_input("Nama/Simbol Unsur:")
    e_massa = create_input("Nomor Massa (A):")
    e_atom = create_input("Nomor Atom (Z):")

    def hitung():
        try:
            A = int(e_massa.get())
            Z = int(e_atom.get())
            unsur = e_nama.get().upper()
            
            if Z > A:
                messagebox.showwarning("Logika Salah", "Nomor Massa (A) harus lebih besar dari Nomor Atom (Z)!")
                return
            
            p = Z
            e = Z
            n = A - Z
            
            res_text = f"Unsur: {unsur}\n\nProton (p) = {p}\nElektron (e) = {e}\nNeutron (n) = {n}"
            label_hasil.config(text=res_text)
            
        except ValueError:
            messagebox.showerror("Error", "Input harus berupa angka bulat (Integer)!")

    tk.Button(container, text="BEDAH ATOM", font=("Helvetica", 11, "bold"), bg="#34495e", 
              fg="white", pady=10, width=20, command=hitung, relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="Masukkan data di atas", 
                           font=("Helvetica", 12), bg="#f8f9fa", fg="#2c3e50", 
                           padx=20, pady=20, width=30, relief="sunken")
    label_hasil.pack()