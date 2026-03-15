import tkinter as tk
from tkinter import messagebox

def tampilkan_kelarutan(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="KELARUTAN & KSP", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#2980b9").pack(pady=10)

    # Opsi Tipe Garam
    tipe_garam = tk.StringVar(value="1:1")
    frame_tipe = tk.Frame(container, bg="white")
    frame_tipe.pack(pady=5)
    
    # AgCl (s^2), Ag2SO4 (4s^3), Al(OH)3 (27s^4)
    tk.Radiobutton(frame_tipe, text="AB (s²)", variable=tipe_garam, value="1:1", bg="white").grid(row=0, column=0)
    tk.Radiobutton(frame_tipe, text="A2B / AB2 (4s³)", variable=tipe_garam, value="2:1", bg="white").grid(row=0, column=1)
    tk.Radiobutton(frame_tipe, text="A3B / AB3 (27s⁴)", variable=tipe_garam, value="3:1", bg="white").grid(row=0, column=2)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_s = create_input("Kelarutan (s) dalam mol/L:")

    def hitung():
        try:
            s = float(e_s.get())
            tipe = tipe_garam.get()
            
            if tipe == "1:1":
                ksp = s**2
            elif tipe == "2:1":
                ksp = 4 * (s**3)
            else:
                ksp = 27 * (s**4)
            
            label_hasil.config(text=f"KSP = {ksp:.2e}")
            
        except:
            messagebox.showerror("Error", "Input tidak valid! Gunakan format angka (misal: 1e-5)")

    tk.Button(container, text="HITUNG KSP", font=("Helvetica", 11, "bold"), 
              bg="#2980b9", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="KSP = 0.00", 
                           font=("Helvetica", 20, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()
    
    tk.Label(container, text="*Gunakan format 1e-5 untuk 0.00001", 
             font=("Helvetica", 8, "italic"), bg="white", fg="#7f8c8d").pack(pady=10)