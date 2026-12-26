# Estilo das letras do pôster RESIST: face com degradê por linha G(y), contorno preto, extrusão preta na direção V,
# face lateral escura dentro dos vãos, sombra 50% deslocada.
import os, sys, numpy as np
from scipy import ndimage
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resist_fundo import A
def disco(r):
    k = int(np.ceil(r)); y, x = np.ogrid[-k:k + 1, -k:k + 1]; return x * x + y * y <= r * r
FACE = (A[..., 0] > 140) & (A[..., 1] < 100) & (A[..., 2] < 110)
# degradê global por linha: mediana da face em cada linha
G = np.zeros((1024, 3))
for y in range(1024):
    v = A[y][FACE[y]]
    G[y] = np.median(v, 0) if len(v) > 20 else np.nan
ok = ~np.isnan(G[:, 0]); ys = np.nonzero(ok)[0]
for c in range(3): G[:, c] = np.interp(np.arange(1024), ys, G[ys, c])
def desloca(m, dx, dy):
    o = np.zeros_like(m); H, W = m.shape
    o[max(dy, 0):H + min(dy, 0), max(dx, 0):W + min(dx, 0)] = m[max(-dy, 0):H - max(dy, 0), max(-dx, 0):W - max(dx, 0)]
    return o
def render(F, V=(6, 13), r=7.0, SH=(5, 5), lado=0.83):
    """F: máscara da face. Retorna (rgb, opaco, sombra)."""
    D = disco(r); n = max(abs(V[0]), abs(V[1]))
    preto = np.zeros_like(F)
    for t in range(n + 1):
        preto |= desloca(ndimage.binary_dilation(F, D), int(round(V[0] * t / n)), int(round(V[1] * t / n)))
    Fv = desloca(F, *V)
    lateral = Fv & ~ndimage.binary_dilation(F, D)
    abaixo = np.zeros_like(F)
    for k in range(1, 16): abaixo |= desloca(F, 0, -k)
    lateral &= abaixo          # só nos vãos (há face logo abaixo)
    rgb = np.zeros(F.shape + (3,))
    yy = np.arange(F.shape[0])[:, None] * np.ones(F.shape[1])[None]
    src = np.clip(yy - V[1], 0, 1023).astype(int)
    rgb[lateral] = G[src[lateral]] * lado
    rgb[F] = G[yy[F].astype(int)]
    opaco = preto | F
    sombra = desloca(opaco, *SH) & ~opaco
    return rgb, opaco, sombra
