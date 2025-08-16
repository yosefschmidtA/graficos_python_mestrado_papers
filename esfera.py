import matplotlib.pyplot as plt
import numpy as np

# --- 1. Configuração da Figura 3D ---
# Aumentei o tamanho da figura para que a imagem final seja maior
fig = plt.figure(figsize=(20, 15))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('black')

# --- 2. Criação da Rede Recíproca no Plano ---
range_val = 2
xx, yy = np.meshgrid(np.arange(-range_val, range_val+1, 1), np.arange(-range_val, range_val+1, 1))
zz = np.zeros_like(xx)

# Plano cinza
ax.plot_surface(xx, yy, zz, alpha=0.3, color='gray')

# Pontos da rede recíproca
ax.scatter(xx, yy, zz, color='black', s=50, depthshade=False)

# Hastes douradas (loop corrigido)
for i in range(xx.shape[0]):
    for j in range(xx.shape[1]):
        ax.plot([xx[i, j]]*2, [yy[i, j]]*2, [0, 4.5], color='goldenrod', lw=1.5)

# --- 3. Esfera de Ewald ---
radius = 2.5
center = (0, 0, 0)

# Apenas metade superior da esfera (porque o vetor incidente entra de cima)
u = np.linspace(0, np.pi, 100)
v = np.linspace(0, np.pi, 50)
x_s = radius * np.outer(np.cos(u), np.sin(v))
y_s = radius * np.outer(np.sin(u), np.sin(v))
z_s = radius * np.outer(np.ones(np.size(u)), np.cos(v))

# Máscara para cortar parte inferior (simulando a "janela")
z_s_mask = z_s > 0.4  # define "janela aberta" para LEED
x_s[~z_s_mask] = np.nan
y_s[~z_s_mask] = np.nan
z_s[~z_s_mask] = np.nan

ax.plot_surface(x_s, y_s, z_s, color='green', alpha=0.6, linewidth=0)

# --- 4. Vetores k_i e k_f ---
# k_i: da origem para baixo
ax.quiver(0, 0, 0, 0, 0, -radius, color='white', lw=2.5, arrow_length_ratio=0.1)

# k_f: para direções específicas
intersections_xy = [(1, 0), (2, 0), (0, 1), (-1, 1)]
for ix, iy in intersections_xy:
    if ix**2 + iy**2 <= radius**2:
        z = np.sqrt(radius**2 - ix**2 - iy**2)
        ax.quiver(0, 0, 0, ix, iy, z, color='white', lw=2, arrow_length_ratio=0.1)

# --- 5. Vetores de base e G ---
ax.quiver(-1.2, -1.2, 0, 1.2, 0, 0, color='white', arrow_length_ratio=0.1)
ax.text(0.15, -1.6, 0, r'$\vec{a}^*$', color='white', fontsize=14)

ax.quiver(-1.2, -1.2, 0, 0, 1.2, 0, color='white', arrow_length_ratio=0.1)
ax.text(-1.45, -0.3, 0, r'$\vec{b}^*$', color='white', fontsize=14)

ax.quiver(0, 0, 0, 1, 0, 0, color='white', lw=1.5, arrow_length_ratio=0.1)
ax.text(1.05, 0, 0, r'$\vec{G}_{10}$', color='white', fontsize=14)



# --- 7. Visualização ---
ax.view_init(elev=25, azim=-75)

# Comentei a linha abaixo para deixar o matplotlib ajustar a proporção automaticamente
# ax.set_box_aspect([4, 4, 3])

ax.set_axis_off()
plt.savefig('esfera.png', dpi=300)
plt.show()