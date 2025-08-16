import cv2
from realesrgan import RealESRGANer
from realesrgan.archs.srvgg_arch import SRVGGNetG

# ESPECIFICA O MODELO E A ESCALA
# 'RealESRGAN_x4plus' É UM MODELO DE PROPÓSITO GERAL
# 'RealESRGAN_x4plus_anime_6B' É OTIMIZADO PARA ANIMES/DESENHOS
model = SRVGGNetG(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4)
model_path = 'https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth'
upsampler = RealESRGANer(
    scale=4,
    model_path=model_path,
    model=model,
    tile=0,
    tile_pad=10,
    pre_pad=0,
    half=False # MUDE PARA 'True' SE VOCÊ TIVER UMA GPU NVIDIA COMPATÍVEL
)

# CARREGA A IMAGEM USANDO OPENCV
img = cv2.imread('63ev.jpg', cv2.IMREAD_UNCHANGED)

# EXECUTA O PROCESSO DE MELHORIA
try:
    output, _ = upsampler.enhance(img, outscale=4)
    # SALVA A IMAGEM RESULTANTE
    cv2.imwrite('63ev.png', output)
    print("IMAGEM MELHORADA COM REAL-ESRGAN E SALVA!")
except RuntimeError as error:
    print('ERRO:', error)
    print('SE ESTIVER SEM GPU, VERIFIQUE SE "half" ESTÁ DEFINIDO COMO "False".')