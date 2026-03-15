import tkinter as tk
from tkinter import messagebox

def tampilkan_kuantum(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    
    tk.Label(container, text="BILANGAN KUANTUM ELEKTRON", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#8e44ad").pack(pady=20)
    
    tk.Label(container, text="Contoh input: 3d5 atau 2p3", 
             font=("Helvetica", 9, "italic"), bg="white", fg="#7f8c8d").pack()

    frame_input = tk.Frame(container, bg="white")
    frame_input.pack(pady=10)
    
    tk.Label(frame_input, text="Subkulit Terakhir:", bg="white").grid(row=0, column=0)
    e_sub = tk.Entry(frame_input, font=("Helvetica", 11), bd=2, relief="groove", width=10)
    e_sub.grid(row=0, column=1, padx=10)

    def hitung():
        try:
            s_input = e_sub.get().lower() # misal '3d5'
            n = s_input[0] # '3'
            sub = s_input[1] # 'd'
            jml_e = int(s_input[2:]) # '5'

            # Tentukan l
            dict_l = {'s': 0, 'p': 1, 'd': 2, 'f': 3}
            l = dict_l[sub]

            # Cek kapasitas maksimal
            max_e = (2 * l + 1) * 2
            if jml_e > max_e:
                messagebox.showerror("Error", f"Subkulit {sub} maksimal {max_e} elektron!")
                return

            # Tentukan m (Logika sederhana pengisian orbital)
            # Orbital: [-2, -1, 0, 1, 2] untuk d
            posisi = (jml_e - 1) % (2 * l + 1)
            m = posisi - l
            
            # Tentukan s
            s = "+1/2" if jml_e <= (max_e / 2) else "-1/2"

            res_text = f"Hasil Analisis:\n\nn = {n}\nl = {l}\nm = {m}\ns = {s}"
            label_hasil.config(text=res_text)

        except:
            messagebox.showerror("Error", "Format salah! Gunakan format seperti: 3d5")

    tk.Button(container, text="TENTUKAN ALAMAT ELEKTRON", font=("Helvetica", 11, "bold"), 
              bg="#8e44ad", fg="white", pady=10, width=25, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="n, l, m, s", 
                           font=("Helvetica", 12, "bold"), bg="#f3e5f5", fg="#4a148c", 
                           padx=20, pady=20, width=25, relief="ridge")
    label_hasil.pack()