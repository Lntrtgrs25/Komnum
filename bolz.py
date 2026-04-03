import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def bolzano_animated():
    print("=== Program Animasi Metode Bolzano (Tanpa Library Tabel) ===")
    
    persamaan = input("Masukkan fungsi f(x) (contoh: x**3 - x - 2): ")
    f = lambda x: eval(persamaan, {"x": x, "np": np})
    
    try:
        a_input = float(input("Masukkan batas bawah (a): "))
        b_input = float(input("Masukkan batas atas (b): "))
        tol = float(input("Masukkan toleransi error: "))
    except ValueError:
        print("Error: Input harus berupa angka.")
        return

    fa, fb = f(a_input), f(b_input)
    if fa * fb >= 0:
        print(f"\n[!] Syarat Bolzano gagal: f({a_input})={fa:.4f} dan f({b_input})={fb:.4f}")
        print("Hasil kali f(a)*f(b) harus negatif (berbeda tanda).")
        return

    history = []
    a, b = a_input, b_input
    iterasi = 0
    
    print("\nMenghitung...")
    print(f"{'Iter':<5} | {'a':<10} | {'b':<10} | {'c (Akar)':<10} | {'f(c)':<10} | {'Error':<10}")
    print("-" * 65)

    while True:
        iterasi += 1
        c = (a + b) / 2
        fc = f(c)
        error = abs(b - a) / 2
        
        history.append({'a': a, 'b': b, 'c': c, 'fc': fc, 'iter': iterasi})
        
        print(f"{iterasi:<5} | {a:<10.6f} | {b:<10.6f} | {c:<10.6f} | {fc:<10.6f} | {error:<10.6f}")

        if abs(fc) < tol or error < tol:
            break
        
        if f(a) * fc < 0:
            b = c
        else:
            a = c

    print("-" * 65)
    print(f"Akar ditemukan: {c:.6f}\n")

    fig, ax = plt.subplots(figsize=(10, 6))
    
    margin = abs(b_input - a_input) * 0.2
    x_plot = np.linspace(a_input - margin, b_input + margin, 500)
    y_plot = [f(val) for val in x_plot]
    
    ax.plot(x_plot, y_plot, 'b-', label=f'f(x) = {persamaan}', alpha=0.7)
    ax.axhline(0, color='black', lw=1)
    
    line_a = ax.axvline(a_input, color='red', linestyle='--', label='Batas biseksi')
    line_b = ax.axvline(b_input, color='red', linestyle='--')
    point_c, = ax.plot([], [], 'go', markersize=8, label='Estimasi Akar (c)')
    
    text_info = ax.text(0.05, 0.95, '', transform=ax.transAxes, verticalalignment='top', 
                        bbox=dict(boxstyle='round', facecolor='white', alpha=0.5))

    ax.set_title("Proses Animasi Metode Bolzano")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.legend(loc='lower right')
    ax.grid(True, linestyle=':', alpha=0.6)

    def update(frame):
        data = history[frame]

        line_a.set_xdata([data['a'], data['a']])
        line_b.set_xdata([data['b'], data['b']])

        point_c.set_data([data['c']], [data['fc']])
        
        text_info.set_text(f"Iterasi: {data['iter']}\nc = {data['c']:.5f}\nf(c) = {data['fc']:.5f}")
        
        return line_a, line_b, point_c, text_info

    ani = FuncAnimation(fig, update, frames=len(history), interval=800, repeat=False)
    
    plt.show()

if __name__ == "__main__":
    bolzano_animated()
