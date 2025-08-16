import matplotlib.pyplot as plt
import numpy as np

# --- 1. Configuração da Figura ---
fig, ax = plt.subplots(figsize=(12, 7))

# --- 2. Geração dos Dados do Espectro ---
# Cria o eixo de energia (em eV) focado na região do Fe 2p
binding_energy = np.linspace(740, 695, 1000)

# Inicializa espectros puros (sem linha de base)
pure_metal = np.zeros_like(binding_energy)
pure_oxide = np.zeros_like(binding_energy)

# Função para adicionar um pico gaussiano ao espectro
def add_peak(x, y, center, height, width):
    """Adiciona um pico gaussiano ao array de intensidade y."""
    peak = height * np.exp(-((x - center)**2) / (2 * width**2))
    return y + peak

# --- 3. Geração do Componente de Ferro Metálico (Fe^0) ---
fe_metal_2p3_2 = 706.7
fe_metal_2p1_2 = fe_metal_2p3_2 + 13.0
pure_metal = add_peak(binding_energy, pure_metal, fe_metal_2p3_2, 1.0, 1.2)
pure_metal = add_peak(binding_energy, pure_metal, fe_metal_2p1_2, 0.5, 1.5)

# --- 4. Geração do Componente de Óxido de Ferro (Fe2O3) ---
fe_oxide_2p3_2 = 710.8
fe_oxide_2p1_2 = fe_oxide_2p3_2 + 13.0
pure_oxide = add_peak(binding_energy, pure_oxide, fe_oxide_2p3_2, 1.0, 1.8)
pure_oxide = add_peak(binding_energy, pure_oxide, fe_oxide_2p1_2, 0.5, 2.0)
satellite_pos = fe_oxide_2p3_2 + 8.0
pure_oxide = add_peak(binding_energy, pure_oxide, satellite_pos, 0.4, 3.0)

# --- 5. Criação do Espectro Composto (Soma + Ruído) ---
# Adiciona uma linha de base e ruído ao espectro final
baseline = 0.1 + np.random.rand(len(binding_energy)) * 0.05
# O espectro "medido" é a soma dos componentes + linha de base
total_intensity = pure_metal + pure_oxide + baseline

# --- 6. Plot e Formatação do Gráfico ---
# Plota o espectro total (simulando o dado experimental)
ax.plot(binding_energy, total_intensity, label='Espectro Simulado (Soma)', color='black', lw=2.5, zorder=5)

# Plota os componentes individuais (simulando a deconvolução)
ax.plot(binding_energy, pure_metal + baseline, label='Contribuição Ferro Metálico ($Fe^0$)', color='royalblue', lw=2, linestyle='--')
ax.plot(binding_energy, pure_oxide + baseline, label='Contribuição Óxido de Ferro ($Fe_2O_3$)', color='firebrick', lw=2, linestyle='--')

# Preenche a área sob as curvas dos componentes para melhor visualização
ax.fill_between(binding_energy, baseline, pure_metal + baseline, color='royalblue', alpha=0.3)
ax.fill_between(binding_energy, baseline, pure_oxide + baseline, color='firebrick', alpha=0.3)


# Adiciona textos para identificar os picos principais



ax.set_title('', fontsize=18, fontweight='bold', pad=20)
ax.set_xlabel('Energia de Ligação (eV)', fontsize=18, fontweight='bold')
ax.set_ylabel('Intensidade (contagens)', fontsize=18, fontweight='bold')

# Inverte o eixo X (convenção padrão em XPS)
ax.set_xlim(740, 695)
ax.set_ylim(0, 1.5) # Ajusta o limite Y para acomodar a soma

ax.legend(fontsize=12)
ax.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
# Salva a nova figura com um nome diferente

plt.savefig('XPS_Deconvolucao_simulada.png', dpi=300)
plt.show()