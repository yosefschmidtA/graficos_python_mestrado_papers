import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# --- Configuração da Figura ---
# Cria uma figura com 3 linhas e 2 colunas de subplots
fig, axs = plt.subplots(3, 2, figsize=(8, 12))
plt.style.use('dark_background') # Estilo escuro para combinar com a referência

# --- Títulos das Colunas ---
axs[0, 0].set_title("ESPAÇO REAL", fontsize=14, color='white')
axs[0, 1].set_title("ESPAÇO RECÍPROCO - LEED", fontsize=14, color='white')

# --- Dados da Rede ---
# Coordenadas para a rede do substrato (átomos azuis)
x_sub = np.arange(5)
y_sub = np.arange(5)
xx_sub, yy_sub = np.meshgrid(x_sub, y_sub)

# --- Linha 1: Superfície Limpa (1x1) ---

# Espaço Real (1x1)
ax = axs[0, 0]
ax.scatter(xx_sub, yy_sub, s=150, color='darkcyan', zorder=2)
# Desenha a célula unitária (1x1)
rect = patches.Rectangle((0.8, 0.8), 1.4, 1.4, linewidth=2, edgecolor='skyblue', facecolor='skyblue', alpha=0.3)
ax.add_patch(rect)
# --- Vetores do Espaço Real ---
ax.quiver(1.5, 1.5, 1, 0, color='white', scale=5, scale_units='xy', angles='xy', zorder=4)
ax.quiver(1.5, 1.5, 0, 1, color='white', scale=5, scale_units='xy', angles='xy', zorder=4)
ax.text(2.2, 1.4, r'$\vec{a}$', color='white', fontsize=16)
ax.text(1.4, 2.2, r'$\vec{b}$', color='white', fontsize=16)


# Espaço Recíproco (1x1)
ax = axs[0, 1]
ax.scatter(xx_sub, yy_sub, s=80, color='royalblue', zorder=2)
circle = patches.Circle((2, 2), 2.5, edgecolor='gray', facecolor='none', linestyle='--')
ax.add_patch(circle)
# --- Vetores do Espaço Recíproco ---
ax.quiver(1.5, 1.5, 1, 0, color='white', scale=5, scale_units='xy', angles='xy', zorder=4)
ax.quiver(1.5, 1.5, 0, 1, color='white', scale=5, scale_units='xy', angles='xy', zorder=4)
ax.text(2.2, 1.4, r'$\vec{a}^*$', color='white', fontsize=16)
ax.text(1.4, 2.2, r'$\vec{b}^*$', color='white', fontsize=16)


# --- Linha 2: Superestrutura p(2x2) ---

# Espaço Real p(2x2)
ax = axs[1, 0]
ax.scatter(xx_sub, yy_sub, s=150, color='darkcyan', zorder=2) # Substrato
# Adsorbatos (átomos verdes) em posições (2x2)
x_ads_2x2 = [0, 2, 4, 0, 2, 4]
y_ads_2x2 = [0, 0, 0, 2, 2, 2]
ax.scatter(x_ads_2x2, y_ads_2x2, s=150, color='yellowgreen', zorder=3)
# Célula unitária (2x2)
rect = patches.Rectangle((-0.2, -0.2), 2.4, 2.4, linewidth=2, edgecolor='lightgreen', facecolor='lightgreen', alpha=0.3)
ax.add_patch(rect)

# Espaço Recíproco p(2x2)
ax = axs[1, 1]
ax.scatter(xx_sub, yy_sub, s=80, color='royalblue', zorder=2) # Pontos originais
# Novos pontos (half-order)
half_coords = np.arange(-0.5, 5.5, 1)
xx_half, yy_half = np.meshgrid(half_coords, half_coords)
ax.scatter(xx_half, yy_half, s=80, facecolors='none', edgecolors='yellowgreen', zorder=3)
circle = patches.Circle((2, 2), 2.5, edgecolor='gray', facecolor='none', linestyle='--')
ax.add_patch(circle)

# --- Linha 3: Superestrutura (2x1) ---

# Espaço Real (2x1)
ax = axs[2, 0]
ax.scatter(xx_sub, yy_sub, s=150, color='darkcyan', zorder=2) # Substrato
x_ads_2x1, y_ads_2x1 = np.meshgrid(np.arange(0,5,2), np.arange(5))
ax.scatter(x_ads_2x1, y_ads_2x1, s=150, color='yellowgreen', zorder=3)
# Célula unitária (2x1)
rect = patches.Rectangle((-0.2, 0.8), 2.4, 1.4, linewidth=2, edgecolor='lightgreen', facecolor='lightgreen', alpha=0.3)
ax.add_patch(rect)

# Espaço Recíproco (2x1)
ax = axs[2, 1]
ax.scatter(xx_sub, yy_sub, s=80, color='royalblue', zorder=2) # Pontos originais
# Novos pontos (half-order)
x_rec_2x1, y_rec_2x1 = np.meshgrid(np.arange(-0.5, 5.5, 1), np.arange(5))
ax.scatter(x_rec_2x1, y_rec_2x1, s=80, facecolors='none', edgecolors='yellowgreen', zorder=3)
circle = patches.Circle((2, 2), 2.5, edgecolor='gray', facecolor='none', linestyle='--')
ax.add_patch(circle)


# --- Ajustes Finais para todos os subplots ---
for ax_row in axs:
    for ax in ax_row:
        ax.set_aspect('equal', adjustable='box')
        ax.set_xlim(-0.5, 4.5)
        ax.set_ylim(-0.5, 4.5)
        ax.axis('off')

plt.tight_layout(pad=2.0)
plt.savefig('esfera2.png', dpi=300)
plt.show()