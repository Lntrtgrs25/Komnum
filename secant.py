import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import sympy as sp
import sys

def get_true_root(func, x0, x1):
    for _ in range(100):
        f_x0 = func(x0)
        f_x1 = func(x1)
        if f_x1 - f_x0 == 0: return x1
        x_next = x1 - f_x1 * ((x1 - x0) / (f_x1 - f_x0))
        if abs(x_next - x1) < 1e-14:
            return x_next
        x0, x1 = x1, x_next
    return x_next

def secant_method(func, x0, x1, tol=1e-6, max_iter=100):
    akar_sejati = get_true_root(func, x0, x1)
    history = [x0, x1]
    
    print("\n--- Tabel Proses Iterasi ---")
    print(f"{'Iterasi':^9} | {'x':^12} | {'f(x)':^12} | {'E_r (%)':^15}")
    print("-" * 57)
    
    er_0 = abs((x0 - akar_sejati) / akar_sejati) * 100 if akar_sejati != 0 else 0
    er_1 = abs((x1 - akar_sejati) / akar_sejati) * 100 if akar_sejati != 0 else 0
    
    print(f"{0:^9} | {x0:^12.5f} | {func(x0):^12.5f} | {er_0:^15.4f}")
    print(f"{1:^9} | {x1:^12.5f} | {func(x1):^12.5f} | {er_1:^15.4f}")

    for i in range(2, max_iter + 2):
        f_x0 = func(x0)
        f_x1 = func(x1)
        
        if f_x1 - f_x0 == 0:
            print("-" * 57)
            print("Error: Terjadi pembagian dengan nol. Metode gagal.")
            return None, i, history
            
        x_next = x1 - f_x1 * ((x1 - x0) / (f_x1 - f_x0))
        
        er_percent = abs((x_next - akar_sejati) / akar_sejati) * 100 if akar_sejati != 0 else 0
        history.append(x_next)
        
        print(f"{i:^9} | {x_next:^12.5f} | {func(x_next):^12.5f} | {er_percent:^15.4f}")
        
        if abs(x_next - x1) < tol:
            print("-" * 57)
            return x_next, i, history
            
        x0, x1 = x1, x_next
        
    print("-" * 57)
    print("\nPeringatan: Iterasi maksimum tercapai tanpa konvergensi.")
    return x_next, max_iter, history

def main():
    print("======================================================")
    print(" PROGRAM PENCARIAN AKAR PERSAMAAN - ANIMASI SECANT ")
    print("======================================================")
    
    x = sp.Symbol('x')
    eq_str = input("Masukkan persamaan f(x) = 0: ")
    
    try:
        expr = sp.sympify(eq_str)
        f = sp.lambdify(x, expr, "numpy")
    except Exception as e:
        print(f"Error membaca persamaan: {e}. Pastikan format benar.")
        sys.exit()

    try:
        x0 = float(input("Masukkan tebakan awal ke-1 (x0): "))
        x1 = float(input("Masukkan tebakan awal ke-2 (x1): "))
        tol_input = input("Masukkan batas toleransi (Tekan Enter untuk default 1e-6): ")
        tol = float(tol_input) if tol_input.strip() else 1e-6
    except ValueError:
        print("Error: Input harus berupa angka.")
        sys.exit()

    akar, iterasi, history = secant_method(f, x0, x1, tol)

    if akar is not None and len(history) >= 3:
        print("\n======================================================")
        print(f"KESIMPULAN: Akar ditemukan pada x = {akar:.6f}")
        print(f"Diselesaikan dalam {iterasi} iterasi.")
        print("======================================================")
        print("\nMemuat animasi grafik... (Tunggu jendela matplotlib muncul)")

        fig, ax = plt.subplots(figsize=(10, 6))
        
        margin = max(abs(history[1] - history[0]), 2)
        x_min = min(history) - margin
        x_max = max(history) + margin
        x_vals = np.linspace(x_min, x_max, 1000)
        y_vals = f(x_vals)
        
        ax.plot(x_vals, y_vals, label=f'f(x) = {eq_str}', color='blue', linewidth=2)
        ax.axhline(0, color='black', linewidth=1.5)
        ax.axvline(0, color='black', linewidth=1.5)
        
        secant_line, = ax.plot([], [], 'g--', linewidth=1.5, label='Garis Secant')
        point_x0, = ax.plot([], [], 'mo', markersize=6, label='$x_{i-1}$')
        point_x1, = ax.plot([], [], 'co', markersize=6, label='$x_i$')
        point_x_next, = ax.plot([], [], 'ro', markersize=8, label='Akar Baru ($x_{i+1}$)')
        
        text_info = ax.text(0.02, 0.95, '', transform=ax.transAxes, fontsize=12, 
                            verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

        ax.set_title('Animasi Metode Secant', fontsize=14, fontweight='bold')
        ax.set_xlabel('Sumbu X', fontsize=12)
        ax.set_ylabel('Sumbu Y ( f(x) )', fontsize=12)
        ax.grid(True, linestyle='--', alpha=0.6)
        ax.legend(loc='lower right')
        ax.set_xlim(x_min, x_max)
        
        y_hist = [f(hx) for hx in history]
        ax.set_ylim(min(min(y_hist) * 1.5, -5), max(max(y_hist) * 1.5, 5))

        def init():
            secant_line.set_data([], [])
            point_x0.set_data([], [])
            point_x1.set_data([], [])
            point_x_next.set_data([], [])
            text_info.set_text('')
            return secant_line, point_x0, point_x1, point_x_next, text_info

        def update(frame):
            xa = history[frame]
            xb = history[frame+1]
            x_next = history[frame+2]
            
            ya = f(xa)
            yb = f(xb)
            
            secant_line.set_data([xa, x_next], [ya, 0])
            
            point_x0.set_data([xa], [ya])
            point_x1.set_data([xb], [yb])
            point_x_next.set_data([x_next], [0])
            
            text_info.set_text(f"Iterasi {frame+2}\n"
                               f"x0: {xa:.4f}\n"
                               f"x1: {xb:.4f}\n"
                               f"Akar baru: {x_next:.4f}")
            
            return secant_line, point_x0, point_x1, point_x_next, text_info

        num_frames = len(history) - 2
        ani = FuncAnimation(fig, update, frames=num_frames, init_func=init, 
                            blit=True, repeat=False, interval=1500)
        
        plt.show()

    elif len(history) < 3:
        print("\nIterasi terlalu singkat untuk dibuatkan animasi.")

if __name__ == "__main__":
    main()
