import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from scipy.interpolate import griddata
import os
from scipy.ndimage import gaussian_filter
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.colors as mcolors

# ===============================================================
# === CONFIGURAÇÃO GERAL ===
# ===============================================================
INTERPOLATION_METHOD = 'linear'
# x_manual_marker e y_manual_marker não são mais usados, mas podem ser mantidos
x_manual_marker = 0.35
y_manual_marker = 1.39

# ===============================================================
# === CONTROLES PARA A ÁREA PRETA ===
# ===============================================================
USE_RECTANGLE_AREA = True
MINIMUM_AREA_THRESHOLD = 0.01
X_MIN_BLACK = 0.33
X_MAX_BLACK = 0.36
Y_MIN_BLACK = 1.38
Y_MAX_BLACK = 1.41
# ===============================================================
# === CONFIGURAÇÃO DO PLOT 3D ===
# ===============================================================
Z_MAX_CLIP_VALUE = 0.5
Z_AXIS_ASPECT_RATIO = 0.3
# ===============================================================


# === 1. LÊ OS DADOS ===
try:
    data = pd.read_csv("d34d45.txt", sep=r'\s+', header=None, engine='python')
    data.columns = ['cost', 'x', 'y']
except FileNotFoundError:
    print("ARQUIVO 'd12d23.txt' NÃO ENCONTRADO. VERIFIQUE O NOME E O CAMINHO DO ARQUIVO.")
    exit()

x_min, x_max = data['x'].min(), data['x'].max()
y_min, y_max = data['y'].min(), data['y'].max()

# === 2. ENCONTRA O MÍNIMO GLOBAL ===
# Esta seção ainda é útil para a barra de cores
min_real = data.loc[data['cost'].idxmin()]
min_cost_value = min_real['cost']
# A label não será mais usada
# label_final = f"Global minimum $R_P$ = {min_cost_value:.4f}"

# === 3. PREPARAÇÃO DOS DADOS PARA PLOT ===
xi = np.linspace(x_min, x_max, 50)
yi = np.linspace(y_min, y_max, 50)
xi, yi = np.meshgrid(xi, yi)
zi = griddata((data['x'], data['y']), data['cost'], (xi, yi), method=INTERPOLATION_METHOD)
zi_sem_nan = np.nan_to_num(zi, nan=Z_MAX_CLIP_VALUE*2)
zi_suavizado = gaussian_filter(zi_sem_nan, sigma=1.5)
zi_suavizado[np.isnan(zi)] = np.nan
zi_clipped = np.clip(zi_suavizado, a_min=None, a_max=Z_MAX_CLIP_VALUE)

# === 4. DEFINIÇÃO DA ÁREA PRETA ===
cmap = plt.get_cmap('jet_r')

if USE_RECTANGLE_AREA:
    norm = plt.Normalize(vmin=np.nanmin(zi_clipped), vmax=Z_MAX_CLIP_VALUE)
    colors = cmap(norm(zi_clipped))
    black_mask = (xi >= X_MIN_BLACK) & (xi <= X_MAX_BLACK) & \
                 (yi >= Y_MIN_BLACK) & (yi <= Y_MAX_BLACK)
    colors[black_mask] = [0, 0, 0, 1]
    plot_params = {'facecolors': colors}
else:
    black_area_limit = min_cost_value + MINIMUM_AREA_THRESHOLD
    cmap.set_under('black')
    plot_params = {
        'cmap': cmap,
        'vmin': black_area_limit,
        'vmax': Z_MAX_CLIP_VALUE
    }

# === 5. PLOT 3D ===
fig = plt.figure(figsize=(15, 12))
ax = fig.add_subplot(111, projection='3d')

# --- CRIA A SUPERFÍCIE 3D ---
surf = ax.plot_surface(
    xi, yi, zi_clipped,
    linewidth=0.1,
    antialiased=True,
    **plot_params
)

# --- BARRA DE CORES (COM EXTENSÃO PARA O PRETO) ---
cmap.set_under('black')
black_area_limit_cbar = min_cost_value + MINIMUM_AREA_THRESHOLD
norm_cbar = plt.Normalize(vmin=black_area_limit_cbar, vmax=Z_MAX_CLIP_VALUE)
sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm_cbar)
sm.set_array([])
cbar = fig.colorbar(sm, ax=ax, shrink=0.6, aspect=10, extend='min')
cbar.set_label('R$_{p}$', rotation=0, labelpad=15, fontsize=24, fontweight='bold')
cbar.ax.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.3f'))
cbar.ax.tick_params(labelsize=14)

# --- MARCADOR DO MÍNIMO GLOBAL (SEÇÃO REMOVIDA) ---
# try:
#     marker_z = griddata((xi.flatten(), yi.flatten()), zi_clipped.flatten(), (x_manual_marker, y_manual_marker), method='linear')
#     if np.isnan(marker_z):
#         marker_z = np.nanmin(zi_clipped)
# except:
#     marker_z = np.nanmin(zi_clipped)
# ax.scatter(x_manual_marker, y_manual_marker, marker_z + 0.001, color='white', s=200, edgecolor='black', depthshade=True, label=label_final)

# --- EIXOS E LEGENDA ---
#ax.set_xlabel(r'$\mathbf{S_{1}-Zn_{2}}$ (Å)', fontsize=32, fontweight='bold', labelpad=20)
#ax.set_ylabel(r'$\mathbf{Zn_{2}-S_{3}}$ (Å)', fontsize=32, fontweight='bold', labelpad=20)
ax.set_xlabel(r'$\mathbf{S_{3}-Zn_{4}}$ (Å)', fontsize=32, fontweight='bold', labelpad=20)
ax.set_ylabel(r'$\mathbf{Zn_{4}-Ag_{1}}$ (Å)', fontsize=32, fontweight='bold', labelpad=20)
ax.set_zlabel('', fontsize=20, fontweight='bold', labelpad=20)
ax.tick_params(axis='x', labelsize=22)
ax.tick_params(axis='y', labelsize=22)
# ax.legend(fontsize=16, loc='upper left') # <== LEGENDA REMOVIDA
ax.set_zticklabels([])

# --- AJUSTE DA PROPORÇÃO E LIMITES DO EIXO Z ---
ax.set_box_aspect((1, 1, Z_AXIS_ASPECT_RATIO))
ax.set_zlim(np.nanmin(zi_clipped), Z_MAX_CLIP_VALUE)

# --- AJUSTA A VISUALIZAÇÃO ---
ax.view_init(elev=50, azim=-60)

# --- SALVAR IMAGEM ---
save_dir = "relaxation_3d"
os.makedirs(save_dir, exist_ok=True)
filename = f"d34d45.png"
filepath = os.path.join(save_dir, filename)
plt.savefig(filepath, dpi=300, bbox_inches='tight')

plt.show()