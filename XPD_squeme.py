import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


def draw_arc(ax, center, radius, theta1, theta2, normal, color='gray'):
    """Função para desenhar um arco no espaço 3D."""
    # Gera pontos para o arco
    v1 = np.array([np.cos(theta1), np.sin(theta1), 0]) * radius
    v2 = np.array([np.cos(theta2), np.sin(theta2), 0]) * radius

    # Rotaciona os pontos para o plano correto definido pelo vetor normal
    normal = np.array(normal, dtype=float)

    norm_val = np.linalg.norm(normal)
    if norm_val > 1e-9:
        normal /= norm_val

    z_axis = np.array([0, 0, 1])
    cross_prod = np.cross(z_axis, normal)
    dot_prod = np.dot(z_axis, normal)

    if np.linalg.norm(cross_prod) > 1e-6:
        angle = np.arccos(np.clip(dot_prod, -1.0, 1.0))
        rotation_matrix = np.array([
            [0, -cross_prod[2], cross_prod[1]],
            [cross_prod[2], 0, -cross_prod[0]],
            [-cross_prod[1], cross_prod[0], 0]
        ])
        R = np.identity(3) + np.sin(angle) * rotation_matrix + (1 - np.cos(angle)) * np.dot(rotation_matrix,
                                                                                            rotation_matrix)
    else:
        R = np.identity(3) if dot_prod > 0 else -np.identity(3)

    arc_points = []
    for angle in np.linspace(theta1, theta2, 50):
        p = np.array([np.cos(angle), np.sin(angle), 0]) * radius
        arc_points.append(center + np.dot(R, p))

    arc_points = np.array(arc_points)
    ax.plot(arc_points[:, 0], arc_points[:, 1], arc_points[:, 2], color=color)


# --- CONFIGURAÇÃO DA FIGURA E DO EIXO 3D ---
fig = plt.figure(figsize=(14, 11))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('white')

# --- DESENHANDO OS EIXOS COORDENADOS ---
arrow_length = 1.2
ax.quiver(0, 0, 0, arrow_length, 0, 0, color='black', arrow_length_ratio=0.1, label='x')
ax.quiver(0, 0, 0, 0, arrow_length, 0, color='black', arrow_length_ratio=0.1, label='y')
# CORREÇÃO: Removido o argumento extra '0' da chamada da função.
ax.quiver(0, 0, 0, 0, 0, arrow_length, color='black', arrow_length_ratio=0.1, label='z')
ax.text(arrow_length, 0.1, 0, 'x', fontsize=14)
ax.text(0.1, arrow_length, 0, 'y', fontsize=14)
ax.text(0.1, 0, arrow_length, 'z', fontsize=14)

# --- DESENHANDO A SUPERFÍCIE DA AMOSTRA ---
surface_range = 1.2
xx, yy = np.meshgrid(np.linspace(-surface_range, surface_range, 2), np.linspace(-surface_range, surface_range, 2))
zz = np.zeros_like(xx)
ax.plot_surface(xx, yy, zz, alpha=0.2, color='c', rstride=1, cstride=1, edgecolor='k', linewidth=0.5)
ax.text(-1, 1, 0.1, '', color='red', fontsize=12)

# --- DESENHANDO O FEIXE DE RAIO-X INCIDENTE (hν) ---
t_beam = np.linspace(0, 1.2, 100)
x_beam = -1.4 + t_beam
y_beam = 1.4 - t_beam
z_beam = 0.1 * np.sin(15 * t_beam)
ax.plot(x_beam, y_beam, z_beam, color='blue', linewidth=2)
ax.text(-1.0, 1.0, 0.6, '', color='blue', fontsize=14, ha='center')


# --- DEFININDO A TRAJETÓRIA DO FOTOELÉTRON ---
electron_x, electron_y, electron_z = 0.8, 0.9, 1.2
electron_vector = np.array([electron_x, electron_y, electron_z])

# Desenha a trajetória
ax.quiver(0, 0, 0, electron_x, electron_y, electron_z, color='black', arrow_length_ratio=0.1)
ax.scatter(electron_x, electron_y, electron_z, color='red', s=80, label='e⁻')
ax.text(electron_x * 0.5, electron_y * 0.5, electron_z * 0.5 + 0.1, 'e⁻', color='red', fontsize=16)

# --- DESENHANDO O ANALISADOR DE ELÉTRONS ---
u = np.linspace(0, 2 * np.pi, 30)
v = np.linspace(0, np.pi / 2, 30)
x_an = 0.3 * np.outer(np.cos(u), np.sin(v)) + electron_x
y_an = 0.3 * np.outer(np.sin(u), np.sin(v)) + electron_y
z_an = 0.3 * np.outer(np.ones(np.size(u)), np.cos(v)) + electron_z
ax.plot_surface(x_an, y_an, z_an, color='grey', alpha=0.8, rstride=4, cstride=4)
ax.text(electron_x, electron_y, electron_z + 0.5, 'Analisador\nde Elétrons', color='black', fontsize=12, ha='center')

# --- DESENHANDO AS LINHAS DE PROJEÇÃO E OS ÂNGULOS ---
ax.plot([electron_x, electron_x], [electron_y, electron_y], [0, electron_z], 'k--')
ax.plot([0, electron_x], [0, electron_y], [0, 0], 'k--')

# Ângulo Azimutal (phi, φ)
phi = np.arctan2(electron_y, electron_x)
draw_arc(ax, [0, 0, 0], 0.4, 0, phi, [0, 0, 1], color='green')
ax.text(0.5 * np.cos(phi / 2), 0.5 * np.sin(phi / 2), 0, 'φ', color='green', fontsize=18, va='center', ha='center')

# Ângulo Polar (theta, θ)
z_axis = np.array([0, 0, 1])
theta = np.arccos(np.clip(np.dot(electron_vector, z_axis) / np.linalg.norm(electron_vector), -0.6, 1.0))
normal_theta = np.cross(z_axis, electron_vector)
draw_arc(ax, [0, 0, -0.018], 0.4, 0.0, theta, normal_theta, color='purple')
mid_angle_theta = theta / 2
rot_axis_theta = normal_theta / np.linalg.norm(normal_theta) if np.linalg.norm(normal_theta) > 1e-9 else np.array(
    [1, 0, 0])
k = rot_axis_theta
K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
R_theta = np.eye(3) + np.sin(mid_angle_theta) * K + (1 - np.cos(mid_angle_theta)) * (K @ K)
start_vector = np.array([0.3, 0, 0.40])
text_pos_theta = R_theta @ start_vector
ax.text(text_pos_theta[0], text_pos_theta[1], text_pos_theta[2], 'θ', color='purple', fontsize=18, va='center',
        ha='center')

# --- AJUSTES FINAIS DA VISUALIZAÇÃO ---
ax.set_xlim([-1.5, 1.5])
ax.set_ylim([-1.5, 1.5])
ax.set_zlim([0, 2])
ax.set_box_aspect([1, 1, 0.7])

# Remove os painéis de fundo e as grades para um visual mais limpo
ax.xaxis.pane.fill = False
ax.yaxis.pane.fill = False
ax.zaxis.pane.fill = False
ax.grid(False)

# Remove os rótulos numéricos (ticks) dos eixos
ax.set_xticklabels([])
ax.set_yticklabels([])
ax.set_zticklabels([])

# Define a visão da câmera
ax.view_init(elev=25, azim=-60)
ax.dist = 10

plt.title("Esquema do Experimento de XPD", fontsize=18)
plt.tight_layout()
plt.savefig('XPD.png',dpi=300)
plt.show()

