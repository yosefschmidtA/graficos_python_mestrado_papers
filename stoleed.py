import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# --- Configuração da Figura ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6.5))
plt.style.use('dark_background')
fig.patch.set_facecolor('#1c1c1c') # Cor de fundo da figura para combinar

# --- Títulos dos Plots ---
ax1.set_title("Espaço real (√5 x √5)R26.6°", fontsize=16, color='white')
ax2.set_title("Padrão LEED simulado", fontsize=16, color='white')

# --- 1. PLOT DO ESPAÇO REAL ---

# Definição dos vetores do substrato (base)
a1 = np.array([1, 0])
a2 = np.array([0, 1])

# Matriz de transformação M (extraída do LEEDpat)
M_real = np.array([
    [2, 1],
    [-1, 2]
])

# Vetores da superestrutura (b1 e b2) são as LINHAS da matriz M
b1 = M_real[0, :]
b2 = M_real[1, :]

# Desenha os átomos do substrato (cinza escuro)
x_sub, y_sub = np.meshgrid(np.arange(-4, 5), np.arange(-4, 5))
ax1.scatter(x_sub, y_sub, s=250, color='#303030', zorder=1, label='Substrate (1x1)')

# Desenha os átomos da superestrutura (adsorbatos)
# Vamos gerar uma grade de átomos usando os vetores b1 e b2
for i in range(-2, 3):
    for j in range(-2, 3):
        pos = i * b1 + j * b2
        ax1.scatter(pos[0], pos[1], s=150, color='yellowgreen', zorder=2, label='Adsorbate')

# Desenha a célula unitária da superestrutura
# Os cantos da célula são 0, b1, b2, b1+b2
cell_corners = np.array([[0,0], b1, b1 + b2, b2])
polygon = patches.Polygon(cell_corners, closed=True, linewidth=2, edgecolor='red', facecolor='red', alpha=0.3)
ax1.add_patch(polygon)

# Desenha os vetores da superestrutura
ax1.arrow(0, 0, b1[0], b1[1], head_width=0.2, head_length=0.2, fc='lime', ec='lime', length_includes_head=True, zorder=3)
ax1.arrow(0, 0, b2[0], b2[1], head_width=0.2, head_length=0.2, fc='red', ec='red', length_includes_head=True, zorder=3)
ax1.text(b1[0] * 1.1, b1[1] * 1.1, 'b1', color='lime', fontsize=14)
ax1.text(b2[0] * 1.1, b2[1] * 1.1, 'b2', color='red', fontsize=14)

# --- 2. PLOT DO PADRÃO LEED (ESPAÇO RECÍPROCO) ---

# Desenha os spots do substrato (1x1) - pontos principais (versão com menos pontos)
h_sub, k_sub = np.meshgrid(np.arange(-1, 2), np.arange(-1, 2))
ax2.scatter(h_sub, k_sub, s=200, color='royalblue', zorder=2, label='Substrate spots')

# A MÁGICA: Para obter os spots do LEED, usamos a transposta da inversa da matriz M
# M* = (M⁻¹)^T
M_reciprocal = np.linalg.inv(M_real).T

# Os vetores da rede recíproca da superestrutura (b1*, b2*) são as COLUNAS de M*
b1_star = M_reciprocal[:, 0]
b2_star = M_reciprocal[:, 1]

# Para obter todos os domínios rotacionais, geramos as 8 combinações de spots
# (±2/5, ±1/5) e (±1/5, ±2/5)
base_spots_x = np.array([b1_star[0], b2_star[0], -b1_star[0], -b2_star[0], b1_star[1], b2_star[1], -b1_star[1], -b2_star[1]])
base_spots_y = np.array([b1_star[1], b2_star[1], -b1_star[1], -b2_star[1], b1_star[0], b2_star[0], -b1_star[0], -b2_star[0]])


# Desenha os spots da superestrutura em volta de CADA spot do substrato (versão com menos pontos)
for h in range(-1, 2):
    for k in range(-1, 2):
        spot_x = h + base_spots_x
        spot_y = k + base_spots_y
        ax2.scatter(spot_x, spot_y, s=80, facecolors='yellowgreen', edgecolors='white', linewidth=0.5, zorder=3, label='Superstructure spots')


# --- AJUSTES FINAIS (VERSÃO CORRIGIDA) ---

# 1. DEFINIR LIMITES DIFERENTES PARA CADA GRÁFICO
# Limites para o Espaço Real (ax1) - Visão mais ampla
ax1.set_xlim(-4.5, 4.5)
ax1.set_ylim(-4.5, 4.5)

# Limites para o LEED (ax2) - Visão com zoom
ax2.set_xlim(-1.5, 1.5)
ax2.set_ylim(-1.5, 1.5)


# 2. APLICAR CONFIGURAÇÕES COMUNS A AMBOS
# (Podemos manter o loop para o que for igual nos dois)
for ax in [ax1, ax2]:
    ax.set_aspect('equal', adjustable='box')
    ax.axis('off')


# --- O RESTO DO CÓDIGO ---

# Evitar legendas duplicadas (opcional, pode deixar comentado)
# handles, labels = ax1.get_legend_handles_labels()
# by_label = dict(zip(labels, handles))
# ax1.legend(by_label.values(), by_label.keys(), loc='upper right', fontsize=10)

plt.tight_layout(pad=2.0)
plt.savefig('stoleed.png', bbox_inches='tight')
plt.show()
