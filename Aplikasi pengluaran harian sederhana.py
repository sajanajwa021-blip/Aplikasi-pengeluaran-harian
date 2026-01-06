import tkinter as tk
from tkinter import messagebox

total_pengeluaran = 0

def tambah_pengeluaran():
    global total_pengeluaran
    try:
        keterangan = entry_keterangan.get()
        jumlah = int(entry_jumlah.get())

        if keterangan == "":
            messagebox.showwarning("Peringatan", "Keterangan tidak boleh kosong!")
            return

        total_pengeluaran += jumlah

        listbox.insert(tk.END, f"{keterangan} : Rp {jumlah}")
        label_total.config(text=f"Total Pengeluaran: Rp {total_pengeluaran}")

        entry_keterangan.delete(0, tk.END)
        entry_jumlah.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Jumlah harus berupa angka!")

# Membuat jendela utama
root = tk.Tk()
root.title("Aplikasi Pengeluaran Harian")
root.geometry("400x450")

# Judul
judul = tk.Label(root, text="PENGELUARAN HARIAN", font=("Arial", 16, "bold"))
judul.pack(pady=10)

# Input keterangan
tk.Label(root, text="Keterangan Pengeluaran").pack()
entry_keterangan = tk.Entry(root, width=30)
entry_keterangan.pack(pady=5)

# Input jumlah
tk.Label(root, text="Jumlah (Rp)").pack()
entry_jumlah = tk.Entry(root, width=30)
entry_jumlah.pack(pady=5)

# Tombol tambah
btn_tambah = tk.Button(root, text="Tambah Pengeluaran", command=tambah_pengeluaran)
btn_tambah.pack(pady=10)

# Listbox pengeluaran
listbox = tk.Listbox(root, width=45)
listbox.pack(pady=10)

# Total pengeluaran
label_total = tk.Label(root, text="Total Pengeluaran: Rp 0", font=("Arial", 12, "bold"))
label_total.pack(pady=10)

# Menjalankan aplikasi
root.mainloop()