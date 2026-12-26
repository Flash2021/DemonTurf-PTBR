# Logo "SUPER MEGA DEMON SOCCER GOLF DELUXE" -> "SUPER MEGA / FUTEGOLFE / DEMONÍACO / DELUXE" (nome usado na UI).
# Linhas inline (SUPER MEGA, DELUXE) = recortes originais. Linhas cheias com as letras cheias originais
# (D E M O N C) + letras inline com a linha branca preenchida (F U G L A) + T e I montados. Tudo a 85%.
import os, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'dsg_logo.png')).convert('RGBA')
a = np.array(ORIG); B = a[..., 3] > 0; H, W = B.shape
def corta(x0, x1, y0, y1, comp=False):
    m = B[y0:y1, x0:x1].copy()
    if comp:   # só o componente maior (e o que estiver dentro dele)
        lab, n = ndimage.label(m); big = max(range(1, n + 1), key=lambda i: (lab == i).sum())
        m = ndimage.binary_fill_holes(lab == big) & m
    ys = np.nonzero(m.any(1))[0]; xs = np.nonzero(m.any(0))[0]
    return m[:, xs.min():xs.max() + 1]
def cheia(m): return ndimage.binary_closing(np.pad(m, 3), np.ones((3, 3)), iterations=1)[3:-3, 3:-3]
L2 = (58, 119); L3 = (119, 178); L1 = (0, 58)
D = corta(10, 52, *L2); E = corta(57, 85, *L2); M = corta(89, 139, *L2); O = corta(144, 194, *L2); N = corta(198, 238, *L2)
Cc = corta(340, 386, *L2, comp=True)
U = cheia(corta(94, 134, *L1)); G = cheia(corta(51, 98, *L3)); Lh = cheia(corta(156, 184, *L3)); F = cheia(corta(187, 215, *L3))
# A da linha 1: separa do G de MEGA pela coluna de menor preto
ga = B[L1[0]:L1[1], 356:449]; cols = ga.sum(0); cut = 30 + int(np.argmin(cols[30:60]))
A = cheia(corta(356 + cut, 449, *L1))
# haste (do L cheio) e T
xs_st = np.nonzero(Lh[Lh.shape[0] // 3])[0]; w_st = xs_st.max() - xs_st.min() + 1
haste = Lh[:, xs_st.min():xs_st.max() + 1].copy()
for y in range(Lh.shape[0]): haste[y] = Lh[Lh.shape[0] // 3, xs_st.min():xs_st.max() + 1]   # haste reta
rows_bar = np.nonzero(F[:, w_st + 2])[0]; rows_bar = rows_bar[rows_bar < F.shape[0] // 2]
braco = F[:, w_st:]; braco = braco & (np.arange(F.shape[0])[:, None] <= rows_bar.max())
Wt = 2 * braco.shape[1] + w_st
T = np.zeros((F.shape[0], Wt), bool)
T[:, braco.shape[1]:braco.shape[1] + w_st] = haste[:F.shape[0]]
T[:, braco.shape[1] + w_st:] |= braco; T[:, :braco.shape[1]] |= braco[:, ::-1]
# Í: haste da altura das letras + acento inclinado acima (13 px, separado 3 px)
hI = E.shape[0] + 14; I = np.zeros((hI, w_st + 8), bool)
I[14:, 4:4 + w_st] = True
for y in range(0, 11):
    x0 = 8 + int((10 - y) * 0.7); I[y, x0:x0 + 10] = True
def linha(glifos, gap=5):
    h = max(g.shape[0] for g in glifos); w = sum(g.shape[1] for g in glifos) + gap * (len(glifos) - 1)
    m = np.zeros((h, w), bool); x = 0
    for g in glifos: m[h - g.shape[0]:, x:x + g.shape[1]] |= g; x += g.shape[1] + gap
    return m
SUPER = corta(55, 456, *L1); DELUXE = corta(230, 460, *L3)
FUTE = linha([F, U, T, E, G, O, Lh, F, E]); DEMO = linha([D, E, M, O, N, I, A, Cc, O])
def monta(esc=0.82, gaps=(4, 3, 5), y0=0):
    out = a.copy(); out[:200] = 0
    y = y0
    for i, m in enumerate([SUPER, FUTE, DEMO, DELUXE]):
        z = ndimage.zoom(m.astype(float), esc, order=1) > 0.5
        x = (W - z.shape[1]) // 2
        out[y:y + z.shape[0], x:x + z.shape[1]][z] = (0, 0, 0, 255)
        y += z.shape[0] + (gaps[i] if i < 3 else 0)
    return Image.fromarray(out), y
if __name__ == '__main__':
    img, fim = monta(); print('texto termina em y', fim)
    img.save(os.path.join(RAIZ, 'texturas', 'pt', 'dsg_logo.png'))
    T_ = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (1034, 300), (255, 255, 255, 255)); pv.alpha_composite(ORIG.crop((0, 0, 512, 300)), (0, 0)); pv.alpha_composite(img.crop((0, 0, 512, 300)), (522, 0)); pv.save(T_ + 'dsg_pv.png')
