import matplotlib.pyplot as plt
import numpy as np

# Carrega os dados do arquivo de texto.
# 'usecols' especifica quais colunas carregar (0, 1 e 2).
dados = np.loadtxt('dadoschi.txt', usecols=(0, 1, 2))

# Extrai os dados para os eixos X e Y.
eixo_x = dados[:, 0]
eixo_y1 = dados[:, 1]
eixo_y2 = dados[:, 2]

# Cria a figura e os eixos para o gráfico.
plt.figure(figsize=(10, 6))

# Plota as duas séries de dados no mesmo gráfico.
plt.plot(eixo_x, eixo_y1, marker='o', linestyle='-', label='Coluna 2')
plt.plot(eixo_x, eixo_y2, marker='x', linestyle='--', label='Coluna 3')

# Adiciona um título ao gráfico e aos eixos.
plt.title('Gráfico de Dados')
plt.xlabel('Eixo X (Coluna 1)')
plt.ylabel('Eixo Y')

# Adiciona uma legenda para identificar as linhas.
plt.legend()

# Adiciona uma grade para facilitar a leitura.
plt.grid(True)

# Salva o gráfico em um arquivo de imagem.
plt.savefig('grafico_final.png')

# Opcional: exibe o gráfico na tela (se estiver executando localmente).
plt.show()