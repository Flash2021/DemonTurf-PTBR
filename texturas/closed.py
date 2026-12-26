# "CLOSED" -> "FECHADO" (letreiro de pincel, letras soltas subindo em diagonal).
# Vermelho das letras originais; F = E sem o braço de baixo; H = 2 hastes do L + braço do meio do E;
# A = 2 hastes do L inclinadas + barra. Contorno preto = vermelho dilatado 5 px (igual ao original, IoU 0,95).
import os, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'closed.png')).convert('RGBA')
a = np.array(ORIG).astype(int); H, W = a.shape[:2]
sol = a[..., 3] > 0; red = sol & (a[..., 0] > 100)
lab, n = ndimage.label(sol)
def disco(r):
    k = int(np.ceil(r)); y, x = np.ogrid[-k:k + 1, -k:k + 1]; return x * x + y * y <= r * r
def letra(cx):
    i = min(range(1, n + 1), key=lambda i: abs(np.nonzero(lab == i)[1].mean() - cx))
    m = red & (lab == i); ys, xs = np.nonzero(m)
    return m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
C = letra(30); L = letra(103); O = letra(197); S = letra(292); E = letra(373); D = letra(473)
def bordas(m):
    xl = np.full(m.shape[0], -1); xr = np.full(m.shape[0], -1)
    for y in range(m.shape[0]):
        xs = np.nonzero(m[y])[0]
        if len(xs): xl[y] = xs[0]; xr[y] = xs[-1]
    return xl, xr
# haste do L: até 22 px a partir da borda esquerda, sem o pé
xl, _ = bordas(L); Y, X = np.mgrid[0:L.shape[0], 0:L.shape[1]]
haste = L & (X < xl[:, None] + 22)
ys = np.nonzero(haste.any(1))[0]; haste = haste[ys.min():ys.max() + 1]; xs = np.nonzero(haste.any(0))[0]; haste = haste[:, xs.min():xs.max() + 1]
# braço do meio do E (y 80..102 na textura = 44..66 no recorte do E, que começa em y=36)
E_y0 = 36 + 6
xlE, _ = bordas(E)
Ye, Xe = np.mgrid[0:E.shape[0], 0:E.shape[1]]
braco = E & (Ye >= 82 - 36) & (Ye <= 102 - 36) & (Xe >= xlE[:, None] + 18)
ys = np.nonzero(braco.any(1))[0]; xs = np.nonzero(braco.any(0))[0]; braco = braco[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
# F: E até y=114 (textura) + haste continuando com 20 px de largura até o fim do E, ponta arredondada
F = E.copy(); corte = 114 - 36
for y in range(corte, E.shape[0]):
    F[y] = False
    if xlE[y] >= 0:
        fim = E.shape[0] - 1 - y; w = 20 if fim > 6 else int(20 - (6 - fim) * 2.5)
        x0 = xlE[y] + (20 - w) // 2; F[y, x0:x0 + w] = True
F = ndimage.binary_opening(F, disco(3))
def caixa(h, w): return np.zeros((h, w), bool)
def cola(dst, src, y, x):
    hs, ws = src.shape; dst[y:y + hs, x:x + ws] |= src
# H
hh, hw = haste.shape; Hm = caixa(hh + 4, hw + 52)
cola(Hm, haste, 0, 0); cola(Hm, haste, 4, 50)        # a 2ª haste um pouco mais baixa, como à mão
b = ndimage.zoom(braco.astype(float), (1, (50 + 6) / braco.shape[1]), order=1) > 0.5
cola(Hm, b, hh // 2 - b.shape[0] // 2, hw // 2)
# A: hastes inclinadas ±17° unidas no topo + barra
def gira(m, ang): return ndimage.rotate(m.astype(float), ang, order=1, reshape=True) > 0.5
e1 = gira(haste, -17); e2 = gira(haste, 17)
Am = caixa(max(e1.shape[0], e2.shape[0]) + 4, e1.shape[1] + e2.shape[1])
cola(Am, e1, 0, 0); cola(Am, e2, 0, e1.shape[1] - 26)
xs = np.nonzero(Am.any(0))[0]; Am = Am[:, xs.min():xs.max() + 1]
bb = ndimage.zoom(braco.astype(float), (0.85, (Am.shape[1] * 0.45) / braco.shape[1]), order=1) > 0.5
cola(Am, bb, int(Am.shape[0] * 0.58), (Am.shape[1] - bb.shape[1]) // 2)
Am = ndimage.binary_closing(Am, disco(4))
GLIFOS = [F, E, C, Hm, Am, D, O]
# centros originais (pela linha C..D) e escala
c0 = np.array([38, 186.0]); c1 = np.array([468, 66.0])
def monta(esc=0.81):
    R = np.zeros((H, W), bool)
    for i, g in enumerate(GLIFOS):
        g2 = ndimage.zoom(g.astype(float), esc, order=1) > 0.5
        c = c0 + (c1 - c0) * i / (len(GLIFOS) - 1)
        y = int(round(c[1] - g2.shape[0] / 2)); x = int(round(c[0] - g2.shape[1] / 2))
        y = max(0, min(H - g2.shape[0], y)); x = max(0, min(W - g2.shape[1], x))
        R[y:y + g2.shape[0], x:x + g2.shape[1]] |= g2
    S_ = ndimage.binary_dilation(R, disco(5 * 0.95))
    out = np.zeros((H, W, 4), np.uint8); out[S_] = (0, 0, 0, 255); out[R] = (194, 40, 40, 255)
    # margens: nada pode encostar na borda da textura
    return Image.fromarray(out), (S_[:, :3].any() or S_[:, -3:].any() or S_[:3].any())
if __name__ == '__main__':
    img, encosta = monta(); print('encosta na borda:', encosta)
    img.save(os.path.join(RAIZ, 'texturas', 'pt', 'closed.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (512, 510), (255, 0, 255, 255)); pv.alpha_composite(ORIG.crop((0, 0, 512, 250)), (0, 0)); pv.alpha_composite(img.crop((0, 0, 512, 250)), (0, 260))
    pv.resize((1024, 1020), Image.NEAREST).save(T + 'closed_pv.png')
