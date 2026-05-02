# ===================================================
# INPUT
# ===================================================
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# He so ham san xuat Cobb-Douglas
A = 50
alpha = 0.4
beta = 0.6

# Rang buoc ngan sach
p_K = 2
p_L = 3
C0 = 300

def Q(K, L):
    return A * K**alpha * L**beta

def MPK(K, L):
    return A * alpha * K**(alpha - 1) * L**beta

def MPL(K, L):
    return A * beta * K**alpha * L**(beta - 1)

# ===================================================
# PROCESS
# ===================================================
# Giai bai toan Lagrange
# Dieu kien toi uu:
# MPK / p_K = MPL / p_L
# => 20K^(-0.6)L^(0.6)/2 = 30K^(0.4)L^(-0.4)/3
# => L = K
# Ket hop rang buoc: 2K + 3L = 300 => 5K = 300
K_star = 60
L_star = 60

Q_star = Q(K_star, L_star)
mpk_star = MPK(K_star, L_star)
mpl_star = MPL(K_star, L_star)
mrts_star = mpl_star / mpk_star
lam = mpk_star / p_K

# Kiem tra loi suat khong doi theo quy mo
t = 2
q_scaled = Q(t * K_star, t * L_star)
q_theory = t * Q_star
crs_check = np.isclose(q_scaled, q_theory)

# Tao luoi du lieu de ve bieu do
K_vals = np.linspace(1, 140, 300)
L_vals = np.linspace(1, 100, 300)
K_grid, L_grid = np.meshgrid(K_vals, L_vals)
Q_grid = Q(K_grid, L_grid)

# Duong ngan sach: 2K + 3L = 300 => L = (300 - 2K)/3
K_budget = np.linspace(0, 150, 400)
L_budget = (C0 - p_K * K_budget) / p_L
mask = L_budget >= 0
K_budget = K_budget[mask]
L_budget = L_budget[mask]

# Duong dong luong qua diem toi uu
Q_iso = Q_star

# ===================================================
# OUTPUT SO
# ===================================================
print(f"Diem toi uu: K* = {K_star:.2f}, L* = {L_star:.2f}")
print(f"San luong toi da: Q* = {Q_star:.2f}")
print(f"MPK tai diem toi uu = {mpk_star:.4f}")
print(f"MPL tai diem toi uu = {mpl_star:.4f}")
print(f"MRTS = {mrts_star:.4f}")
print(f"Nhan tu Lagrange lambda = {lam:.4f}")
print(f"Q(2K,2L) = {q_scaled:.2f}")
print(f"2Q(K,L) = {q_theory:.2f}")
print(f"CRS check = {crs_check}")

# ===================================================
# VE BIEU DO
# ===================================================
fig = plt.figure(figsize=(15, 6))

# -------- Bieu do 1: Isoquant + duong ngan sach --------
ax1 = fig.add_subplot(1, 2, 1)

contour = ax1.contour(K_grid, L_grid, Q_grid, levels=[1500, 2000, 2500, 3000, 3500],
                      colors=['#9ecae1', '#6baed6', '#4292c6', '#08519c', '#08306b'])
ax1.clabel(contour, inline=True, fontsize=9)

ax1.plot(K_budget, L_budget, color='red', linewidth=2.5, label='Duong ngan sach: 2K + 3L = 300')
ax1.scatter(K_star, L_star, color='black', s=60, zorder=5, label='Diem toi uu (60,60)')
ax1.annotate('(60,60)', (K_star, L_star), textcoords="offset points", xytext=(8,8))

ax1.set_title('Duong dong luong va duong ngan sach')
ax1.set_xlabel('Von K')
ax1.set_ylabel('Lao dong L')
ax1.set_xlim(0, 150)
ax1.set_ylim(0, 110)
ax1.grid(True, alpha=0.3)
ax1.legend()

# -------- Bieu do 2: Mat san luong 3D --------
ax2 = fig.add_subplot(1, 2, 2, projection='3d')

surf = ax2.plot_surface(K_grid, L_grid, Q_grid, cmap='viridis', edgecolor='none', alpha=0.9)
ax2.scatter(K_star, L_star, Q_star, color='red', s=60, label='Diem toi uu')

ax2.set_title('Mat san luong Cobb-Douglas 3D')
ax2.set_xlabel('Von K')
ax2.set_ylabel('Lao dong L')
ax2.set_zlabel('San luong Q')

fig.colorbar(surf, ax=ax2, shrink=0.7, aspect=12)

plt.tight_layout()
plt.savefig("./images/5_2_san_luong_cobb_douglas.png", dpi=300)
print("Da luu thanh cong: 5_2_san_luong_cobb_douglas.png")
# plt.show()    