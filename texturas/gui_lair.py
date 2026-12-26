# Atlas GUI "DO NOT / ENTER / MY LAIR" -> "FORA DO / MEU / COVIL" (mesmo sentido: não entre), letras do próprio cartaz.
# F = E sem braço de baixo; U = O sem topo com laterais esticadas; C = O com corte à direita; V = braços do Y esticados.
# Contorno original nas letras intactas; nas montadas, vermelho dilatado 5 px. Sombra preta alfa 209 deslocada (6,8).
import os, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'gui_lair.png')).convert('RGBA')
a = np.array(ORIG).astype(int); H, W = a.shape[:2]
sol = a[..., 3] == 255; red = sol & (a[..., 0] > 100)
lab, n = ndimage.label(red)
_, (iy, ix) = ndimage.distance_transform_edt(~red, return_indices=True); dono = lab[iy, ix]
def disco(r):
    k = int(np.ceil(r)); y, x = np.ogrid[-k:k + 1, -k:k + 1]; return x * x + y * y <= r * r
def comp(i):
    r = lab == i; s = sol & (dono == i) & ndimage.binary_dilation(r, iterations=9)
    ys, xs = np.nonzero(s); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return r[y0:y1, x0:x1], s[y0:y1, x0:x1]
def novo(r): r = ndimage.binary_opening(r, disco(2)); return r, ndimage.binary_dilation(np.pad(r, 6), disco(5))[6:-6, 6:-6] | r if False else (np.pad(r, 6), ndimage.binary_dilation(np.pad(r, 6), disco(5)))
def novo(r):
    r = ndimage.binary_opening(np.pad(r, 6), disco(2)); return r, ndimage.binary_dilation(r, disco(5))
D = comp(5); O = comp(1); N = comp(4); E = comp(10); E2 = comp(7); R = comp(6); M = comp(14); Y = comp(11); L = comp(13); A = comp(15); I = comp(16)
# F
r = E[0].copy(); h, w = r.shape; YY, XX = np.mgrid[0:h, 0:w]
xs_st = np.nonzero(r[h // 2])[0]; st_r = xs_st[0] + 16
r[(YY > h * 0.70) & (XX > st_r)] = False; F = novo(r)
# U
r = O[0].copy(); h, w = r.shape; c = int(h * 0.5)
for y in range(0, c): r[y] = r[c]
U = novo(r)
# C
r = O[0].copy(); h, w = r.shape; YY, XX = np.mgrid[0:h, 0:w]
r[(XX > w * 0.55) & (np.abs(YY - h * 0.5) < h * 0.17)] = False; C = novo(r)
# V: braços do Y (até a junção) esticados para a altura do O grande
r = Y[0]; h, w = r.shape
jun = 37   # os braços se juntam em ponta até a linha 36 (depois vem a haste)
bracos = r[:jun]; ys_ = np.nonzero(bracos.any(1))[0]; bracos = bracos[ys_.min():]
V = novo(ndimage.zoom(bracos.astype(float), (O[0].shape[0] * 1.0 / bracos.shape[0], 1), order=1) > 0.5)
I = novo(ndimage.binary_dilation(np.pad(I[0], 2), disco(1.5)))
def escala(g, alt):
    f = alt / g[0].shape[0]
    return tuple(ndimage.zoom(m.astype(float), f, order=1) > 0.5 for m in g)
def monta(linhas=((('F', 'O', 'R', 'A', ' ', 'D', 'O'), 50, 6), (('M', 'E', 'U'), 72, 74), (('C', 'O', 'V', 'I', 'L'), 62, 168)), gap=3):
    G = {'F': F, 'O': O, 'R': R, 'A': A, 'D': D, 'M': M, 'E': E2, 'U': U, 'C': C, 'V': V, 'I': I, 'L': L}
    Rm = np.zeros((H, W), bool); Sm = np.zeros((H, W), bool)
    for letras, alt, ytop in linhas:
        gl = [None if ch == ' ' else escala(G[ch], alt) for ch in letras]
        larg = sum(18 if g is None else g[1].shape[1] for g in gl) + gap * (len(gl) - 1)
        x = (W - larg) // 2
        for g in gl:
            if g is None: x += 18 + gap; continue
            r_, s_ = g; hh, ww = s_.shape; y = ytop + (alt - hh) // 2
            ya, xa = max(0, y), max(0, x)
            Rm[ya:y + hh, xa:x + ww] |= r_[ya - y:H - y, xa - x:W - x][:min(hh, H - y) - (ya - y), :min(ww, W - x) - (xa - x)]
            Sm[ya:y + hh, xa:x + ww] |= s_[ya - y:H - y, xa - x:W - x][:min(hh, H - y) - (ya - y), :min(ww, W - x) - (xa - x)]
            x += ww + gap
    out = np.zeros((H, W, 4), np.uint8)
    sh = np.zeros_like(Sm); sh[8:, 6:] = Sm[:-8, :-6]; sh &= ~Sm
    out[sh] = (0, 0, 0, 209); out[Sm] = (7, 6, 6, 255); out[Rm] = (183, 49, 49, 255)
    return Image.fromarray(out), larg
if __name__ == '__main__':
    img, _ = monta(); img.save(os.path.join(RAIZ, 'texturas', 'pt', 'gui_lair.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (712, 250), (255, 0, 255, 255)); pv.alpha_composite(ORIG, (0, 0)); pv.alpha_composite(img, (366, 0)); pv.resize((1424, 500), Image.NEAREST).save(T + 'lair_pv.png')
