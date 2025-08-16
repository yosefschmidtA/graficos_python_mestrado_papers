import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import interp1d
import sys
import re
import os
import glob

# ===============================================================
# === CONFIGURAÇÃO ===
# ===============================================================
OFFSET_VERTICAL = 0.1

SIGMA_SMOOTH = 1.0


# ===============================================================


def ler_iv_arquivo(caminho):
    """Lê um único arquivo de output do SATLEED."""
    try:
        with open(caminho, 'r', encoding='utf-8') as f:
            linhas = f.readlines()
    except UnicodeDecodeError:
        print(
            f"\nAVISO: O arquivo '{caminho}' não é um arquivo de texto válido (pode ser uma imagem?) e será ignorado.")
        return (np.array([]), np.array([]), np.array([]), np.array([]), 0.0, "ERRO DE LEITURA")

    exp_ang, exp_int = [], []
    theory_ang, theory_int = [], []
    rfactor = 0.0
    beam_spot_label = "N/A"
    modo = None

    if linhas:
        header = linhas[0].strip()
        match_rp = re.search(r'Rfac10\s*=\s*([0-9.]+)', header)
        if match_rp: rfactor = float(match_rp.group(1))
        match_beam = re.search(r'Beam\s*\(([^)]+)\)', header)
        if match_beam: beam_spot_label = f"({match_beam.group(1).replace(',', ', ')})"

    for linha in linhas:
        linha = linha.strip()
        if linha.startswith('"IV exp'): modo = 'exp'; continue
        if linha.startswith('"IV theory'): modo = 'theory'; continue
        if linha == '': modo = None; continue
        if modo in ['exp', 'theory']:
            partes = linha.split()
            if len(partes) == 2:
                ang, intensidade = map(float, partes)
                if modo == 'exp':
                    exp_ang.append(ang); exp_int.append(intensidade)
                elif modo == 'theory':
                    theory_ang.append(ang); theory_int.append(intensidade)

    return (np.array(exp_ang), np.array(exp_int),
            np.array(theory_ang), np.array(theory_int),
            rfactor, beam_spot_label)


# --- 1. DESCOBERTA AUTOMÁTICA DE ARQUIVOS ---
arquivos_para_plotar = sorted(glob.glob('iv*'))
if not arquivos_para_plotar:
    print("NENHUM ARQUIVO NO FORMATO 'IV*' FOI ENCONTRADO NA PASTA ATUAL.")
    sys.exit(1)

# --- 2. CRIAÇÃO DA FIGURA E DOS SUBPLOTS ---
num_plots = len(arquivos_para_plotar)
fig, axes = plt.subplots(num_plots, 1, figsize=(10, 2.5 * num_plots), sharex=True)
if num_plots == 1:
    axes = [axes]

# --- 3. LOOP PARA PLOTAR CADA CURVA ---
for i, caminho_arquivo in enumerate(arquivos_para_plotar):
    ax = axes[i]
    ang_exp, int_exp, ang_theo, int_theo, r_factor, spot_label = ler_iv_arquivo(caminho_arquivo)

    if len(ang_exp) == 0 or len(ang_theo) == 0:
        ax.set_visible(False)
        continue

    # LÓGICA DE PROCESSAMENTO
    int_exp_norm = (int_exp - np.min(int_exp)) / (np.max(int_exp) - np.min(int_exp))
    int_theo_norm = (int_theo - np.min(int_theo)) / (np.max(int_theo) - np.min(int_theo))
    novo_eixo = np.arange(max(min(ang_exp), min(ang_theo)), min(max(ang_exp), max(ang_theo)) + 2, 2.0)
    interp_exp = interp1d(ang_exp, int_exp_norm, kind='linear', fill_value="extrapolate")
    interp_theo = interp1d(ang_theo, int_theo_norm, kind='linear', fill_value="extrapolate")
    int_exp_interp = interp_exp(novo_eixo)
    int_theo_interp = interp_theo(novo_eixo)
    int_exp_smooth = gaussian_filter1d(int_exp_interp, SIGMA_SMOOTH)
    int_theo_smooth = gaussian_filter1d(int_theo_interp, SIGMA_SMOOTH)

    offset = (num_plots - 1 - i) * OFFSET_VERTICAL

    ax.plot(novo_eixo, int_exp_smooth + offset, '--', color='black')
    ax.plot(novo_eixo, int_theo_smooth + offset, '-', color='black')

    texto_spot = f"{spot_label} - Rp={r_factor:.2f}"
    ax.text(0.98, 0.9, texto_spot, ha='right', va='top', transform=ax.transAxes, fontsize=14, fontweight='bold')

    # <<< AQUI ESTÁ A MUDANÇA >>>
    # Define o limite do eixo Y para que a label caiba
    ax.set_ylim(0, 1.1 + offset)

    # LIMPEZA DOS EIXOS (DO SEU AJUSTE)
    ax.spines['right'].set_visible(True)
    ax.spines['top'].set_visible(True)
    ax.set_yticks([])

# --- 4. CUSTOMIZAÇÃO FINAL DO GRÁFICO COMPLETO ---
last_visible_ax = next((ax for ax in reversed(axes) if ax.get_visible()), None)
if last_visible_ax is not None:
    last_visible_ax.set_xlabel('Energy (eV)', fontsize=28, fontweight='bold')

    # <<< AQUI ESTÁ A CORREÇÃO PRINCIPAL >>>
    # FORÇA A APARIÇÃO DOS NÚMEROS (LABELS) NO EIXO DE BAIXO
    last_visible_ax.tick_params(axis='x', which='major', labelbottom=True, labelsize=18)

    # AGORA, ESCONDE OS NÚMEROS DOS OUTROS EIXOS
    for ax in axes:
        if ax is not last_visible_ax:
            ax.tick_params(axis='x', labelbottom=False)

fig.text(0.08, 0.55, 'Intensity (arb. units)', va='center', rotation='vertical', fontsize=28, fontweight='bold')

handles = [plt.Line2D([0], [0], color='black', lw=2, linestyle='--', label='Experimental'),
           plt.Line2D([0], [0], color='black', lw=2, label='Theory')]
fig.legend(handles=handles, loc='upper center', bbox_to_anchor=(0.5, 0.92),
           ncol=2, fontsize=20, frameon=False)

fig.subplots_adjust(hspace=0.0)
plt.savefig('IVs.png', bbox_inches='tight')
plt.show()