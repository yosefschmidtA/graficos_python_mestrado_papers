import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np


# --- 1. Configuração da Figura ---
# Cria uma figura com 2 subplots, um em cima do outro
fig, (ax_atom, ax_spec) = plt.subplots(2, 1, figsize=(10, 12), gridspec_kw={'height_ratios': [1, 1]})
fig.suptitle('Ilustração do Princípio do XPS para o Cobre (Cu)', fontsize=16)

# --- 2. Desenho do Modelo Atômico (subplot de cima) ---
ax_atom.set_title('Modelo Atômico e Efeito Fotoelétrico')
ax_atom.set_xlim(-5, 5)
ax_atom.set_ylim(-1, 5)
ax_atom.set_aspect('equal')
ax_atom.axis('off')

# Núcleo
nucleus = patches.Circle((0, 0), 0.5, color='royalblue')
ax_atom.add_patch(nucleus)
ax_atom.text(0, 0, 'Cu', color='white', ha='center', va='center', fontsize=12, fontweight='bold')

# Orbitais (círculos concêntricos)
orbitals_spec = {
    '1s': {'radius': 1.2, 'pos': (0, 1.2), 'peak_eV': 8979},  # Fora do range, não plotado no espectro
    '2s': {'radius': 2.2, 'pos': (0, 2.2), 'peak_eV': 1096},
    '2p': {'radius': 2.2, 'pos': (2.2, 0), 'peak_eV': 932.7},  # Usando o pico 2p3/2
    '3s': {'radius': 3.2, 'pos': (0, 3.2), 'peak_eV': 122.5},
    '3p': {'radius': 3.2, 'pos': (3.2, 0), 'peak_eV': 75.1}
}

for name, spec in orbitals_spec.items():
    orbital_circle = patches.Circle((0, 0), spec['radius'], facecolor='none', edgecolor='gray', linestyle='--')
    ax_atom.add_patch(orbital_circle)
    ax_atom.text(spec['pos'][0] * 1.1, spec['pos'][1] * 1.1, name, ha='center', va='center', fontsize=18,fontweight='bold')

# Fóton de Raio-X incidente
#ax_atom.arrow(-4, 4, 3, -3, head_width=0.2, head_length=0.2, fc='red', ec='red')
#ax_atom.text(-4, 4.3, r'$h\nu$ (Raio-X)', color='red', fontsize=12)

# Elétron ejetado (do orbital 2p, por exemplo)
#ejected_from = orbitals_spec['2p']['pos']
#ax_atom.arrow(ejected_from[0], ejected_from[1], 1.5, 1.5, head_width=0.2, head_length=0.2, fc='yellow', ec='yellow',
              #linestyle='--')
#ax_atom.text(ejected_from[0] + 1.6, ejected_from[1] + 1.8, r'$e^{-}$ (Fotoelétron)', color='yellow', fontsize=12)

# --- 3. Desenho do Espectro de XPS Simulado (subplot de baixo) ---
#ax_spec.set_title('Espectro de XPS Simulado do Cobre (Cu)')
ax_spec.set_xlabel('Energia de Ligação (eV)', fontsize=16,fontweight='bold')
ax_spec.set_ylabel('Intensidade (contagens)', fontsize=16,fontweight='bold')

# Cria o eixo de energia (em eV)
binding_energy = np.linspace(1200, 0, 12000)
# Cria uma linha de base com um pouco de ruído
intensity = np.random.rand(len(binding_energy)) * 0.05 + 0.1


# Função para adicionar um pico gaussiano ao espectro
def add_peak(x, y, center, height, width):
    peak = height * np.exp(-((x - center) ** 2) / (2 * width ** 2))
    return y + peak


# Adiciona os picos de Cobre nos locais corretos
# Dados de picos de referência para Cu (2p3/2, 2p1/2, 3s, 3p) e Auger
picos_cu = {
    '2p$_{3/2}$': {'center': 932.7, 'height': 2.0, 'width': 3},
    '2p$_{1/2}$': {'center': 952.5, 'height': 1.0, 'width': 3},
    'Auger LMM': {'center': 568, 'height': 0.8, 'width': 5},  # Auger é um pico cinético, mas aparece no espectro
    '3s': {'center': 122.5, 'height': 0.5, 'width': 2},
    '3p': {'center': 75.1, 'height': 0.7, 'width': 2}
}

for name, p in picos_cu.items():
    intensity = add_peak(binding_energy, intensity, p['center'], p['height'], p['width'])
    # Adiciona o rótulo do pico no espectro
    ax_spec.text(p['center']+32, (intensity.max() * (p['height'] / 2.5 + 0.05)+0.5), name, ha='center', fontsize=18, fontweight='bold')

ax_spec.plot(binding_energy, intensity)
# Inverte o eixo X, como é o padrão para espectros de XPS
ax_spec.set_xlim(1200, 0)
ax_spec.set_ylim(0, 2.5)

# --- 4. Linhas de Conexão entre os Diagramas ---


plt.tight_layout(rect=[0, 0, 1, 0.96])  # Ajusta o layout para o título principal
plt.show()