# Logo "SEWAGE / FACTORY™" -> "FÁBRICA / DE ESGOTO™" (pôsteres 1 e 2 do esgoto; logo idêntico nos dois).
# Grade lógica girada 7° (sewage_grade). Linha 1: células grossas verdes (16 de altura). Linha 2: traço fino bege
# (13 de altura, fase vertical -0.4). Cada célula nova copia a textura de uma célula original da mesma linha.
import os, sys, numpy as np
from scipy import ndimage
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sewage_grade as g
def bm(txt): return np.array([[c == 'X' for c in l] for l in txt.strip().split()], bool)
L1 = {
 'F': bm("""XXXXXXXXX XXXXXXXXX XXXXXXXXX XXXXXXXXX XXXX..... XXXX..... XXXXXXX.. XXXXXXX.. XXXXXXX.. XXXXXXX..
           XXXX..... XXXX..... XXXX..... XXXX..... XXXX..... XXXX....."""),
 'B': bm("""XXXXXXXX.. XXXXXXXXX. XXXXXXXXXX XXXXXXXXXX XXXX..XXXX XXXX..XXXX XXXXXXXXX. XXXXXXXX.. XXXXXXXX.. XXXXXXXXX.
           XXXX..XXXX XXXX..XXXX XXXXXXXXXX XXXXXXXXXX XXXXXXXXX. XXXXXXXX.."""),
 'R': bm("""XXXXXXXX.. XXXXXXXXX. XXXXXXXXXX XXXXXXXXXX XXXX..XXXX XXXX..XXXX XXXXXXXXXX XXXXXXXXX. XXXXXXXX.. XXXXXXXXX.
           XXXX..XXXX XXXX..XXXX XXXX..XXXX XXXX..XXXX XXXX..XXXX XXXX..XXXX"""),
 'I': bm(" ".join(["XXXX"] * 16)),
 'C': bm("""..XXXXXXX .XXXXXXXX XXXXXXXXX XXXXXXXXX XXXX..... XXXX..... XXXX..... XXXX..... XXXX..... XXXX.....
           XXXX..... XXXX..... XXXXXXXXX XXXXXXXXX .XXXXXXXX ..XXXXXXX"""),
 'A': bm("""..XXXXXX.. .XXXXXXXX. XXXXXXXXXX XXXXXXXXXX XXXX..XXXX XXXX..XXXX XXXXXXXXXX XXXXXXXXXX XXXXXXXXXX XXXXXXXXXX
           XXXX..XXXX XXXX..XXXX XXXX..XXXX XXXX..XXXX XXXX..XXXX XXXX..XXXX"""),
}
AGUDO = bm("""....XXXX ...XXXX. ..XXXX.. .XXXX...""")      # 4 linhas acima da letra
L2 = {
 'D': bm("""XXXXX.. XX..XX. XX...XX XX...XX XX...XX XX...XX XX...XX XX...XX XX...XX XX...XX XX...XX XX..XX. XXXXX.."""),
 'E': bm("""XXXXXX XX.... XX.... XX.... XX.... XX.... XXXXXX XX.... XX.... XX.... XX.... XX.... XXXXXX"""),
 'S': bm("""..XXXX. .XX..XX XX..... XX..... XX..... .XX.... ..XXXX. ....XX. .....XX .....XX .....XX XX..XX. .XXXX.."""),
 'G': bm("""..XXXX. .XX..XX XX..... XX..... XX..... XX..... XX..XXX XX...XX XX...XX XX...XX XX...XX .XX..XX ..XXXX."""),
 'T': bm("""XXXXXX ..XX.. ..XX.. ..XX.. ..XX.. ..XX.. ..XX.. ..XX.. ..XX.. ..XX.. ..XX.. ..XX.. ..XX.."""),
 'O': bm("""..XXXX.. .XX..XX. XX....XX XX....XX XX....XX XX....XX XX....XX XX....XX XX....XX XX....XX XX....XX .XX..XX. ..XXXX.."""),
}
for d, h in ((L1, 16), (L2, 13)):
    for k, v in d.items(): assert v.shape[0] == h, (k, v.shape)
J1, J2 = 6, 27            # linha de topo das letras
I1, I2 = 13, 10           # coluna inicial
def compoe(txt, alf, h, sep, esp=4):
    cols = []
    for k, ch in enumerate(txt):
        if ch == ' ': cols.append(np.zeros((h, esp), bool)); continue
        cols.append(alf[ch])
        if k < len(txt) - 1 and txt[k + 1] != ' ': cols.append(np.zeros((h, sep), bool))
    return np.concatenate(cols, 1)
