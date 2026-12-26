# Pôster "RESIST!" -> "RESISTA!": letras originais recortadas (com contorno, extrusão e sombra), condensadas na horizontal,
# "A" desenhado no mesmo estilo (resist_estilo), fundo de raios refeito (resist_fundo) + correção do brilho das garras.
import os, sys, numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import resist_fundo as fu, resist_estilo as es
RAIZ = fu.RAIZ; A = fu.A.astype(float); H, W = A.shape[:2]
lab, n = ndimage.label(es.FACE)
FAIXAS = {'R': (100, 232), 'E': (250, 362), 'S1': (385, 508), 'I': (532, 572), 'S2': (602, 725), 'T': (735, 856), '!': (883, 923)}
ORDEM = ['R', 'E', 'S1', 'I', 'S2', 'T', '!']
V, RC, SH = (3, 12), 7.5, (5, 5)
def face(x0, x1):
    m = np.zeros((H, W), bool)
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i)
        if len(xs) > 150 and xs.min() >= x0 - 2 and xs.max() <= x1 + 2 and ys.min() > 740: m |= lab == i
    return m
BG, _ = fu.modelo()
def eh_fundo(px, mod):
    return (np.abs(px - mod).sum(-1) < 10)
def recorta(k):
    F = face(*FAIXAS[k]); rgb, op, sh = es.render(F, V, RC, SH)
    bloco = ndimage.binary_dilation(op, iterations=3)
    # sombra original = fundo escurecido (~0.4-0.5)
    sombra_o = ndimage.binary_dilation(sh, iterations=2) & ~op & (A.sum(-1) < 60) & (A.sum(-1) > 8) & ~eh_fundo(A, BG)
    opaco = bloco & ~eh_fundo(A, BG) & ~sombra_o & ~((A[..., 0] > 150) & (A[..., 1] > 120))   # sem amarelo da garra
    opaco = ndimage.binary_fill_holes(opaco) & bloco & ~eh_fundo(A, BG) & ~sombra_o | (opaco)
    return F, opaco, sombra_o
if __name__ == '__main__' and len(sys.argv) == 1:
    tot = 0
    for k in ORDEM:
        F, op, so = recorta(k); ys, xs = np.nonzero(op)
        print(k, 'face', F.sum(), 'opaco x', xs.min(), xs.max(), 'y', ys.min(), ys.max(), 'sombra', so.sum())

from PIL import ImageDraw
def face_A(x0, y0, Wd=118, Hd=118, perna=36, topo=32, b0=0.57, b1=0.74):
    """Máscara (H,W) da face do A em (x0,y0), sem condensar."""
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
    s = (Wd / 2 - topo / 2) / Hd          # dx por dy da perna
    d.polygon([(x0, y0 + Hd), (x0 + Wd / 2 - topo / 2, y0), (x0 + Wd / 2 + topo / 2, y0), (x0 + Wd, y0 + Hd)], fill=255)
    # interior: entre as bordas internas das pernas
    def xi_esq(y): return x0 + perna + s * (y0 + Hd - y)
    def xi_dir(y): return x0 + Wd - perna - s * (y0 + Hd - y)
    ya = y0 + Hd - (Wd - 2 * perna) / (2 * s)     # onde as bordas internas se encontram
    yb0 = y0 + b0 * Hd; yb1 = y0 + b1 * Hd
    if ya < yb0: d.polygon([(xi_esq(ya), ya), (xi_esq(yb0), yb0), (xi_dir(yb0), yb0)], fill=0)
    d.polygon([(xi_esq(yb1), yb1), (xi_esq(y0 + Hd), y0 + Hd + 1), (xi_dir(y0 + Hd), y0 + Hd + 1), (xi_dir(yb1), yb1)], fill=0)
    return np.array(im) > 127, ya, yb0
def condensa(rgb, op, so, x_esq, s):
    """Condensa na horizontal em torno de x_esq; devolve arrays do tamanho da imagem."""
    xs = np.arange(W)
    src = x_esq + (xs - x_esq) / s           # amostragem inversa
    i0 = np.clip(np.floor(src).astype(int), 0, W - 1); i1 = np.clip(i0 + 1, 0, W - 1); t = (src - np.floor(src))[None, :]
    def amostra(m): return m[:, i0] * (1 - t) + m[:, i1] * t
    r = np.stack([amostra(rgb[..., c]) for c in range(3)], -1)
    o = amostra(op.astype(float)); w = amostra(so.astype(float))
    ok = (src >= 0) & (src < W - 1)
    o[:, ~ok] = 0; w[:, ~ok] = 0
    return r, o, w
