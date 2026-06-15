import tkinter as tk
from tkinter import ttk, messagebox
import sympy as sp
import numpy as np

def trapezoidal_rule(f, a, b, n):
    """Menghitung integral dengan metode Trapesium menggunakan 2^n pias."""
    pias = 2**n
    h = (b - a) / pias
    x = np.linspace(a, b, pias + 1)
    y = f(x)
    return h * (0.5 * y[0] + 0.5 * y[-1] + np.sum(y[1:-1]))

def hitung_romberg():
    f_str = entry_fungsi.get()
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        max_iter = int(entry_iter.get())
    except ValueError:
        messagebox.showerror("Error Input", "Batas integral dan iterasi harus berupa angka!")
        return

    x_sym = sp.Symbol('x')
    try:
        expr = sp.sympify(f_str)
        f = sp.lambdify(x_sym, expr, 'numpy')
        f(np.array([a, b]))
    except Exception as e:
        messagebox.showerror("Error Fungsi", f"Fungsi tidak valid atau gunakan variabel 'x'.\nDetail: {e}")
        return
    R = np.zeros((max_iter, max_iter))

    for i in range(max_iter):
        R[i, 0] = trapezoidal_rule(f, a, b, i)
        for j in range(1, i + 1):
            R[i, j] = R[i, j-1] + (R[i, j-1] - R[i-1, j-1]) / (4**j - 1)

    tampilkan_hasil(R, max_iter)

def tampilkan_hasil(R, n):
    txt_output.delete(1.0, tk.END)
    
    txt_output.insert(tk.END, "Tabel Integrasi Romberg:\n")
    txt_output.insert(tk.END, "-"*80 + "\n")
    
    header = "Iterasi | " + " | ".join([f"O(h^{2*(j+1)})" for j in range(n)])
    txt_output.insert(tk.END, header + "\n")
    txt_output.insert(tk.END, "-"*80 + "\n")

    for i in range(n):
        baris = f"   {i}    | "
        for j in range(i + 1):
            baris += f"{R[i, j]:.8f} | "
        txt_output.insert(tk.END, baris + "\n")
    
    txt_output.insert(tk.END, "\nPenjelasan:\n")
    txt_output.insert(tk.END, "Kolom pertama O(h^2) adalah hasil metode Trapesium murni.\n")
    txt_output.insert(tk.END, f"Nilai integral terbaik (paling ujung kanan bawah) = {R[n-1, n-1]:.8f}\n")
    txt_output.insert(tk.END, "Terlihat bahwa akurasi tinggi dicapai lebih cepat pada kolom Romberg dibanding hanya menambah interval Trapesium.")

root = tk.Tk()
root.title("Kalkulator Integrasi Romberg")
root.geometry("700x500")

frame_input = ttk.LabelFrame(root, text="Input Parameter", padding=(10, 10))
frame_input.pack(fill="x", padx=10, pady=10)

ttk.Label(frame_input, text="Fungsi f(x):").grid(row=0, column=0, sticky="w", pady=2)
entry_fungsi = ttk.Entry(frame_input, width=40)
entry_fungsi.insert(0, " ") 
entry_fungsi.grid(row=0, column=1, columnspan=3, pady=2, sticky="w")

ttk.Label(frame_input, text="Batas Bawah (a):").grid(row=1, column=0, sticky="w", pady=2)
entry_a = ttk.Entry(frame_input, width=10)
entry_a.insert(0, " ")
entry_a.grid(row=1, column=1, pady=2, sticky="w")

ttk.Label(frame_input, text="Batas Atas (b):").grid(row=1, column=2, sticky="w", padx=10, pady=2)
entry_b = ttk.Entry(frame_input, width=10)
entry_b.insert(0, " ")
entry_b.grid(row=1, column=3, pady=2, sticky="w")

ttk.Label(frame_input, text="Maks Iterasi (Orde):").grid(row=2, column=0, sticky="w", pady=2)
entry_iter = ttk.Entry(frame_input, width=10)
entry_iter.insert(0, " ")
entry_iter.grid(row=2, column=1, pady=2, sticky="w")

btn_hitung = ttk.Button(frame_input, text="Hitung Integrasi", command=hitung_romberg)
btn_hitung.grid(row=3, column=0, columnspan=4, pady=10)

frame_output = ttk.LabelFrame(root, text="Output Tabel & Analisis", padding=(10, 10))
frame_output.pack(fill="both", expand=True, padx=10, pady=5)

txt_output = tk.Text(frame_output, font=("Courier", 10), wrap="none")
txt_output.pack(fill="both", expand=True)

root.mainloop()
