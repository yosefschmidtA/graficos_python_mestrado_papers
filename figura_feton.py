import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# --- CONFIGURAÇÕES DA FIGURA ---
# Cria a figura e os eixos (área de desenho)
fig, ax = plt.subplots(figsize=(12, 9))
# Garante que os círculos e outras formas não fiquem distorcidos
ax.set_aspect('equal')
# Remove as bordas e os números dos eixos para um visual mais limpo
ax.axis('off')

# --- DESENHANDO OS ELEMENTOS PRINCIPAIS ---

# 1. Desenhar a Célula (apenas uma parte dela para representar o ambiente)
# Usamos Wedge (uma fatia de círculo) para dar a impressão de uma grande célula ao fundo
cell = patches.Wedge(center=(-1, 0), r=3, theta1=0, theta2=360, color='lightblue', alpha=0.3)
ax.add_patch(cell)
ax.text(-1.2, 0.5, 'Meio Biológico\n(Célula)', fontsize=16, ha='center', style='italic', color='darkblue')

# 2. Desenhar a Nanopartícula de Óxido de Ferro
np_radius = 1.0
nanoparticle = patches.Circle((1.5, 0), np_radius, color='sienna', alpha=0.8)
ax.add_patch(nanoparticle)
ax.text(1.5, 0, r'$Fe_2O_3$', fontsize=18, ha='center', va='center', color='white', weight='bold')
ax.text(1.5, -1.2, 'Nanopartícula', fontsize=16, ha='center')

# --- ILUSTRANDO A REAÇÃO DE FENTON (EQUAÇÃO 1) ---

# Sítio ativo Fe2+ na superfície da nanopartícula
ax.text(1.5, 0.5, r'$Fe^{2+}$', fontsize=16, ha='center', va='center', color='white', bbox=dict(facecolor='green', alpha=0.7, boxstyle='circle'))

# Molécula de Peróxido de Hidrogênio (H2O2) se aproximando
ax.text(-0.2, 1.3, r'$H_2O_2$', fontsize=18, ha='center')
# Seta curvada mostrando a aproximação
ax.add_patch(patches.FancyArrowPatch((-0.1, 1.2), (1.3, 0.6), connectionstyle="arc3,rad=.3", color="black", lw=2, arrowstyle='->,head_length=10,head_width=6'))

# Produtos da reação: Radical Hidroxila (.OH) e Íon Hidróxido (OH-)
ax.text(0.2, -0.6, r'$\cdot OH$', fontsize=20, ha='center', color='red', weight='bold') # Radical hidroxila
ax.text(2.9, 1.3, r'$OH^-$', fontsize=18, ha='center') # Íon hidróxido
# Setas mostrando a saída dos produtos
ax.add_patch(patches.FancyArrowPatch((1.6, 0.4), (0.4, -0.6), connectionstyle="arc3,rad=-.2", color="red", lw=2.5, arrowstyle='->,head_length=10,head_width=6'))
ax.add_patch(patches.FancyArrowPatch((1.7, 0.5), (2.8, 1.2), connectionstyle="arc3,rad=.2", color="gray", lw=2, arrowstyle='->,head_length=10,head_width=6'))

# Seta indicando o dano à célula (Estresse Oxidativo)
#ax.add_patch(patches.FancyArrowPatch((0.3, -0.9), (-0.5, -0.5), connectionstyle="arc3,rad=.2", color="red", lw=2.5, linestyle='--', arrowstyle='->,head_length=10,head_width=6'))
ax.text(-1.0, -0.8, 'Estresse Oxidativo\nCitotoxicidade', fontsize=14, ha='center', color='red')


# --- ILUSTRANDO A REGENERAÇÃO DO CATALISADOR (EQUAÇÃO 2) ---

# Sítio Fe3+ (produto da primeira reação)
ax.text(2.2, -0.5, r'$Fe^{3+}$', fontsize=16, ha='center', va='center', color='white', bbox=dict(facecolor='darkred', alpha=0.7, boxstyle='circle'))

# Radical Superóxido (O2.-) se aproximando
ax.text(3.8, -1.0, r'$O_2^{\cdot-}$', fontsize=18, ha='center')
ax.add_patch(patches.FancyArrowPatch((3.6, -0.9), (2.4, -0.6), connectionstyle="arc3,rad=.2", color="black", lw=2, arrowstyle='->,head_length=10,head_width=6'))

# Produto Oxigênio (O2)
ax.text(3.5, 0.0, r'$O_2$', fontsize=18, ha='center')
ax.add_patch(patches.FancyArrowPatch((2.3, -0.4), (3.4, -0.1), connectionstyle="arc3,rad=.2", color="gray", lw=2, arrowstyle='->,head_length=10,head_width=6'))


# --- ILUSTRANDO O CICLO CATALÍTICO ---

# Seta mostrando a regeneração de Fe3+ para Fe2+, fechando o ciclo
ax.add_patch(patches.FancyArrowPatch((2.1, -0.4), (1.6, 0.4), connectionstyle="arc3,rad=-.8", color="blue", lw=2.5, linestyle=':', arrowstyle='->,head_length=10,head_width=6'))
ax.text(2.6, 0.2, 'Regeneração', fontsize=14, ha='center', color='blue')

# --- TÍTULOS E LEGENDAS ---

# Título principal da Figura
plt.title('Ilustração do Mecanismo da Reação de Fenton na Superfície de uma Nanopartícula', fontsize=20, pad=20)

# Legendas com as equações químicas para fácil referência
ax.text(-1.5, 2.5, r'1) Reação de Fenton: $Fe^{2+} + H_2O_2 \longrightarrow Fe^{3+} + OH^- + \cdot OH$', fontsize=15, color='black')
ax.text(-1.5, 2.1, r'2) Regeneração: $Fe^{3+} + O_2^{\cdot-} \longrightarrow Fe^{2+} + O_2$', fontsize=15, color='blue')

# Define os limites do gráfico para garantir que tudo apareça corretamente
ax.set_xlim(-4, 4.5)
ax.set_ylim(-2.5, 3)

# --- SALVAR A FIGURA ---
# Salva a imagem em um arquivo PNG com alta resolução (300 dpi)
# bbox_inches='tight' remove qualquer margem branca extra
plt.savefig("reacao_fenton.png", dpi=300, bbox_inches='tight')

print("Figura 'reacao_fenton.png' gerada com sucesso.")
plt.show()