def caixas(txt, alf, h, sep, esp, j0, i0, J=46, I=100):
    m = np.zeros((J, I), bool); x = i0
    for k, ch in enumerate(txt):
        if ch == ' ': m[j0:j0 + h, x - 1:x + esp + 1] = True; x += esp; continue
        w = alf[ch].shape[1]; m[j0:j0 + h, x:x + w] = True; x += w
        if k < len(txt) - 1 and txt[k + 1] != ' ': x += sep
    return m
def mapas(J=46, I=100):
    n1 = np.zeros((J, I), bool); n2 = np.zeros((J, I), bool)
    m1 = compoe('FÁBRICA'.replace('Á', 'A'), L1, 16, 1); n1[J1:J1 + 16, I1:I1 + m1.shape[1]] = m1
    # acento: sobre o 2º glifo (Á) = depois de F(9)+1
    xa = I1 + 9 + 1 + 1; n1[J1 - 5:J1 - 1, xa:xa + AGUDO.shape[1]] |= AGUDO
    m2 = compoe('DE ESGOTO', L2, 13, 2, esp=5); n2[J2:J2 + 13, I2:I2 + m2.shape[1]] = m2
    return n1, n2, m1.shape[1], m2.shape[1]
def preto(fill, r):
    """contorno de r células + vãos fechados na vertical (como no original)."""
    k = np.ones((2 * r + 1, 2 * r + 1), bool)
    b = ndimage.binary_dilation(fill, k)
    acima = np.maximum.accumulate(fill, 0); abaixo = np.maximum.accumulate(fill[::-1], 0)[::-1]
    lin = fill.any(1)
    # fechamento vertical por coluna dentro da linha de texto
    b |= acima & abaixo
    return b
if __name__ == '__main__':
    n1, n2, w1, w2 = mapas()
    print('linha 1 colunas', I1, '->', I1 + w1 - 1, '| linha 2 colunas', I2, '->', I2 + w2 - 1)
    for j in range(0, 42):
        print('%2d' % j, ''.join('G' if n1[j, i] else ('T' if n2[j, i] else '.') for i in range(0, 100)))

D2 = -0.4                      # fase vertical da linha 2 (J = floor(jj - D2))
def old_masks():
    fr1 = np.load(os.path.join(g.RAIZ, 'extraido', 'sewage_celulas.npy'))
    fr2 = np.load(os.path.join(g.RAIZ, 'extraido', 'sewage_celulas_L2.npy'))
    G1 = fr1[..., 1] > 0.4; G1[:J1 - 1] = False; G1[J1 + 17:] = False; G1[:, :12] = False; G1[:, 82:] = False
    K1 = fr1[..., 3] > 0.5
    T2 = fr2[..., 2] > 0.3; T2[:25] = False; T2[42:] = False; T2[:, 84:] = False
    K2 = fr2[..., 3] > 0.5
    return fr1, fr2, G1, K1, T2, K2
def fonte_celula(alvo_mask, ref_mask, j, i):
    """célula de origem: mesma linha j, coluna mais próxima com ref; se a linha não tem, linha mais próxima."""
    for dj in (0, 1, -1, 2, -2, 3, -3, 4, 5, 6, 7, 8):
        jj = j + dj
        if 0 <= jj < ref_mask.shape[0]:
            cs = np.nonzero(ref_mask[jj])[0]
            if len(cs): return jj, cs[np.argmin(np.abs(cs - i))]
    return None
