import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# --- Configuração da Figura ---
# Cria uma figura com 2 linhas e 2 colunas
fig, axs = plt.subplots(2, 2, figsize=(10, 10))
plt.style.use('dark_background')

# --- Títulos das Colunas ---
axs[0, 0].set_title("REAL SPACE", fontsize=16, color='white')
axs[0, 1].set_title("LEED", fontsize=16, color='white')

# --- Dados da Rede do Substrato ---
x_sub = np.arange(5)
y_sub = np.arange(5)
xx_sub, yy_sub = np.meshgrid(x_sub, y_sub)

# --- Linha 1: DOMAIN I (2x1) ---

# Espaço Real (2x1)
ax = axs[0, 0]
ax.scatter(xx_sub, yy_sub, s=200, color='darkcyan', zorder=2)  # Substrato
# Adsorbatos (átomos verdes) em uma estrutura (2x1)
x_ads_2x1, y_ads_2x1 = np.meshgrid(np.arange(0, 5, 2), np.arange(5))
ax.scatter(x_ads_2x1, y_ads_2x1, s=120, color='yellowgreen', zorder=3)
# Célula unitária (2x1)
rect = patches.Rectangle((0.8, 0.8), 2.4, 1.4, linewidth=2, edgecolor='lightgreen', facecolor='lightgreen', alpha=0.3)
ax.add_patch(rect)
ax.text(-1.5, 2, 'DOMAIN I', rotation=90, va='center', fontsize=14, color='white')

# --- Linha 2: DOMAIN II (1x2) ---

# Espaço Real (1x2)
ax = axs[1, 0]
ax.scatter(xx_sub, yy_sub, s=200, color='darkcyan', zorder=2)  # Substrato
# Adsorbatos (átomos verdes) em uma estrutura (1x2)
x_ads_1x2, y_ads_1x2 = np.meshgrid(np.arange(5), np.arange(0, 5, 2))
ax.scatter(x_ads_1x2, y_ads_1x2, s=120, color='yellowgreen', zorder=3)
# Célula unitária (1x2)
rect = patches.Rectangle((0.8, 0.8), 1.4, 2.4, linewidth=2, edgecolor='#f2c35b', facecolor='#f2c35b', alpha=0.3)
ax.add_patch(rect)
ax.text(-1.5, 2, 'DOMAIN II', rotation=90, va='center', fontsize=14, color='white')


# --- Desenho do Padrão LEED Combinado ---
# Vamos criar uma função para desenhar o padrão LEED e chamá-la para os dois eixos da direita
def draw_combined_leed_pattern(ax):
    # Pontos do substrato (1x1)
    ax.scatter(xx_sub, yy_sub, s=80, facecolors='none', edgecolors='royalblue', linewidth=1.5, zorder=2)

    # Pontos do DOMÍNIO I (2x1) - em amarelo
    x_rec_2x1, y_rec_2x1 = np.meshgrid(np.arange(-0.5, 5.5, 1), np.arange(5))
    ax.scatter(x_rec_2x1, y_rec_2x1, s=80, color='yellowgreen', zorder=3)

    # Pontos do DOMÍNIO II (1x2) - em verde
    x_rec_1x2, y_rec_1x2 = np.meshgrid(np.arange(5), np.arange(-0.5, 5.5, 1))
    ax.scatter(x_rec_1x2, y_rec_1x2, s=80, color='yellowgreen', zorder=3)

    # Círculo externo
    circle = patches.Circle((2, 2), 2.5, edgecolor='gray', facecolor='none', linestyle='-')
    ax.add_patch(circle)


# Chama a função para os dois eixos da direita
draw_combined_leed_pattern(axs[0, 1])
draw_combined_leed_pattern(axs[1, 1])

# --- Ajustes Finais ---
# Remove o espaço entre os plots para dar a impressão de uma imagem única na direita
plt.subplots_adjust(wspace=0.1, hspace=0.1)

for ax in axs.flat:
    ax.set_aspect('equal', adjustable='box')
    ax.set_xlim(-1, 5)
    ax.set_ylim(-1, 5)
    ax.axis('off')

plt.show()