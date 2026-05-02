import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

plt.rcParams.update({
    'font.size': 10,
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
})

# ===================================================
# INPUT
# ===================================================
X = np.array([30, 45, 60, 75, 90, 120], dtype=float)
y = np.array([800, 1050, 1400, 1650, 2000, 2500], dtype=float)
m = len(X)

# Chuan hoa Z-score giup GD hoi tu on dinh
X_mean, X_std = X.mean(), X.std()
y_mean, y_std = y.mean(), y.std()
X_n = (X - X_mean) / X_std
y_n = (y - y_mean) / y_std

eta    = 0.01
epochs = 5000

# ===================================================
# PROCESS -- Gradient Descent
# ===================================================
w0, w1 = 0.0, 0.0
loss_history = []
w0_hist, w1_hist = [0.0], [0.0]

for t in range(epochs):
    y_hat  = w0 + w1 * X_n
    error  = y_hat - y_n

    dL_dw0 = error.mean()           # dao ham rieng theo w0
    dL_dw1 = (error * X_n).mean()   # dao ham rieng theo w1

    w0 -= eta * dL_dw0              # cap nhat dong thoi
    w1 -= eta * dL_dw1

    loss_history.append((error ** 2).mean() / 2)
    w0_hist.append(w0)
    w1_hist.append(w1)

# Chuyen nguoc ve scale goc
w1_r = w1 * y_std / X_std
w0_r = y_mean + y_std * w0 - w1_r * X_mean

# ===================================================
# OUTPUT -- In ket qua
# ===================================================
print(f"w0 (he so chan)  = {w0_r:.4f} trieu dong")
print(f"w1 (gia/m2)      = {w1_r:.4f} trieu dong/m2")
print(f"Loss cuoi (chuan hoa) = {loss_history[-1]:.6f}")
print()
for x_test in [50, 80, 100]:
    print(f"  Du doan nha {x_test} m2: {w0_r + w1_r * x_test:.1f} trieu dong")

# ===================================================
# VISUALIZATION
# ===================================================
fig = plt.figure(figsize=(15, 5))
gs  = gridspec.GridSpec(1, 3, wspace=0.4)

# ---- Panel 1: Duong hoi quy + residuals ----
ax1 = fig.add_subplot(gs[0])
x_line = np.linspace(22, 130, 300)
y_line = w0_r + w1_r * x_line

# Ve residuals
for xi, yi in zip(X, y):
    ax1.plot([xi, xi], [yi, w0_r + w1_r * xi],
             color='#94A3B8', lw=1.2, ls='--', alpha=0.7)

ax1.plot(x_line, y_line, color='#DC2626', lw=2.3,
         label=f'$\\hat{{y}} = {w0_r:.0f} + {w1_r:.2f}\\,x$', zorder=3)
ax1.scatter(X, y, color='#1D4ED8', s=90, zorder=5,
            edgecolors='white', lw=0.8, label='Du lieu thuc te')

xn, yn = 80, w0_r + w1_r * 80
ax1.scatter([xn], [yn], color='#16A34A', s=200, marker='*',
            zorder=6, label=f'Du doan 80 m2 -> {yn:.0f} tr.')

ax1.set_xlabel('Dien tich (m2)', fontsize=10)
ax1.set_ylabel('Gia nha (trieu dong)', fontsize=10)
ax1.set_title('Duong hoi quy tuyen tinh',
              fontsize=11, fontweight='bold', pad=8)
ax1.legend(fontsize=8.5, loc='upper left')
ax1.grid(True, alpha=0.2)
ax1.set_xlim(20, 135)
ax1.set_ylim(600, 2800)

# ---- Panel 2: Loss curve ----
ax2 = fig.add_subplot(gs[1])
ax2.plot(range(1, epochs + 1), loss_history, color='#7C3AED', lw=1.8)
ax2.set_yscale('log')
ax2.set_xlabel('Epoch', fontsize=10)
ax2.set_ylabel('Loss (khong gian chuan hoa)', fontsize=10)
ax2.set_title('Ham mat mat hoi tu theo epoch',
              fontsize=11, fontweight='bold', pad=8)

for ep, c, ls in [(100, '#F59E0B', ':'),
                  (500, '#EF4444', '--'),
                  (1000, '#10B981', '-.')]:
    ax2.axvline(ep, color=c, ls=ls, lw=1.4,
                label=f'Epoch {ep:>4}: L={loss_history[ep - 1]:.4f}')
ax2.legend(fontsize=8.5)
ax2.grid(True, alpha=0.2)

# ---- Panel 3: Quy dao tham so ----
ax3 = fig.add_subplot(gs[2])
steps = list(range(0, epochs + 1, 5))
w0p   = [w0_hist[s] for s in steps]
w1p   = [w1_hist[s] for s in steps]

sc = ax3.scatter(w0p, w1p, c=range(len(steps)), cmap='plasma',
                 s=12, alpha=0.8, zorder=3)

ax3.scatter([w0_hist[0]], [w1_hist[0]], color='#EF4444', s=150,
            marker='o', zorder=6, label='Khoi tao (0, 0)')
ax3.scatter([w0], [w1], color='#16A34A', s=200, marker='*', zorder=6,
            label=f'Hoi tu\n$w_0$={w0:.3f}\n$w_1$={w1:.3f}')

cbar = plt.colorbar(sc, ax=ax3, pad=0.02)
cbar.set_label('Epoch (x5)', fontsize=9)
ax3.set_xlabel('$w_0$ (khong gian chuan hoa)', fontsize=10)
ax3.set_ylabel('$w_1$ (khong gian chuan hoa)', fontsize=10)
ax3.set_title('Quy dao tham so',
              fontsize=11, fontweight='bold', pad=8)
ax3.legend(fontsize=8.5, loc='lower right')
ax3.grid(True, alpha=0.2)

fig.suptitle('Gradient Descent - Du doan gia nha (Linear Regression)',
             fontsize=13, fontweight='bold', y=1.02)

plt.savefig("./images/5_3_gd_house_price.png", dpi=300)
print("\nDa luu thanh cong: 5_3_gd_house_price.png")