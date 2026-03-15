import tkinter as tk
from tkinter import messagebox

def tampilkan_fraksi(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="FRAKSI MOL (X)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#16a085").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_nt = create_input("Mol Zat Terlarut (nt):")
    e_np = create_input("Mol Zat Pelarut (np):")

    def hitung():
        try:
            nt = float(e_nt.get())
            np = float(e_np.get())
            xt = nt / (nt + np)
            xp = np / (nt + np)
            label_hasil.config(text=f"Xt = {xt:.4f}")
            label_info.config(text=f"Xp = {xp:.4f} (Total: {xt+xp:.0f})")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG FRAKSI MOL", font=("Helvetica", 11, "bold"), bg="#16a085", 
              fg="white", pady=10, width=25, command=hitung, relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="Xt = 0.0000", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()
    label_info = tk.Label(container, text="Xp = 0.0000", font=("Helvetica", 10), bg="white", fg="#7f8c8d")
    label_info.pack()