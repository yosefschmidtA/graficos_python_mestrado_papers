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
LATTICE_CONSTANT = 3.037
# ===============================================================
# === CONTROLES PARA A ÁREA PRETA ===
# ===============================================================
USE_RECTANGLE_AREA = True
MINIMUM_AREA_THRESHOLD = 0.1
X_MIN_BLACK = 0.0 * LATTICE_CONSTANT
X_MAX_BLACK = 0.01 * LATTICE_CONSTANT
Y_MIN_BLACK = 0.0 * LATTICE_CONSTANT
Y_MAX_BLACK = 0.01 * LATTICE_CONSTANT


# ===============================================================
# === NOVA CONFIGURAÇÃO: EVIDENCIAR MÍNIMO (POÇO ARTIFICIAL) ===
# ===============================================================
# Defina como True para rebaixar artificialmente a área do retângulo
ARTIFICIALLY_DEEPEN_AREA = True

# Parâmetros do poço (usados apenas se a opção acima for True)
# WELL_DEPTH: O quão mais fundo o centro do poço será. Valores maiores = mais fundo.
WELL_DEPTH = 0.03
# WELL_SIGMA: A largura do poço. Valores maiores = poço mais largo e suave.
WELL_SIGMA = 0.05
# ===============================================================

# ===============================================================
# === CONFIGURAÇÃO DO PLOT 3D ===
# ===============================================================
Z_MAX_CLIP_VALUE = 0.3
Z_AXIS_ASPECT_RATIO = 0.3
# ===============================================================


# === 1. LÊ OS DADOS ===
try:
    data = pd.read_csv("dinterface.txt", sep=r'\s+', header=None, engine='python')
    data.columns = ['x', 'y', 'cost']
except FileNotFoundError:
    print("ARQUIVO 'd34d45fcc.txt' NÃO ENCONTRADO. VERIFIQUE O NOME E O CAMINHO DO ARQUIVO.")
    exit()
data['x'] = data['x'] * LATTICE_CONSTANT
data['y'] = data['y'] * LATTICE_CONSTANT
x_min, x_max = data['x'].min(), data['x'].max()
y_min, y_max = data['y'].min(), data['y'].max()

# === 2. ENCONTRA O MÍNIMO GLOBAL ===
min_real = data.loc[data['cost'].idxmin()]
min_cost_value = min_real['cost']

# === 3. PREPARAÇÃO DOS DADOS PARA PLOT ===
xi = np.linspace(x_min, x_max, 40)
yi = np.linspace(y_min, y_max, 40)
xi, yi = np.meshgrid(xi, yi)
zi = griddata((data['x'], data['y']), data['cost'], (xi, yi), method=INTERPOLATION_METHOD)
zi_sem_nan = np.nan_to_num(zi, nan=Z_MAX_CLIP_VALUE * 2)
zi_suavizado = gaussian_filter(zi_sem_nan, sigma=1.5)
zi_suavizado[np.isnan(zi)] = np.nan
zi_clipped = np.clip(zi_suavizado, a_min=None, a_max=Z_MAX_CLIP_VALUE)

# === 4. DEFINIÇÃO DAS CORES (BASEADO NOS DADOS REAIS) ===
# As cores são definidas ANTES de alterar a geometria.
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

# === 4.5 NOVA ETAPA: EVIDENCIAR MÍNIMO (ALTERA A GEOMETRIA) ===
# Esta variável conterá os dados de altura final para o plot
z_geometric = np.copy(zi_clipped)

if ARTIFICIALLY_DEEPEN_AREA:
    # Calcula o centro do retângulo
    center_x = (X_MIN_BLACK + X_MAX_BLACK) / 2.0
    center_y = (Y_MIN_BLACK + Y_MAX_BLACK) / 2.0

    # Cria uma grade Gaussiana 2D
    gauss_x = np.exp(-((xi - center_x) ** 2 / (2 * WELL_SIGMA ** 2)))
    gauss_y = np.exp(-((yi - center_y) ** 2 / (2 * WELL_SIGMA ** 2)))
    depression_gaussian = WELL_DEPTH * (gauss_x * gauss_y)

    # Subtrai a depressão Gaussiana dos dados de altura Z
    z_geometric -= depression_gaussian

# === 5. PLOT 3D ===
fig = plt.figure(figsize=(15, 12))
ax = fig.add_subplot(111, projection='3d')

# --- CRIA A SUPERFÍCIE 3D ---
# Usa os dados GEOMÉTRICOS para a altura, mas os parâmetros de COR originais
surf = ax.plot_surface(
    xi, yi, z_geometric,  # <== Usa a geometria modificada
    linewidth=0.1,
    antialiased=True,
    **plot_params  # <== Usa as cores originais
)

# --- BARRA DE CORES ---
cmap.set_under('black')
black_area_limit_cbar = min_cost_value + MINIMUM_AREA_THRESHOLD
norm_cbar = plt.Normalize(vmin=black_area_limit_cbar, vmax=Z_MAX_CLIP_VALUE)
sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm_cbar)
sm.set_array([])
cbar = fig.colorbar(sm, ax=ax, shrink=0.6, aspect=10, extend='min')
POSICAO_X = -0.5  # AUMENTE PARA MOVER MAIS PARA A DIREITA
POSICAO_Y = 1.1  # 0.5 CENTRALIZA VERTICALMENTE

cbar.ax.text(POSICAO_X, POSICAO_Y, 'R-factor',
              transform=cbar.ax.transAxes, # INFORMA QUE AS COORDENADAS SÃO RELATIVAS À BARRA
              rotation=0,
              fontsize=28,
              fontweight='bold',
              verticalalignment='center',
              horizontalalignment='left')

cbar.ax.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.3f'))
cbar.ax.tick_params(labelsize=18)
plt.setp(cbar.ax.get_yticklabels(), fontweight='bold')

# --- EIXOS E LEGENDA ---
#ax.set_xlabel(r'$\mathbf{D_{1-2}}$ (Å)', fontsize=32, fontweight='bold', labelpad=20)
#ax.set_ylabel(r'$\mathbf{D_{2-3}}$ (Å)', fontsize=32, fontweight='bold', labelpad=20)
ax.set_xlabel(r'$\mathbf{D_{5-6}}$ (Å)', fontsize=32, fontweight='bold', labelpad=20)
ax.set_ylabel(r'$\mathbf{D_{interface}}$ (Å)', fontsize=32, fontweight='bold', labelpad=20)
ax.set_zlabel('', fontsize=20, fontweight='bold', labelpad=20)
ax.tick_params(axis='x', labelsize=22)
ax.tick_params(axis='y', labelsize=22)
ax.set_zticklabels([])

# --- AJUSTE DA PROPORÇÃO E LIMITES DO EIXO Z ---
ax.set_box_aspect((1, 1, Z_AXIS_ASPECT_RATIO))
# O limite inferior do eixo Z agora precisa se ajustar à nova profundidade
ax.set_zlim(np.nanmin(z_geometric), Z_MAX_CLIP_VALUE)

# --- AJUSTA A VISUALIZAÇÃO ---
ax.view_init(elev=40, azim=-60)

# --- SALVAR IMAGEM ---
save_dir = "relaxation_3d"
os.makedirs(save_dir, exist_ok=True)
filename = f"d34d45.png"
filepath = os.path.join(save_dir, filename)
plt.savefig(filepath, dpi=300, bbox_inches='tight')

plt.show()