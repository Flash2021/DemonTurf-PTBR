# Hat Shop 1: "The SHOP" + frase -> "A LOJA" + frase em PT.
# Letras grandes: Schoolbell engrossada 3 px, rosa (178,55,121), contorno preto 4,5 px, sombra preta alfa 191 em extrusão (2,3).
# Frase: GochiHand preta sem suavização (mesma letra da placa Hat Shop 2). Desenho dos chapéus recolado por cima.
import os, sys, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(RAIZ, 'ferramentas'))
from letreiro import mascara_texto, compoe, disco
FT = os.path.join(RAIZ, 'extraido', 'fontes')
ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'hatshop1.png')).convert('RGBA')
a = np.array(ORIG); H, W = a.shape[:2]
lab, n = ndimage.label(a[..., 3] > 0)
desenho = max(range(1, n + 1), key=lambda i: (lab == i).sum()); DES = lab == desenho
EX = [(1, 1), (1, 2), (2, 3), (3, 4)]
FRASE = ['"Tenho diploma em artes, mas não sei', 'desenhar direito, então pinto coisas"']
def monta(p=None):
    p = p or {}
    out = np.zeros_like(a)
    sb = os.path.join(FT, 'Schoolbell-Regular.ttf'); gh = os.path.join(FT, 'GochiHand-Regular.ttf')
    f1 = mascara_texto('A', sb, p.get('t1', 120), W, H, p.get('xy1', (30, 98)), ang=p.get('ang1', 10), anchor='ls')
    f2 = mascara_texto('LOJA', sb, p.get('t2', 135), W, H, p.get('xy2', (55, 250)), ang=p.get('ang2', 13), anchor='ls', espaco=p.get('esp2', 2))
    grande = ndimage.binary_dilation(f1 | f2, disco(p.get('grosso', 3)))
    compoe(out, grande, (178, 55, 121, 255), r_contorno=4.5, extrusao=EX)
    q1 = mascara_texto(FRASE[0], gh, p.get('tq', 27), W, H, p.get('xyq1', (22, 150)), ang=p.get('angq', 10), anchor='ls')
    q2 = mascara_texto(FRASE[1], gh, p.get('tq', 27), W, H, p.get('xyq2', (42, 172)), ang=p.get('angq', 10), anchor='ls')
    out[ndimage.binary_dilation(q1 | q2, disco(p.get('gq', 1)))] = (0, 0, 0, 255)
    out[DES] = a[DES]
    return Image.fromarray(out)
if __name__ == '__main__':
    img = monta(); img.save(os.path.join(RAIZ, 'texturas', 'pt', 'hatshop1.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (1034, 512), (255, 255, 255, 255)); pv.alpha_composite(ORIG, (0, 0)); pv.alpha_composite(img, (522, 0)); pv.save(T + 'hat1_pv.png')
# parâmetros finais em hatshop1_params.py:  python -c "import hatshop1 as h, hatshop1_params as q; h.monta(q.P).save(...)"
