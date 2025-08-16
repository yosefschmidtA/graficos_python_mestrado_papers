import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# --- 1. Configuração da Figura ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))
fig.suptitle('Influência da Superfície Cristalina na Formação da Coroa Proteica', fontsize=16)

# --- Função para desenhar uma nanopartícula com sua coroa ---
def draw_nanoparticle_corona(ax, title, lattice_type, protein_prefs):
    ax.set_aspect('equal')
    ax.set_facecolor('white')
    ax.set_xlim(-6, 6)
    ax.set_ylim(-6, 6)
    ax.set_title(title, fontsize=14)
    ax.axis('off')

    # Desenha a nanopartícula
    nanoparticle = patches.Circle((0, 0), 2.0, color='gray', zorder=5)
    ax.add_patch(nanoparticle)

    # Desenha a rede cristalina na superfície
    if lattice_type == 'square': # Simula uma face (100)
        x_coords, y_coords = np.meshgrid(np.linspace(-1.2, 1.2, 4), np.linspace(-1.2, 1.2, 4))
        ax.scatter(x_coords, y_coords, s=50, color='white', zorder=6)
    elif lattice_type == 'hex': # Simula uma face (111)
        for i in range(5):
            r = i * 0.4
            if r == 0:
                ax.scatter(0, 0, s=50, color='white', zorder=6)
                continue
            for j in range(6 * i):
                angle = np.deg2rad(j * (360 / (6 * i)))
                ax.scatter(r * np.cos(angle), r * np.sin(angle), s=50, color='white', zorder=6)

    # Desenha a coroa proteica com base nas preferências
    colors = {'A': 'firebrick', 'B': 'royalblue'}
    for protein_type, count in protein_prefs.items():
        for _ in range(count):
            angle = np.random.rand() * 2 * np.pi
            radius = 2.2 + np.random.rand() * 1.5
            protein_x = radius * np.cos(angle)
            protein_y = radius * np.sin(angle)
            protein = patches.Ellipse((protein_x, protein_y), 1.2, 0.8, angle=np.random.rand()*180,
                                      facecolor=colors[protein_type], edgecolor='black', zorder=4, alpha=0.8)
            ax.add_patch(protein)

# --- 2. Desenho do primeiro caso: Superfície (100) ---
# Preferência maior pela Proteína A
prefs_100 = {'A': 15, 'B': 5}
draw_nanoparticle_corona(ax1, 'Nanopartícula com Superfície (100)', 'square', prefs_100)

# --- 3. Desenho do segundo caso: Superfície (111) ---
# Preferência maior pela Proteína B
prefs_111 = {'A': 5, 'B': 15}
draw_nanoparticle_corona(ax2, 'Nanopartícula com Superfície (111)', 'hex', prefs_111)

# --- 4. Legenda ---
legend_elements = [patches.Patch(facecolor='firebrick', edgecolor='black', label='Proteína A'),
                   patches.Patch(facecolor='royalblue', edgecolor='black', label='Proteína B')]
fig.legend(handles=legend_elements, loc='lower center', ncol=2, fontsize=12)

plt.tight_layout(rect=[0, 0.05, 1, 0.95])
plt.show()
