import matplotlib.pyplot as plt
import numpy as np

# --- 1. Configuração da Figura ---
fig, ax = plt.subplots(figsize=(12, 7))

# --- 2. Geração dos Dados do Espectro ---
# Cria o eixo de energia (em eV) focado na região do Fe 2p
binding_energy = np.linspace(740, 695, 1000)
# Cria uma linha de base com um pouco de ruído
intensity_metal = 0.1 + np.random.rand(len(binding_energy)) * 0.05
intensity_oxide = 0.1 + np.random.rand(len(binding_energy)) * 0.05

# Função para adicionar um pico gaussiano ao espectro
def add_peak(x, y, center, height, width):
    """Adiciona um pico gaussiano ao array de intensidade y."""
    peak = height * np.exp(-((x - center)**2) / (2 * width**2))
    return y + peak

# --- 3. Geração do Espectro do Ferro Metálico (Fe^0) ---
# O pico 2p é um dubleto (2p3/2 e 2p1/2) com separação de ~13 eV
# e razão de intensidade de 2:1
fe_metal_2p3_2 = 706.7
fe_metal_2p1_2 = fe_metal_2p3_2 + 13.0

intensity_metal = add_peak(binding_energy, intensity_metal, fe_metal_2p3_2, 1.0, 1.2)
intensity_metal = add_peak(binding_energy, intensity_metal, fe_metal_2p1_2, 0.5, 1.5)

# --- 4. Geração do Espectro do Óxido de Ferro (Fe2O3) ---
# Os picos são deslocados para maior energia de ligação
fe_oxide_2p3_2 = 710.8
fe_oxide_2p1_2 = fe_oxide_2p3_2 + 13.0

intensity_oxide = add_peak(binding_energy, intensity_oxide, fe_oxide_2p3_2, 1.0, 1.8)
intensity_oxide = add_peak(binding_energy, intensity_oxide, fe_oxide_2p1_2, 0.5, 2.0)

# Adiciona um "pico satélite" (shake-up), característico do Fe2O3
satellite_pos = fe_oxide_2p3_2 + 8.0 # ~8 eV acima do pico principal
intensity_oxide = add_peak(binding_energy, intensity_oxide, satellite_pos, 0.4, 3.0)
ax.text(satellite_pos, 0.7, 'Satélite\n(Shake-up)', ha='center', color='firebrick',fontweight='bold')


# --- 5. Plot e Formatação do Gráfico ---
ax.plot(binding_energy, intensity_metal, label='Ferro Metálico ($Fe^0$)', color='royalblue', lw=2)
ax.plot(binding_energy, intensity_oxide, label='Óxido de Ferro ($Fe_2O_3$)', color='firebrick', lw=2)

ax.text(fe_metal_2p3_2, 1.2, r'$\mathbf{Fe^0\ 2p_{3/2}}$', ha='center', color='royalblue')
ax.text(fe_oxide_2p3_2, 1.2, r'$\mathbf{Fe^{3+}\ 2p_{3/2}}$', ha='center', color='firebrick')



ax.set_title('', fontsize=16)
ax.set_xlabel('Energia de Ligação (eV)', fontsize=18,fontweight='bold')
ax.set_ylabel('Intensidade (contagens)', fontsize=18,fontweight='bold')

# Inverte o eixo X, como é a convenção padrão para espectros de XPS
ax.set_xlim(740, 695)
ax.set_ylim(0, 1.5)
ax.legend(fontsize=12)
ax.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('XPS_Ferro_simulado.png',dpi=300)
plt.show()
