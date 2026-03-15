import tkinter as tk
from tkinter import messagebox

def tampilkan_uap(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="PENURUNAN TEKANAN UAP (ΔP)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#3498db").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_p0 = create_input("Tekanan Uap Pelarut Murni (P°):")
    e_xt = create_input("Fraksi Mol Terlarut (Xt):")

    def hitung():
        try:
            dp = float(e_p0.get()) * float(e_xt.get())
            p_larutan = float(e_p0.get()) - dp
            label_hasil.config(text=f"ΔP = {dp:.2f} mmHg")
            label_info.config(text=f"Tekanan Larutan (P) = {p_larutan:.2f} mmHg")
        except:
            messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG TEKANAN UAP", font=("Helvetica", 11, "bold"), bg="#3498db", 
              fg="white", pady=10, width=25, command=hitung, relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.00 mmHg", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()
    label_info = tk.Label(container, text="", font=("Helvetica", 10), bg="white", fg="#7f8c8d")
    label_info.pack()