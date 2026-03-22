# 🧪 Chemistry Calculator & Digital Laboratory

Solusi komprehensif berbasis Python untuk kalkulasi kimia tingkat lanjut. Aplikasi ini mencakup berbagai modul perhitungan dari dasar stoikiometri hingga kimia organik dan modern, dirancang khusus untuk mempermudah praktikan, pelajar, dan pendidik dalam memvalidasi data eksperimen.

---

## 🚀 Fitur Utama & Modul

Aplikasi ini mengintegrasikan lebih dari 20 modul perhitungan kimia yang terbagi ke dalam kategori berikut:

### ⚛️ Stoikiometri & Dasar
* Perhitungan Struktur Atom & Bilangan Kuantum.
* Konversi Konsep Mol, Jumlah Partikel, dan Kadar Zat.
* Penentuan Rumus Empiris (RE), Rumus Molekul (RM), dan Pereaksi Pembatas.

### 💧 Larutan & Kesetimbangan
* Kalkulasi Molaritas, Pengenceran, dan Titrasi Asam-Basa.
* Perhitungan pH, Larutan Penyangga (Buffer), dan Hidrolisis Garam.
* Analisis Kelarutan & Hasil Kali Kelarutan (KSP).

### 🧊 Sifat Koligatif
* Estimasi Tekanan Uap, Titik Didih, Titik Beku, dan Tekanan Osmotik.

### 🔥 Termokimia & Energetika
* Kalkulasi Entalpi Reaksi, Laju Reaksi, dan Pengaruh Suhu.
* Perhitungan Kesetimbangan Kimia (Kc) dan Potensial Sel Redoks.
* Hukum Faraday untuk Elektrokimia.

### 🧬 Kimia Organik & Modern
* Identifikasi Senyawa Organik, Waktu Paruh Radioaktif, dan Akses Tabel Periodik Digital.

---

## ✨ Fitur Antarmuka (UI/UX)
* **Categorized Sidebar:** Navigasi berbasis kategori yang *scrollable*, memudahkan akses ke puluhan modul tanpa memadati layar.
* **Unified Workspace:** Semua kalkulasi dilakukan di satu area kerja dinamis, menghilangkan kebutuhan untuk membuka banyak jendela.
* **Professional Aesthetic:** Tema warna "Nature Green" dan "Midnight Blue" yang memberikan kesan laboratorium profesional.
* **Smart Centering:** Window aplikasi otomatis mendeteksi resolusi layar pengguna untuk penempatan posisi tengah yang presisi.

---

## 🛠️ Tech Stack
* **Language:** [Python 3.x](https://www.python.org/)
* **GUI Framework:** [Tkinter](https://docs.python.org/3/library/tkinter.html)
* **Design:** Modular Layout with Tkinter Canvas & Scrolled Frame.

---

## 📂 Struktur Repositori
```text
/Chemistry-Calculator
  ├── chemistry_app.py      <-- Main Entry Point
  ├── /modules/             <-- Directory containing all .py calculation logics
  │     ├── struktur_atom.py
  │     ├── molaritas.py
  │     ├── titrasi.py
  │     └── ... (other 20+ modules)
  └── README.md             <-- Documentation
