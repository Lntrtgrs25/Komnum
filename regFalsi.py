import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

print("--- Program Metode Regula Falsi dengan Animasi ---")
print("Contoh fungsi valid: x**3 + 3*x + 7  atau  np.sin(x) - 0.5")
print("Catatan: Gunakan 'x' sebagai variabel, dan 'np.' untuk fungsi numpy (misal: np.log, np.exp, np.sin).")

persamaan_str = input("\nMasukkan fungsi f(x): ").strip()

if persamaan_str.lower().startswith("f(x):"):
    persamaan_str = persamaan_str[5:].strip()

x1_input = float(input("Masukkan batas bawah (x1): "))
x2_input = float(input("Masukkan batas atas (x2): "))
tol_input = float(input("Masukkan toleransi (misal 0.001): "))
max_iter_input = int(input("Masukkan maksimum iterasi (misal 20): "))

def f(x_val):

    try:
        x = x_val 
        return eval(persamaan_str)
    except NameError as e:
        print(f"Error: Variabel atau fungsi tidak dikenali dalam persamaan '{persamaan_str}'. Pastikan menggunakan 'x' dan fungsi numpy dengan 'np.'.")
        exit()
    except SyntaxError:
        print(f"Error: Sintaks persamaan '{persamaan_str}' tidak valid.")
        exit()
    except Exception as e:
        print(f"Error saat mengevaluasi fungsi: {e}")
        exit()
 
def hitung_regula_falsi(x1, x2, tol, max_iter):
    """
    Menghitung iterasi Regula Falsi dan menyimpan riwayat untuk animasi.
    """
    history = []
    
    try:
        fx1_awal = f(x1)
        fx2_awal = f(x2)
    except Exception as e:
        print(f"Error saat mengevaluasi batas awal: {e}")
        return []

    if fx1_awal * fx2_awal >= 0:
        print(f"\nError: f({x1})={fx1_awal:.4f} dan f({x2})={fx2_awal:.4f} TIDAK berlawanan tanda.")
        print("Syarat utama Regula Falsi tidak terpenuhi. Program dihentikan.")
        return []

    print(f"\n{'Iter':<5} | {'x1':<10} | {'x2':<10} | {'x3 (Akar)':<12} | {'f(x3)':<12}")
    print("-" * 65)

    for i in range(1, max_iter + 1):
        try:
            fx1 = f(x1)
            fx2 = f(x2)
            
            x3 = x1 - (fx1 * (x2 - x1)) / (fx2 - fx1)
            fx3 = f(x3)
        except ZeroDivisionError:
            print("Error: Pembagian dengan nol pada rumus Regula Falsi (f(x1) == f(x2)).")
            break
        except Exception as e:
            print(f"Error pada iterasi {i}: {e}")
            break

        history.append({
            'iter': i,
            'x1': x1, 'x2': x2, 'x3': x3,
            'fx1': fx1, 'fx2': fx2, 'fx3': fx3
        })

        print(f"{i:<5} | {x1:<10.6f} | {x2:<10.6f} | {x3:<12.6f} | {fx3:<12.6e}")

        if abs(fx3) < tol:
            print(f"\nKonvergen! Akar ditemukan: x = {x3:.6f} (Iterasi ke-{i})")
            break
        
        if i == max_iter:
            print(f"\nMencapai maksimum iterasi ({max_iter}). Akar perkiraan terakhir: x = {x3:.6f}")

        if fx1 * fx3 < 0:
            x2 = x3 
        else:
            x1 = x3
            
    return history

history_data = hitung_regula_falsi(x1_input, x2_input, tol_input, max_iter_input)

if not history_data:
    exit()

fig, ax = plt.subplots(figsize=(12, 7))

margin = abs(x2_input - x1_input) * 0.2
x_plot = np.linspace(min(x1_input, x2_input) - margin, max(x1_input, x2_input) + margin, 500)

try:
    y_plot = [f(val) for val in x_plot]
except Exception as e:
    print(f"Error saat membuat grafik fungsi: {e}")
    exit()

ax.plot(x_plot, y_plot, color='royalblue', linewidth=2.5, label=f'Kurva f(x) = {persamaan_str}')
ax.axhline(0, color='black', linewidth=1.5) # Sumbu X
ax.axvline(0, color='black', linewidth=1) # Sumbu Y
ax.set_title(f"Visualisasi Animasi Regula Falsi", fontsize=14)
ax.set_xlabel("Sumbu X")
ax.set_ylabel("Sumbu Y")
ax.grid(True, linestyle=':', alpha=0.5)

interpol_line, = ax.plot([], [], color='limegreen', linewidth=2, label='Garis Interpolasi')
dots_on_curve, = ax.plot([], [], 'o', color='darkslategray', markersize=6)
dots_on_x, = ax.plot([], [], 'o', color='red', markersize=8, label='Perkiraan Akar (x3)')
proj_lines, = ax.plot([], [], color='red', linestyle='--', linewidth=1)
text_coords = ax.text(0.02, 0.95, '', transform=ax.transAxes, fontsize=10, 
                      bbox=dict(facecolor='white', alpha=0.8, edgecolor='gray'))

ax.legend(loc='lower right')

def init():
    """Mengosongkan elemen sebelum frame dimulai."""
    interpol_line.set_data([], [])
    dots_on_curve.set_data([], [])
    dots_on_x.set_data([], [])
    proj_lines.set_data([], [])
    text_coords.set_text('')
    return interpol_line, dots_on_curve, dots_on_x, proj_lines, text_coords

def update_frame(frame):
    """Fungsi yang dipanggil tiap iterasi untuk memperbarui gambar."""
    data = history_data[frame]
    x1, x2, x3 = data['x1'], data['x2'], data['x3']
    fx1, fx2, fx3 = data['fx1'], data['fx2'], data['fx3']
    
    interpol_line.set_data([x1, x2], [fx1, fx2])
    
    dots_on_curve.set_data([x1, x2, x3], [fx1, fx2, fx3])
    
    dots_on_x.set_data([x3], [0])
    
    px = [x1, x1, None, x2, x2, None, x3, x3] 
    py = [fx1, 0, None, fx2, 0, None, fx3, 0]
    proj_lines.set_data(px, py)

    text_coords.set_text(f"Iterasi: {data['iter']}\nx1: {x1:.5f}\nx2: {x2:.5f}\nx3 (Akar): {x3:.5f}")
    

    current_y_min, current_y_max = ax.get_ylim()
    new_y_min = min(current_y_min, fx3 - margin/4)
    new_y_max = max(current_y_max, fx3 + margin/4)

    return interpol_line, dots_on_curve, dots_on_x, proj_lines, text_coords

ani = FuncAnimation(fig, update_frame, frames=len(history_data), init_func=init, 
                    blit=False, interval=1500, repeat=True)

# plt.tight_layout()
plt.show()