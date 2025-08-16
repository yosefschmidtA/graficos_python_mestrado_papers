import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Arc

def draw_wavefronts(ax, center, radii, **kwargs):
    """Função para desenhar frentes de onda como arcos concêntricos."""
    for r in radii:
        # Desenha apenas a parte superior do arco, acima do átomo
        arc = Arc(center, 2 * r, 2 * r, theta1=0, theta2=180, **kwargs)
        ax.add_patch(arc)

# --- CONFIGURAÇÃO DA FIGURA ---
fig, ax = plt.subplots(figsize=(12, 10))
ax.set_aspect('equal')
ax.set_facecolor('white')

# --- DESENHANDO A SUPERFÍCIE E O POTENCIAL INTERNO ---
ax.axhline(0, color='black', linewidth=1.5)
ax.text(-4.8, 0.1, '', fontsize=14)
ax.text(-4.8, -0.4, '', fontsize=14)


# --- POSIÇÃO DOS ÁTOMOS ---
emitter_pos = np.array([0, -1.5])
scatterer_pos = np.array([2.5, -2.5])

# Desenha os átomos
ax.add_patch(Circle(emitter_pos, 0.2, color='royalblue', zorder=10))
ax.add_patch(Circle(scatterer_pos, 0.2, color='seagreen', zorder=10))

# --- DESENHANDO AS FRENTES DE ONDA (APENAS DENTRO DO MATERIAL) ---
# Onda primária (do emissor)
draw_wavefronts(ax, emitter_pos, np.arange(0.5, 2.7, 0.7), color='royalblue', linestyle='--', linewidth=1.0)
# Onda espalhada (do espalhador)
draw_wavefronts(ax, scatterer_pos, np.arange(0.5, 2.2, 0.7), color='seagreen', linestyle=':', linewidth=1.0)

# --- DESENHANDO OS CAMINHOS DAS ONDAS COM REFRAÇÃO ---
# Direção inicial do detector (dentro do sólido)
detector_dir_in = np.array([0.8, 2.5])
detector_dir_in /= np.linalg.norm(detector_dir_in)

# Calcula o ponto de saída na superfície (y=0)
t_exit_direct = -emitter_pos[1] / detector_dir_in[1]
exit_point_direct = emitter_pos + t_exit_direct * detector_dir_in

# Define a direção refratada (no vácuo), com um pequeno desvio
# CORREÇÃO: Um ângulo negativo inverte a direção da refração para a direita.
rotation_angle = np.deg2rad(-14) # Ângulo da "quebra"
c, s = np.cos(rotation_angle), np.sin(rotation_angle)
R = np.array([[c, -s], [s, c]])
detector_dir_out = R @ detector_dir_in

# **NOVO: Variáveis para controlar o comprimento das setas separadamente**
arrow_length_direct = 3.0
arrow_length_scattered = 2.0

# 1. ONDA DIRETA (Φ₀)
# Segmento interno
ax.plot([emitter_pos[0], exit_point_direct[0]], [emitter_pos[1], exit_point_direct[1]], color='black', lw=2)
# Segmento externo (refratado) - Usa a nova variável de comprimento
ax.annotate("", xy=exit_point_direct + detector_dir_out * arrow_length_direct, xytext=exit_point_direct,
            arrowprops=dict(arrowstyle="->", color='black', lw=2))


# 2. ONDA ESPALHADA (Φⱼ)
# a) Do emissor ao espalhador (interno)
ax.plot([emitter_pos[0], scatterer_pos[0]], [emitter_pos[1], scatterer_pos[1]], color='gray', lw=1.5, ls='-')
# b) Do espalhador para a superfície (interno)
t_exit_scattered = -scatterer_pos[1] / detector_dir_in[1]
exit_point_scattered = scatterer_pos + t_exit_scattered * detector_dir_in
ax.plot([scatterer_pos[0], exit_point_scattered[0]], [scatterer_pos[1], exit_point_scattered[1]], color='black', lw=2)
# c) Da superfície para o detector (externo, refratado) - Usa a nova variável de comprimento
ax.annotate("", xy=exit_point_scattered + detector_dir_out * arrow_length_scattered, xytext=exit_point_scattered,
            arrowprops=dict(arrowstyle="->", color='black', lw=2))


# --- ADICIONANDO ANOTAÇÕES E RÓTULOS ---
# Rótulos dos átomos
ax.text(emitter_pos[0] - 0.1, emitter_pos[1] - 0.6, 'Átomo\nEmissor', ha='center', fontsize=12, color='royalblue')
ax.text(scatterer_pos[0], scatterer_pos[1] - 0.6, 'Átomo\nEspalhador', ha='center', fontsize=12, color='seagreen')

# Rótulos das ondas
ax.text(1.5, 2.5, r'Onda Direta ($\Phi_0$)', fontsize=15, rotation=50, ha='center', va='center',fontweight='bold')
ax.text(3.5, 1.0, r'Onda Espalhada ($\Phi_j$)', fontsize=15, rotation=50, ha='center', va='center',fontweight='bold')

# Distância r_j
mid_point_r = (emitter_pos + scatterer_pos) / 2
ax.text(mid_point_r[0] -0.35, mid_point_r[1] - 0.2, r'$r_j$', fontsize=22,fontweight='bold')

# Ângulo de espalhamento θ_j
vec1 = scatterer_pos - emitter_pos
vec2 = detector_dir_in
angle = np.arccos(np.clip(np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2)), -1.0, 1.0))
arc_theta = Arc(scatterer_pos, 1.5, 1.5,
                theta1=np.degrees(np.arctan2(vec1[1], vec1[0])),
                theta2=np.degrees(np.arctan2(detector_dir_in[1], detector_dir_in[0])),
                color='red', lw=1.5)
ax.add_patch(arc_theta)
angle_text_pos = scatterer_pos + 1.0 * np.array([np.cos(np.arctan2(vec1[1], vec1[0]) + angle/2),
                                                 np.sin(np.arctan2(vec1[1], vec1[0]) + angle/2)])
ax.text(angle_text_pos[0]-0.1, angle_text_pos[1]-0.25, r'$\theta_j$', color='red', fontsize=22,fontweight='bold')

# Fóton incidente (hν)
ax.annotate("hν", xy=(-0.2, -1.0), xytext=(-1.5, 2),
            arrowprops=dict(arrowstyle="->,head_length=0.6,head_width=0.4", color='orange', lw=2.5, ls='-'),
            fontsize=18, color='orange', ha='center')

# --- AJUSTES FINAIS DO PLOT ---
ax.set_xlim(-5, 5)
ax.set_ylim(-5, 5)
ax.axis('off')  # Remove os eixos para um visual de esquema
plt.tight_layout()

# --- SALVAR A FIGURA ---
plt.savefig('XPD_processo_2D_com_refracao.png', dpi=300, bbox_inches='tight', pad_inches=0.1)

plt.show()
