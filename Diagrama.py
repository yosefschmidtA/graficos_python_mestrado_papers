import matplotlib.pyplot as plt
import numpy as np

# --- Configuração dos dados ---
# Lista de orbitais APENAS ATÉ 3s e 3p
orbitais = [
    ('1s', 1, 1),
    ('2s', 2, 1),
    ('2p', 2.5, 3),
    ('3s', 3.5, 1),
    ('3p', 4.0, 3),
]

# Distribuição de elétrons para o Argônio (Ar, Z=18)
# Configuração: 1s² 2s² 2p⁶ 3s² 3p⁶
eletrons_argonio = {
    '1s': 2, '2s': 2, '2p': 6, '3s': 2, '3p': 6
}

# Cores para cada tipo de orbital (s, p, d, f)
cores = {'s': '#2962FF', 'p': '#FF6D00', 'd': '#D50000', 'f': '#00C853'}

# --- Criação do Gráfico ---
# Ajuste no tamanho e nos limites do eixo Y para o novo diagrama
fig, ax = plt.subplots(figsize=(10, 8))
ax.set_ylim(0, 5)

# Configurações gerais do gráfico
ax.set_xlim(-12, 12)
ax.set_title('Distribuição Eletrônica do Argônio (Ar)', fontsize=20, pad=20)
ax.set_ylabel('Energia (sem escala) →', fontsize=14, labelpad=10)

# Esconder eixos e ticks para um visual mais limpo
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_visible(False)
ax.spines['left'].set_position(('outward', 10))
ax.get_xaxis().set_visible(False)
ax.set_yticks([])

# --- Loop para desenhar cada orbital e seus elétrons ---
for nome, energia, num_caixas in orbitais:
    # Parâmetros de desenho para as 'caixas' dos orbitais
    largura_caixa = 1.0
    espaco_caixa = 0.2
    comprimento_total = num_caixas * largura_caixa + (num_caixas - 1) * espaco_caixa
    x_inicio = -comprimento_total / 2

    # Determina a cor com base no tipo de orbital (s, p)
    tipo_orbital = nome[1]
    cor = cores.get(tipo_orbital, 'black')

    # Adiciona o rótulo do orbital (ex: '3p')
    ax.text(comprimento_total / 2 + 1, energia, nome,
            fontsize=12, color=cor, verticalalignment='center')

    # Pega o número de elétrons para o orbital atual
    num_eletrons = eletrons_argonio.get(nome, 0)

    # Desenha as caixas e os elétrons
    for i in range(num_caixas):
        x_pos = x_inicio + i * (largura_caixa + espaco_caixa)

        # Desenha a linha da 'caixa' do orbital
        ax.plot([x_pos, x_pos + largura_caixa], [energia, energia], color=cor, lw=2)

        # Preenche com elétrons (setas)
        # Seta para cima (primeiro elétron em cada caixa)
        if i < num_eletrons:
            ax.text(x_pos + largura_caixa / 2, energia + 0.05, '↑',
                    ha='center', va='bottom', fontsize=16, color=cor)

        # Seta para baixo (segundo elétron em cada caixa)
        if num_eletrons > num_caixas and i < (num_eletrons - num_caixas):
             ax.text(x_pos + largura_caixa / 2, energia - 0.05, '↓',
                    ha='center', va='top', fontsize=16, color=cor)

# Adiciona o símbolo do Argônio no centro inferior
ax.text(0, -0.2, 'Ar', fontsize=80, ha='center', color='grey', alpha=0.6)

plt.tight_layout()
plt.show()