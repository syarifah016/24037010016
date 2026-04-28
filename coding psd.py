# ============================================================
# SIMULASI SISTEM CRUISE CONTROL
# Open Loop vs Closed Loop PID
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import TransferFunction, step

# ============================================================
# PARAMETER SISTEM KENDARAAN
# ============================================================
M = 1200      # Massa kendaraan (kg)
r = 60        # Koefisien hambatan (N.s/m)

# ============================================================
# MODEL OPEN LOOP
# G(s) = 1 / (Ms + r)
# ============================================================
num_open = [1]
den_open = [M, r]

system_open = TransferFunction(num_open, den_open)

# ============================================================
# PARAMETER PID
# C(s) = (Kd*s^2 + Kp*s + Ki) / s
# ============================================================
Kp = 500
Ki = 40
Kd = 150

# ============================================================
# CLOSED LOOP TRANSFER FUNCTION
# T(s) = C(s)G(s) / (1 + C(s)G(s))
# ============================================================
# Plant denominator: (Ms + r)
# PID numerator: (Kd*s^2 + Kp*s + Ki)

# Open-loop combined:
# Numerator
num_pid = [Kd, Kp, Ki]

# Denominator hasil perkalian PID*Plant:
den_pid_open = [M, r, 0]

# Closed-loop denominator:
# den + num
den_closed = [
    den_pid_open[0],
    den_pid_open[1] + num_pid[0],
    den_pid_open[2] + num_pid[1],
    num_pid[2]
]

# Closed-loop numerator
num_closed = num_pid

system_closed = TransferFunction(num_closed, den_closed)

# ============================================================
# SIMULASI WAKTU
# ============================================================
t = np.linspace(0, 300, 2000)

# Step response
t1, y1 = step(system_open, T=t)
t2, y2 = step(system_closed, T=t)

# Skalasi target kecepatan (misal 20 m/s)
target_speed = 20
y1 = y1 * target_speed
y2 = y2 * target_speed

# ============================================================
# ERROR
# ============================================================
error_open = target_speed - y1
error_closed = target_speed - y2

# ============================================================
# PLOT TERSTRUKTUR DAN KOMPLEKS
# ============================================================
plt.figure(figsize=(16, 12))

# ------------------------------------------------------------
# Grafik 1: Respon Kecepatan
# ------------------------------------------------------------
plt.subplot(2, 2, 1)
plt.plot(t1, y1, label='Open Loop (Tanpa Kontrol)', linewidth=2)
plt.plot(t2, y2, label='Closed Loop PID', linewidth=2)
plt.axhline(target_speed, linestyle='--', label='Setpoint')
plt.title('Respon Kecepatan Kendaraan')
plt.xlabel('Waktu (detik)')
plt.ylabel('Kecepatan (m/s)')
plt.legend()
plt.grid(True)

# ------------------------------------------------------------
# Grafik 2: Error Sistem
# ------------------------------------------------------------
plt.subplot(2, 2, 2)
plt.plot(t, error_open, label='Error Open Loop', linewidth=2)
plt.plot(t, error_closed, label='Error PID', linewidth=2)
plt.title('Perbandingan Error Terhadap Setpoint')
plt.xlabel('Waktu (detik)')
plt.ylabel('Error (m/s)')
plt.legend()
plt.grid(True)

# ------------------------------------------------------------
# Grafik 3: Zoom Respons Awal
# ------------------------------------------------------------
plt.subplot(2, 2, 3)
plt.plot(t1, y1, label='Open Loop', linewidth=2)
plt.plot(t2, y2, label='PID', linewidth=2)
plt.axhline(target_speed, linestyle='--', label='Setpoint')
plt.xlim(0, 80)
plt.title('Zoom Respons Awal Sistem')
plt.xlabel('Waktu (detik)')
plt.ylabel('Kecepatan (m/s)')
plt.legend()
plt.grid(True)

# ------------------------------------------------------------
# Grafik 4: Selisih Kinerja
# ------------------------------------------------------------
plt.subplot(2, 2, 4)
performance_gap = y2 - y1
plt.plot(t, performance_gap, label='Keunggulan PID terhadap Open Loop', linewidth=2)
plt.title('Selisih Performa Sistem')
plt.xlabel('Waktu (detik)')
plt.ylabel('Δ Kecepatan (m/s)')
plt.legend()
plt.grid(True)

# ============================================================
# FINAL DISPLAY
# ============================================================
plt.suptitle('Analisis Komprehensif Sistem Cruise Control Kendaraan', fontsize=16)
plt.tight_layout()
plt.show()

# ============================================================
# INFORMASI NUMERIK
# ============================================================
print("=== PARAMETER SISTEM ===")
print(f"Massa Kendaraan (M)      = {M} kg")
print(f"Koefisien Hambatan (r)   = {r} N.s/m")

print("\n=== PARAMETER PID ===")
print(f"Kp = {Kp}")
print(f"Ki = {Ki}")
print(f"Kd = {Kd}")

print("\n=== ANALISIS SEDERHANA ===")
print(f"Kecepatan akhir Open Loop : {y1[-1]:.2f} m/s")
print(f"Kecepatan akhir PID       : {y2[-1]:.2f} m/s")
print(f"Error akhir Open Loop     : {error_open[-1]:.2f} m/s")
print(f"Error akhir PID           : {error_closed[-1]:.2f} m/s")