def renderiza(a, banda=None):
    H, W = a.shape[:2]
    jj, ii = g.para_celula((H, W))
    n1, n2, _, _ = mapas()
    fr1, fr2, G1, K1, T2, K2 = old_masks()
    cx1 = caixas('FABRICA', L1, 16, 1, 4, J1, I1); cx2 = caixas('DE ESGOTO', L2, 13, 2, 5, J2, I2)
    P1 = preto(n1, 1) | ndimage.binary_dilation(cx1, np.ones((3, 3), bool)); P2 = preto(n2, 1) | ndimage.binary_dilation(cx2, np.ones((3, 3), bool))
    # região antiga (letras + preto colado nelas) e nova, em células
    old1 = ndimage.binary_dilation(G1, np.ones((3, 3), bool)) & (G1 | K1) | (preto(G1, 1) & K1)
    old2 = ndimage.binary_dilation(T2, np.ones((5, 5), bool)) & (T2 | K2)
    Jc1 = np.floor(jj).astype(int); Jc2 = np.floor(jj - D2).astype(int); Ic = np.floor(ii).astype(int)
    fj1 = jj - Jc1; fj2 = jj - D2 - Jc2; fi = ii - Ic
    ok = (Jc1 >= 0) & (Jc1 < 46) & (Ic >= 0) & (Ic < 100) & (Jc2 >= 0) & (Jc2 < 46)
    Jc1c = np.clip(Jc1, 0, 45); Jc2c = np.clip(Jc2, 0, 45); Icc = np.clip(Ic, 0, 99)
    novo1 = ok & (n1 | P1)[Jc1c, Icc]; novo2 = ok & (n2 | P2)[Jc2c, Icc]
    velho = ok & (old1[Jc1c, Icc] | old2[Jc2c, Icc])
    branco = g.classe_px(a) == 4                       # TM fica
    out = a.copy()
    # 1) apagar o que era letra e não será coberto: difusão a partir dos vizinhos
    buraco = velho & ~novo1 & ~novo2 & ~branco
    buraco = ndimage.binary_dilation(buraco, iterations=1) & ~novo1 & ~novo2 & ~branco
    conhecido = ~buraco
    est = out.copy(); est[buraco] = 0
    _, (by, bx) = ndimage.distance_transform_edt(branco, return_indices=True); est[branco] = est[by[branco], bx[branco]]
    buraco_d = buraco | branco
    Kd = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], float) / 4
    ys, xs = np.nonzero(buraco)
    if len(ys):
        y0, y1, x0, x1 = max(ys.min() - 3, 0), ys.max() + 4, max(xs.min() - 3, 0), xs.max() + 4
        sub = est[y0:y1, x0:x1]; b = buraco[y0:y1, x0:x1]; b2 = buraco_d[y0:y1, x0:x1]
        _, (iy, ix) = ndimage.distance_transform_edt(b2, return_indices=True); sub[b] = sub[iy[b], ix[b]]
        for _ in range(300):
            for c in range(3):
                v = ndimage.convolve(sub[..., c], Kd, mode='nearest'); sub[..., c] = np.where(b, v, sub[..., c])
        est[y0:y1, x0:x1] = sub
    out[buraco] = est[buraco]
    # 2) desenhar: para cada pixel novo, pegar o pixel correspondente numa célula de origem
    cache = {}
    def pinta(mask_px, Jc, fj, mapa_fill, ref_fill, ref_preto, dj_off):
        ys, xs = np.nonzero(mask_px)
        for y, x in zip(ys, xs):
            j, i = Jc[y, x], Ic[y, x]
            eh_fill = mapa_fill[j, i]
            chave = (eh_fill, j, i, id(ref_fill))
            if chave not in cache: cache[chave] = fonte_celula(None, ref_fill if eh_fill else ref_preto, j, i)
            src = cache[chave]
            if src is None: continue
            sj, si = src
            r, c = g.de_celula(sj + min(max(fj[y, x], 0.18), 0.82) + dj_off, si + min(max(fi[y, x], 0.18), 0.82), (H, W))
            r = int(round(r - 0.5)); c = int(round(c - 0.5))
            if 0 <= r < H and 0 <= c < W: out[y, x] = a[r, c]
    # fontes: só células bem cheias (sem borda preta); linha 1 restrita às linhas das letras
    S1 = (fr1[..., 1] > 0.9); S1[:J1] = False; S1[J1 + 16:] = False; S1[:, :12] = False; S1[:, 82:] = False
    S2 = (fr2[..., 2] > 0.7); S2[:25] = False; S2[42:] = False; S2[:, 84:] = False
    SK1 = fr1[..., 3] > 0.95; SK2 = fr2[..., 3] > 0.95
    pinta(novo2 & ~branco, Jc2c, fj2, n2, S2, SK2, D2)
    pinta(novo1 & ~branco, Jc1c, fj1, n1, S1, SK1, 0)
    # verde: degradê vertical (mediana por décimo de célula) em vez de textura copiada
    Jo = np.floor(jj).astype(int); Io = np.floor(ii).astype(int)
    okp = (Jo >= 0) & (Jo < 46) & (Io >= 0) & (Io < 100)
    fonte_v = okp & S1[np.clip(Jo, 0, 45), np.clip(Io, 0, 99)] & (g.classe_px(a) == 1)
    bins = np.floor(jj * 10).astype(int)
    tab = {}
    for b in np.unique(bins[fonte_v]): tab[b] = np.median(a[fonte_v & (bins == b)], 0)
    ks = np.array(sorted(tab)); vs = np.array([tab[k] for k in ks])
    alvo = novo1 & n1[Jc1c, Icc] & ~branco
    bb = np.clip(bins[alvo], ks.min(), ks.max())
    out[alvo] = np.stack([np.interp(bb, ks, vs[:, c]) for c in range(3)], -1)
    return out
