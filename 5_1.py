import numpy as np
import matplotlib.pyplot as plt

# ===================================================
# PHẦN 1: TÍNH TOÁN CÁC ĐẠI LƯỢNG MÔ PHỎNG
# ===================================================

# 1. Hàm nhiệt độ tại mọi điểm (x,y)
def T(x, y):
    """Tính nhiệt độ T tại tọa độ (x, y)."""
    return 100 - 2*x**2 - 3*y**2

# 2. Đạo hàm riêng của T theo x và y
def dT_dx(x, y): 
    """Đạo hàm riêng theo x: -4x."""
    return -4*x

def dT_dy(x, y): 
    """Đạo hàm riêng theo y: -6y."""
    return -6*y

# Điểm tính toán
A = (2, 1)
B = (3, 2)

# Tính nhiệt độ tại A và B
T_A = T(*A)
T_B = T(*B)

# Tính đạo hàm riêng và gradient tại A
dTdx_A = dT_dx(*A)
dTdy_A = dT_dy(*A)

grad_A = np.array([dTdx_A, dTdy_A])
magnitude_A = np.linalg.norm(grad_A)

# In kết quả ra màn hình
print("--- Vi du 1: Nhiet do tam kim loai ---")
print(f"T(A=2,1)       = {T_A} C")        
print(f"T(B=3,2)       = {T_B} C")        
print(f"dT/dx tai A    = {dTdx_A} C/m")      
print(f"dT/dy tai A    = {dTdy_A} C/m")      
print(f"Gradient T(A)  = {grad_A}")     
print(f"|Gradient T(A)|= {magnitude_A:.2f} C/m")  
print(f"Diem nong nhat la O(0,0), T_max = {T(0,0)} C\n")  

# ===================================================
# PHẦN 2: VẼ ĐỒ THỊ TRỰC QUAN (CONTOUR & 3D SURFACE)
# ===================================================

# Tạo lưới tọa độ
x = np.linspace(-6, 6, 100)
y = np.linspace(-6, 6, 100)
X, Y = np.meshgrid(x, y)
Z = T(X, Y)

fig = plt.figure(figsize=(14, 6))

# ĐỒ THỊ 1: CONTOUR (Đường đẳng nhiệt) & GRADIENT VECTOR
ax1 = fig.add_subplot(1, 2, 1)
# Vẽ Contour
cp = ax1.contourf(X, Y, Z, levels=20, cmap='inferno')
fig.colorbar(cp, ax=ax1, label='Nhiet do (C)')
# Vẽ thêm Gradient bằng Quiver (vectơ gradient chỉ hướng lên gốc)
x_q = np.linspace(-6, 6, 15)
y_q = np.linspace(-6, 6, 15)
X_q, Y_q = np.meshgrid(x_q, y_q)
U, V = dT_dx(X_q, Y_q), dT_dy(X_q, Y_q)
ax1.quiver(X_q, Y_q, U, V, color='white', alpha=0.6)

# Đánh dấu các điểm A, B, O
ax1.plot(*A, 'co', markersize=8, label=f'A(2,1), T={T_A}')
ax1.plot(*B, 'bo', markersize=8, label=f'B(3,2), T={T_B}')
ax1.plot(0, 0, 'go', markersize=8, label=f'Tam (0,0), T=100')

ax1.set_title("Duong dang nhiet va Vector Gradient", fontsize=14)
ax1.set_xlabel('x (m)')
ax1.set_ylabel('y (m)')
ax1.legend()


# ĐỒ THỊ 2: 3D SURFACE (Bề mặt nhiệt độ)
ax2 = fig.add_subplot(1, 2, 2, projection='3d')
surf = ax2.plot_surface(X, Y, Z, cmap='inferno', edgecolor='none', alpha=0.9)
ax2.set_title("Be mat nhiet do 3D", fontsize=14)
ax2.set_xlabel('x (m)')
ax2.set_ylabel('y (m)')
ax2.set_zlabel('Nhiet do T (C)')
fig.colorbar(surf, ax=ax2, shrink=0.5, aspect=10)

plt.tight_layout()
plt.savefig("./images/5_1_truong_nhiet_do.png", dpi=300)
print("Da luu thanh cong: 5_1_truong_nhiet_do.png")
# plt.show() # Tắt plt.show() để không dừng code khi chạy terminal
