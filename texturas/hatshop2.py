# Hat Shop 2: textos pretos à mão -> PT (GochiHand sem suavização). "30% OFF / 60% OFF" ficam (uso comum no Brasil).
import os, sys, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(RAIZ, 'ferramentas'))
from letreiro import mascara_texto, disco
GH = os.path.join(RAIZ, 'extraido', 'fontes', 'GochiHand-Regular.ttf')
ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'hatshop2.png')).convert('RGBA')
a = np.array(ORIG); H, W = a.shape[:2]
lab, n = ndimage.label(a[..., 3] > 0)
apaga = np.zeros((H, W), bool)
for i in range(1, n + 1):
    ys, xs = np.nonzero(lab == i)
    if ys.max() < 120 or ys.min() > 420: apaga |= lab == i
P = dict(l1=('Tudo com desconto', (250, 80), -3, 50), l2=('permanente:', (254, 112), -2, 44), l3=('Por favor, compre algo?!', (256, 466), 1, 44), g=0)
def monta(p=P):
    out = a.copy(); out[apaga] = 0
    m = np.zeros((H, W), bool)
    for k in ('l1', 'l2', 'l3'):
        txt, xy, ang, t = p[k]; m |= mascara_texto(txt, GH, t, W, H, xy, ang=ang, anchor='ms')
    if p['g']: m = ndimage.binary_dilation(m, disco(p['g']))
    out[m] = (0, 0, 0, 255)
    return Image.fromarray(out)
if __name__ == '__main__':
    img = monta(); img.save(os.path.join(RAIZ, 'texturas', 'pt', 'hatshop2.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (1034, 512), (255, 255, 255, 255)); pv.alpha_composite(ORIG, (0, 0)); pv.alpha_composite(img, (522, 0)); pv.save(T + 'hat2_pv.png')
