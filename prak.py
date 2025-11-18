import tkinter as tk
import sqlite3
from tkinter import messagebox

# KONEKSI DATABASE SQLITE
conn = sqlite3.connect("nilai.db")
cursor = conn.cursor()

# Membuat tabel jika belum ada
cursor.execute("""
CREATE TABLE IF NOT EXISTS nilai_siswa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_siswa TEXT,
    biologi REAL,
    fisika REAL,
    inggris REAL,
    prediksi_fakultas TEXT
)
""")
conn.commit()

# GUI TKINTER
root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("500x650")
root.configure(bg="white")

judul = tk.Label(
    root,
    text="Aplikasi Prediksi Prodi Pilihan",
    font=("ARIAL", 16, "bold"),
    bg="white",
    fg="black"
)
judul.grid(row=0, column=0, columnspan=2, pady=20)

# Entry khusus sesuai instruksi
input_fields = {
    "Nama Siswa": None,
    "Biologi": None,
    "Fisika": None,
    "Bahasa Inggris": None
}

# Membuat label & entry
row_index = 1
for field in input_fields:
    lbl = tk.Label(root, text=field, font=("Times New Roman", 12), bg="white")
    lbl.grid(row=row_index, column=0, padx=30, pady=7, sticky="w")

    ent = tk.Entry(root, width=15, justify="center")
    ent.grid(row=row_index, column=1, pady=7)

    input_fields[field] = ent
    row_index += 1

# FUNGSI PREDIKSI
def hasil_prediksi():
    nama = input_fields["Nama Siswa"].get()
    try:
        bio = float(input_fields["Biologi"].get())
        fis = float(input_fields["Fisika"].get())
        ing = float(input_fields["Bahasa Inggris"].get())
    except:
        messagebox.showerror("Error", "Nilai harus berupa angka!")
        return

    # Menentukan hasil prediksi berdasarkan nilai tertinggi
    if bio >= fis and bio >= ing:
        hasil = "Kedokteran"
    elif fis >= bio and fis >= ing:
        hasil = "Teknik"
    else:
        hasil = "Bahasa"

    # Tampilkan ke label
    label_hasil.config(text=f"Hasil Prediksi: {hasil}", fg="green")

# FUNGSI SIMPAN DATA KE SQLITE
def simpan_data():
    nama = input_fields["Nama Siswa"].get()

    try:
        bio = float(input_fields["Biologi"].get())
        fis = float(input_fields["Fisika"].get())
        ing = float(input_fields["Bahasa Inggris"].get())
    except:
        messagebox.showerror("Error", "Nilai harus berupa angka!")
        return

    # Logika prediksi
    if bio >= fis and bio >= ing:
        hasil = "Kedokteran"
    elif fis >= bio and fis >= ing:
        hasil = "Teknik"
    else:
        hasil = "Bahasa"

    # Simpan ke SQLite
    cursor.execute("""
        INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
        VALUES (?, ?, ?, ?, ?)
    """, (nama, bio, fis, ing, hasil))

    conn.commit()

    messagebox.showinfo("Sukses", "Data berhasil disimpan ke database!")

# TOMBOL PREDIKSI
btn_prediksi = tk.Button(
    root,
    text="Prediksi Prodi",
    font=("Helvetica", 12, "bold"),
    bg="blue",
    fg="white",
    padx=20,
    pady=8,
    command=hasil_prediksi
)
btn_prediksi.grid(row=row_index, column=0, columnspan=2, pady=20)
row_index += 1

# TOMBOL SIMPAN
btn_simpan = tk.Button(
    root,
    text="Submit Nilai ke Database",
    font=("Helvetica", 12, "bold"),
    bg="green",
    fg="white",
    padx=20,
    pady=8,
    command=simpan_data
)
btn_simpan.grid(row=row_index, column=0, columnspan=2, pady=10)
row_index += 1


# LABEL HASIL
label_hasil = tk.Label(
    root,
    text="Hasil Prediksi: -",
    font=("Helvetica", 12),
    bg="white",
    fg="black"
)
label_hasil.grid(row=row_index, column=0, columnspan=2, pady=10)

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

root.mainloop()


import sqlite3

# Koneksi ke database
conn = sqlite3.connect("nilai.db")
cursor = conn.cursor()

# Ambil info struktur tabel
cursor.execute("PRAGMA table_info(nilai_siswa)")
struktur = cursor.fetchall()

print("Struktur Tabel nilai_siswa:")
for kolom in struktur:
    print(kolom)

conn.close()


import sqlite3

conn = sqlite3.connect("nilai.db")
cursor = conn.cursor()

# Query semua data
cursor.execute("SELECT * FROM nilai_siswa")
data = cursor.fetchall()

print("Isi Tabel nilai_siswa:")
for row in data:
    print(row)

conn.close()
