# TOWER Exit Sign: "PROBABLY / THE EXIT?" -> "PROVÁVEL / SAÍDA?"
# Letras novas montadas com pedaços das letras da própria placa (mesma fonte):
# V = A virado sem barra, S = E + E girado 180°, D = esquerda do B + direita do O, acentos 2 px nativos.
import os, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
im = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'exit.png')).convert('RGBA')
a = np.array(im); W = a[..., :3].sum(-1) > 600
L1, L2 = slice(84, 116), slice(132, 164)
def pega(lin, x0, x1):
    m = W[lin, x0:x1].copy(); cols = np.nonzero(m.any(0))[0]; return m[:, cols.min():cols.max() + 1]
P = pega(L1, 32, 55); R = pega(L1, 55, 80); O = pega(L1, 82, 108); Bq = pega(L1, 110, 133); A = pega(L1, 136, 162)
L = pega(L1, 189, 209)   # L termina na col 208; o braço do Y invade o alto: fica só o componente da haste
_lab, _n = ndimage.label(L); L = _lab == _lab[31, 0]
E = pega(L2, 81, 102); I = pega(L2, 168, 179); Q = pega(L2, 209, 232)
# V
V = A[::-1].copy(); V[8:13] = V[13]
# S
top = E[0:15]; wt = np.nonzero(top.any(0))[0].max() + 1; top = top[:, :wt]
S = np.zeros((32, wt), bool); S[0:15] = top; S[15:18] = True; S[17:32] = top[::-1, ::-1][0:15]
# D
D = O.copy(); D[0:6, :8] = Bq[0:6, :8]; D[26:, :8] = Bq[26:, :8]   # só os cantos retos do B
def acento(m, h=9):
    w = m.shape[1]; c = w // 2; out = np.zeros((h + m.shape[0], w), bool); out[h:] = m
    out[0:3, c - 1:c + 5] = True; out[3:6, c - 4:c + 2] = True   # traço agudo (2 px nativos)
    return out
AA = acento(A); II = acento(I)
def linha(glifos, gap):
    larg = sum(g.shape[1] for g in glifos) + gap * (len(glifos) - 1); hmax = max(g.shape[0] for g in glifos)
    m = np.zeros((hmax, larg), bool); x = 0
    for g in glifos: m[hmax - g.shape[0]:, x:x + g.shape[1]] |= g; x += g.shape[1] + gap
    return m
def monta():
    out = a.copy()
    area = (slice(60, 176), slice(18, 240))
    sub = out[area]; txt = W[area] | (sub[..., 0] == 41)
    sub[txt] = (46, 168, 107, 255)
    novo = np.zeros(W.shape, bool)
    m1 = linha([P, R, O, V, AA, V, E, L], 2); m2 = linha([S, A, II, D, A, Q], 3)
    x1 = 29; novo[116 - m1.shape[0]:116, x1:x1 + m1.shape[1]] = m1
    novo[164 - m2.shape[0]:164, 27:27 + m2.shape[1]] = m2
    assert x1 + m1.shape[1] < 240, x1 + m1.shape[1]
    borda = ndimage.binary_dilation(novo, np.ones((5, 5), bool)) & ~novo
    faixa = np.zeros_like(novo); faixa[L1] = True; faixa[L2] = True
    borda &= faixa
    out[borda] = (41, 170, 107, 255); out[novo] = (255, 255, 255, 255)
    return Image.fromarray(out), m1.shape[1] + x1
if __name__ == '__main__':
    img, fim = monta(); print('linha 1 termina em', fim)
    img.save(os.path.join(RAIZ, 'texturas', 'pt', 'tower_exit_sign.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (512, 520)); pv.paste(im, (0, 0)); pv.paste(img, (0, 260)); pv.crop((0, 40, 512, 480)).resize((1024, 880), Image.NEAREST).save(T + 'exit_pv.png')
