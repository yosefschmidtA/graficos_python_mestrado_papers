import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np


def draw_ebeam_schematic_detailed():
    """
    Gera um esquema detalhado de um sistema de deposição por feixe de elétrons (e-beam).
    """
    fig, ax = plt.subplots(figsize=(10, 12))
    ax.set_aspect('equal')
    ax.set_facecolor('white')
    ax.set_xlim(-10, 10)
    ax.set_ylim(-1, 14)
    ax.axis('off')

    # --- 1. Câmara de Vácuo ---
    chamber = patches.Rectangle((-8, 0), 16, 13, linewidth=2, edgecolor='black', facecolor='#f0f0f0', zorder=0)
    ax.add_patch(chamber)
    ax.text(-7.5, 12.5, 'Câmara de Vácuo', fontsize=12, style='italic', color='gray')

    # --- 2. Sistema de Bombeamento ---
    pump_port = patches.Rectangle((-2, 0), 4, -1, linewidth=2, edgecolor='black', facecolor='lightgray')
    ax.add_patch(pump_port)
    ax.text(0, -0.5, 'Bomba de Vácuo', ha='center', va='center', fontsize=11)

    # --- 3. Canhão de Elétrons (E-gun) e Componentes da Fonte ---
    # Corpo do canhão (gun body)
    gun_body = patches.Rectangle((-7.5, 1), 5.5, 4.5, linewidth=1.5, edgecolor='black', facecolor='white', zorder=2)
    ax.add_patch(gun_body)
    ax.text(-5, 5.7, 'Canhão de Elétrons', ha='center', va='bottom', fontsize=12)

    # Filamento (fonte de elétrons)
    filament_path = patches.Path(
        [(-6.5, 3.5), (-6.3, 3.2), (-6.7, 2.8), (-6.5, 2.5)],
        [patches.Path.MOVETO, patches.Path.CURVE4, patches.Path.CURVE4, patches.Path.CURVE4]
    )
    filament = patches.PathPatch(filament_path, facecolor='none', lw=2, edgecolor='orange', zorder=3)
    ax.add_patch(filament)
    ax.text(-5.4, 2.1, 'Filamento', ha='right', va='center', fontsize=10)

    # Campo Magnético para deflexão do feixe
    magnet = patches.Rectangle((-4.5, 1.5), 2.5, 2.5, linewidth=1.5, edgecolor='darkblue', facecolor='lightblue',
                               alpha=0.5, zorder=3)
    ax.add_patch(magnet)
    ax.text(-3.25, 2.75, 'Campo\nMagnético', ha='center', va='center', fontsize=10, color='darkblue')



    # Cadinho (Hearth) e material fonte
    hearth = patches.Rectangle((-1.5, 6), 3, 1.5, linewidth=1.5, edgecolor='black', facecolor='silver', zorder=2)
    ax.add_patch(hearth)
    ax.text(2.6, 7, 'Cadinho', ha='center', fontsize=10)

    melt = patches.Ellipse((0, 6.9), 2, 1, facecolor='red', zorder=3)
    ax.add_patch(melt)
    ax.text(0, 7, 'Material Fonte ', ha='center', va='center', color='white', fontsize=10)

    # --- 4. Componentes de Deposição e Monitoramento ---
    # Porta-amostras rotativo
    holder_arm = patches.Rectangle((-1, 11.5), 2, 0.5, facecolor='gray', edgecolor='black')
    ax.add_patch(holder_arm)
    wafer_holder = patches.Ellipse((0, 11), 6, 1, facecolor='lightgray', edgecolor='black', zorder=3)
    ax.add_patch(wafer_holder)
    # Amostras (wafers)
    ax.add_patch(patches.Circle((-2, 11), 0.5, facecolor='darkgray', edgecolor='black', zorder=4))
    ax.add_patch(patches.Circle((0, 11.1), 0.5, facecolor='darkgray', edgecolor='black', zorder=4))
    ax.add_patch(patches.Circle((2, 11), 0.5, facecolor='darkgray', edgecolor='black', zorder=4))
    ax.text(0, 12.2, 'Porta-amostras Rotativo', ha='center', fontsize=12)





    # Fluxo de Vapor
    n_vapor = 500
    theta = np.random.uniform(np.pi / 3, 2 * np.pi / 3, n_vapor)
    radius = np.random.uniform(0, 4, n_vapor) ** 0.8
    x_vapor = radius * np.cos(theta)
    y_vapor = radius * np.sin(theta) + 7.2
    # Filtra pontos que seriam bloqueados pelo shutter (simplificação visual)
    y_vapor[x_vapor < -3] = 0
    ax.scatter(x_vapor, y_vapor, s=5, color='gray', alpha=0.2, zorder=2)
    ax.text(0, 8.5, 'Fluxo de Vapor', ha='center', fontsize=11, color='dimgray')

    # Salva e exibe a figura
    plt.savefig('ebeam_schematic_detailed.png', bbox_inches='tight', dpi=200)
    plt.show()
    plt.close()


# Executa a função para gerar o gráfico
draw_ebeam_schematic_detailed()