def desloca_x(arrs, dx):
    out = []
    for m in arrs:
        o = np.zeros_like(m)
        if dx >= 0: o[:, dx:] = m[:, :W - dx]
        else: o[:, :W + dx] = m[:, -dx:]
        out.append(o)
    return out
def fundo(zona):
    y0, y1 = 735, 975
    conhecido = ~zona & ~((A[..., 0] > 150) & (A[..., 1] > 100)) & (A.sum(-1) > 15)
    conhecido[:y0] = False; conhecido[y1:] = False
    dif = A - BG
    sub = slice(y0 - 2, y1 + 2)
    d = dif[sub].copy(); k = conhecido[sub]; z = zona[sub]
    d[~k] = 0
    # difusão só nos pixels desconhecidos (multi-escala p/ convergir rápido)
    K = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], float) / 4
    for it in range(1500):
        for c in range(3):
            v = ndimage.convolve(d[..., c], K, mode='nearest'); d[..., c] = np.where(k, dif[sub][..., c], v)
    out = A.copy(); rec = BG[sub] + d
    out[sub][z] = rec[z]
    o2 = out[sub]; o2[z] = rec[z]; out[sub] = o2
    return out
KERN = {('T', 'A'): -22}
def monta(gap=4, xA=None):
    blocos = {}
    for k in ORDEM:
        F, op, so = recorta(k); rgb = A.copy(); blocos[k] = (rgb, op, so)
    zona = np.zeros((H, W), bool)
    for k in ORDEM: zona |= blocos[k][1] | blocos[k][2]
    zona = ndimage.binary_dilation(zona, iterations=2)
    # A: face em espaço não condensado, entre o T e a exclamação
    FA, ya, yb0 = face_A(30, 784)
    rA, oA, sA = es.render(FA, V, RC, SH)
    rA = rA.copy()
    larg = {}
    for k in ORDEM:
        xs = np.nonzero(blocos[k][1].any(0))[0]; larg[k] = (xs.min(), xs.max())
    xsA = np.nonzero(oA.any(0))[0]; larg['A'] = (xsA.min(), xsA.max())
    seq = ['R', 'E', 'S1', 'I', 'S2', 'T', 'A', '!']
    esq0 = larg['R'][0]; dir0 = larg['!'][1]
    soma = sum(larg[k][1] - larg[k][0] + 1 for k in seq)
    gaps = [gap + KERN.get((a, b), 0) for a, b in zip(seq, seq[1:])]
    s = (dir0 - esq0 + 1 - sum(gaps)) / soma
    out = fundo(zona)
    camadas = []; x = esq0
    for j, k in enumerate(seq):
        if k == 'A': rgb, op, so = rA, oA, sA
        else: rgb, op, so = blocos[k]
        x_esq = larg[k][0]
        r, o, w = condensa(rgb, op, so, x_esq, s)
        dx = int(round(x - x_esq)); r, o, w = desloca_x([r, o, w], dx)
        camadas.append((k, r, o, w)); x += (larg[k][1] - larg[k][0] + 1) * s + (gaps[j] if j < len(gaps) else 0)
    for k, r, o, w in camadas:
        w = np.clip(w - o, 0, 1); out *= (1 - 0.5 * w[..., None])
    for k, r, o, w in camadas:
        out = out * (1 - o[..., None]) + r * o[..., None]
    return Image.fromarray(np.clip(out, 0, 255).round().astype(np.uint8)).convert('RGBA'), s
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'monta':
    img, s = monta(); print('condensação', round(s, 3))
    img.save(os.path.join(RAIZ, 'texturas', 'pt', 'resist.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    o = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'resist.png')).convert('RGBA')
    pv = Image.new('RGBA', (1024, 500)); pv.paste(o.crop((0, 720, 1024, 970)), (0, 0)); pv.paste(img.crop((0, 720, 1024, 970)), (0, 250)); pv.save(T + 'resist_pv.png')
