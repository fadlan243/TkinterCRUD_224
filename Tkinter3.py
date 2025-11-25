import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ==================== DATABASE =====================

conn = sqlite3.connect("nilai.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS nilai_db(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT NOT NULL,
    bio REAL NOT NULL,
    fis REAL NOT NULL,
    ing REAL NOT NULL,
    pred TEXT NOT NULL
)
""")
conn.commit()

# ==================== LOGIC =====================

def prediksi_prodi():
    try:
        bio = float(entry_bio.get())
        fis = float(entry_fis.get())
        ing = float(entry_ing.get())

        if bio >= fis and bio >= ing:
            prediksi = "Kedokteran"
        elif fis >= bio and fis >= ing:
            prediksi = "Teknik"
        else:
            prediksi = "Sastra Inggris"

        entry_pred.config(state="normal")
        entry_pred.delete(0, tk.END)
        entry_pred.insert(0, prediksi)
        entry_pred.config(state="readonly")

    except ValueError:
        messagebox.showerror("Error", "Nilai harus berupa angka!")

def clear_input():
    entry_id.config(state="normal")
    entry_id.delete(0, tk.END)
    entry_id.config(state="readonly")

    for e in [entry_nama, entry_bio, entry_fis, entry_ing]:
        e.delete(0, tk.END)

    entry_pred.config(state="normal")
    entry_pred.delete(0, tk.END)
    entry_pred.config(state="readonly")

def submit_data():
    if entry_nama.get() == "" or entry_bio.get() == "" or entry_fis.get() == "" or entry_ing.get() == "":
        messagebox.showwarning("Warning", "Semua data wajib diisi!")
        return

    cursor.execute("""
        INSERT INTO nilai_db (nama, bio, fis, ing, pred)
        VALUES (?, ?, ?, ?, ?)
    """, (entry_nama.get(), entry_bio.get(), entry_fis.get(), entry_ing.get(), entry_pred.get()))

    conn.commit()
    tampil_data()
    clear_input()

def update_data():
    if entry_id.get() == "":
        messagebox.showwarning("Warning", "Pilih data dari tabel!")
        return

    cursor.execute("""
        UPDATE nilai_db SET nama=?, bio=?, fis=?, ing=?, pred=? WHERE id=?
    """, (entry_nama.get(), entry_bio.get(), entry_fis.get(), entry_ing.get(), entry_pred.get(), entry_id.get()))

    conn.commit()
    tampil_data()
    clear_input()

def delete_data():
    if entry_id.get() == "":
        messagebox.showwarning("Warning", "Pilih data dari tabel!")
        return

    cursor.execute("DELETE FROM nilai_db WHERE id=?", (entry_id.get(),))
    conn.commit()
    tampil_data()
    clear_input()

def select_item(event):
    selected = tabel.focus()
    if not selected:
        return
    
    data = tabel.item(selected, "values")

    entry_id.config(state="normal")
    entry_id.delete(0, tk.END)
    entry_id.insert(0, data[0])
    entry_id.config(state="readonly")

    entry_nama.delete(0, tk.END); entry_nama.insert(0, data[1])
    entry_bio.delete(0, tk.END); entry_bio.insert(0, data[2])
    entry_fis.delete(0, tk.END); entry_fis.insert(0, data[3])
    entry_ing.delete(0, tk.END); entry_ing.insert(0, data[4])

    entry_pred.config(state="normal")
    entry_pred.delete(0, tk.END); entry_pred.insert(0, data[5])
    entry_pred.config(state="readonly")

def tampil_data():
    tabel.delete(*tabel.get_children())
    cursor.execute("SELECT * FROM nilai_db ORDER BY id ASC")
    for row in cursor.fetchall():
        tabel.insert("", tk.END, values=row)

# ==================== UI =====================

root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan (Modern)")
root.geometry("950x600")
root.configure(bg="#1E1E1E")

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", background="white", foreground="black", rowheight=28)
style.configure("TButton", padding=10, relief="flat")

frame_form = tk.Frame(root, bg="#1E1E1E")
frame_form.pack(pady=10)

labels = ["ID:", "Nama:", "Biologi:", "Fisika:", "Bahasa Inggris:", "Prediksi:"]
entries = {}

for i, text in enumerate(labels):
    tk.Label(frame_form, text=text, bg="#1E1E1E", fg="white", font=("Arial", 11)).grid(row=i, column=0, padx=10, pady=5, sticky="e")

entry_id = tk.Entry(frame_form, state="readonly", width=25); entry_id.grid(row=0, column=1)
entry_nama = tk.Entry(frame_form, width=25); entry_nama.grid(row=1, column=1)
entry_bio = tk.Entry(frame_form, width=25); entry_bio.grid(row=2, column=1)
entry_fis = tk.Entry(frame_form, width=25); entry_fis.grid(row=3, column=1)
entry_ing = tk.Entry(frame_form, width=25); entry_ing.grid(row=4, column=1)
entry_pred = tk.Entry(frame_form, state="readonly", width=25); entry_pred.grid(row=5, column=1)

frame_btn = tk.Frame(root, bg="#1E1E1E")
frame_btn.pack(pady=10)

buttons = [
    ("Prediksi Prodi", prediksi_prodi),
    ("Submit", submit_data),
    ("Update", update_data),
    ("Delete", delete_data),
    ("Clear", clear_input),
    ("Refresh", tampil_data)
]

for i, (txt, cmd) in enumerate(buttons):
    ttk.Button(frame_btn, text=txt, command=cmd).grid(row=0, column=i, padx=7)

tabel = ttk.Treeview(root, columns=("id","nama","bio","fis","ing","pred"), show="headings")
for col in ("id","nama","bio","fis","ing","pred"):
    tabel.heading(col, text=col.upper())
    tabel.column(col, width=150)

tabel.pack(pady=10, fill="x")
tabel.bind("<ButtonRelease-1>", select_item)

tampil_data()

root.mainloop()
conn.close()
