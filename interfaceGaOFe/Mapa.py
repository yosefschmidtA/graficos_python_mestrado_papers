import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from scipy.interpolate import griddata
import os
from scipy.ndimage import gaussian_filter

# ===============================================================
# === CONFIGURAÇÃO (ALTERE AQUI) ===
# ===============================================================
# --- INTERVALO DE PLOT ---
x_min_plot = None
x_max_plot = None
y_min_plot = None
y_max_plot = None

# --- INTERPOLAÇÃO ---
INTERPOLATION_METHOD = 'linear'

# --- CONTROLE DA ÁREA DO MÍNIMO ---
# <<< MUDANÇA PRINCIPAL: DEFINA O TAMANHO DA "BACIA" DO MÍNIMO >>>
# ESTE VALOR SERÁ SOMADO AO MÍNIMO REAL PARA CRIAR O LIMIAR DA COR PRETA.
# VALORES MAIORES = ÁREA PRETA MAIOR.
MINIMUM_AREA_THRESHOLD = 0.001

# --- POSIÇÃO E LEGENDA DO MARCADOR (CÍRCULO) ---
x_manual_marker = 0.536
y_manual_marker = 2.15
label_manual_marker = None
# ===============================================================


# === 1. LÊ OS DADOS ===
try:
    data = pd.read_csv("dinterface.txt", sep='\s+', header=None, engine='python')
    data.columns = ['x', 'y', 'cost']
except FileNotFoundError:
    print("ARQUIVO 'd34d45_2.txt' NÃO ENCONTRADO. VERIFIQUE O NOME E O CAMINHO DO ARQUIVO.")
    exit()

# --- PROCESSA OS LIMITES DE PLOT ---
x_min = x_min_plot if x_min_plot is not None else data['x'].min()
x_max = x_max_plot if x_max_plot is not None else data['x'].max()
y_min = y_min_plot if y_min_plot is not None else data['y'].min()
y_max = y_max_plot if y_max_plot is not None else data['y'].max()


# === 2. ENCONTRA O MÍNIMO GLOBAL ===
min_real = data.loc[data['cost'].idxmin()]
min_cost_value = min_real['cost']


# === 3. DEFINE AS COORDENADAS E A LEGENDA PARA O MARCADOR ===
if x_manual_marker is not None and y_manual_marker is not None:
    x_marker, y_marker = x_manual_marker, y_manual_marker
else:
    x_marker, y_marker = min_real['x'], min_real['y']

if label_manual_marker is not None:
    label_final = label_manual_marker
else:
    label_final = f"Global minimum $R_P$ = {min_cost_value:.4f}"


# === 4. PREPARAÇÃO DOS DADOS PARA PLOT ===

# 4.1. INTERPOLAÇÃO
xi = np.linspace(x_min, x_max, 120)
yi = np.linspace(y_min, y_max, 120)
xi, yi = np.meshgrid(xi, yi)
zi = griddata((data['x'], data['y']), data['cost'], (xi, yi), method=INTERPOLATION_METHOD)

# 4.2. SUAVIZAÇÃO GAUSSIANA (A INJEÇÃO DE PONTO FOI REMOVIDA)
zi_sem_nan = np.nan_to_num(zi)
zi_suavizado = gaussian_filter(zi_sem_nan, sigma=1.5)
zi_suavizado[np.isnan(zi)] = np.nan


# === 5. PLOT (LÓGICA FINAL E CORRIGIDA) ===
plt.figure(figsize=(12, 10))
cmap = plt.get_cmap('jet_r')

# 1. DEFINE QUE VALORES ABAIXO DA ESCALA SERÃO PRETOS
cmap.set_under('black')

# --- DEFINIÇÃO DOS NÍVEIS DE COR ---
black_area_limit = min_cost_value + MINIMUM_AREA_THRESHOLD
num_levels = 40

# --- CAMADA 1: DESENHA A BACIA PRETA (SEM 'extend') ---
black_levels = [np.nanmin(zi), black_area_limit]
# ESTA CHAMADA APENAS DESENHA A FORMA PRETA, ELA NÃO PRECISA DO 'extend'
plt.contourf(xi, yi, zi, levels=black_levels, colors=['black'])

# --- CAMADA 2: DESENHA OS CONTORNOS COLORIDOS (COM 'extend') ---
color_levels = np.linspace(black_area_limit, np.nanmax(zi_suavizado), num_levels)
# É ESTE 'contour_filled' QUE GERA A BARRA DE CORES, ENTÃO O 'extend' VAI AQUI.
contour_filled = plt.contourf(
    xi,
    yi,
    zi_suavizado,
    levels=color_levels,
    cmap=cmap,
    extend='min'  # <-- PARÂMETRO NO LUGAR CORRETO
)

# LINHAS DE CONTORNO
contour_lines = plt.contour(xi, yi, zi_suavizado, levels=color_levels, colors='white', linewidths=0.2)


# --- RESTO DO PLOT (BARRA DE CORES, MARCADORES, ETC.) ---

# BARRA DE CORES (GERADA A PARTIR DO 'contour_filled' QUE AGORA TEM A INFORMAÇÃO 'extend')
cbar = plt.colorbar(contour_filled)
cbar.set_label('R$_{p}$', rotation=0, labelpad=0, fontsize=42, fontweight='bold')
cbar.ax.yaxis.set_label_position('left')
cbar.ax.yaxis.set_label_coords(0.3, 1.02)
cbar.ax.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.3f'))
cbar.ax.tick_params(labelsize=20)

# MARCADOR DO MÍNIMO GLOBAL
plt.scatter(x_marker, y_marker, facecolor='none', edgecolor='black', s=800, linewidths=1.5, label=label_final)

# LEGENDA
plt.legend(
    fontsize=20,
    loc='lower center',
    bbox_to_anchor=(0.5, 1.02),
    ncol=1,
)

# EIXOS E ESTILO
plt.xlabel(r'$\mathbf{Zn_{1}-S_{2}}$ (Å)', fontsize=36)
plt.ylabel(r'$\mathbf{S_{2}-Zn_{3}}$ (Å)', fontsize=36)
#plt.xlabel(r'$\mathbf{Zn_{1}-S_{2}}$ (Å)', fontsize=36)
#plt.ylabel(r'$\mathbf{S_{2}-Zn_{3}}$ (Å)', fontsize=36)
plt.xticks(fontsize=20,fontweight='bold')
plt.yticks(fontsize=20,fontweight='bold')
plt.grid(True)

# LIMITES DO GRÁFICO
plt.xlim(x_min, x_max)
plt.ylim(y_min, y_max)

# SALVAR IMAGEM
save_dir = "relaxation"
os.makedirs(save_dir, exist_ok=True)
filename = f"heatmap_final_{INTERPOLATION_METHOD}_{x_min:.2f}-{x_max:.2f}_{y_min:.2f}-{y_max:.2f}.jpg"
filepath = os.path.join(save_dir, filename)
plt.savefig(filepath, dpi=300, bbox_inches='tight')

plt.show()