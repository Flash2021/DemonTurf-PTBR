# Grade lógica do logo SEWAGE FACTORY (pôsteres 1 e 2 do esgoto): o logo está girado 7° (anti-horário).
import os, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
TH = 7.0
def carrega(n): return np.array(Image.open(os.path.join(RAIZ, 'texturas', 'orig', n)).convert('RGB')).astype(float)
def gira(img, th, order=1):
    """Gira em torno do centro, mesmo canvas. th>0 = anti-horário (como ndimage.rotate)."""
    H, W = img.shape[:2]; c = np.array([(H - 1) / 2, (W - 1) / 2]); t = np.radians(th)
    # coordenada de saída (r,c) -> entrada: rotação inversa
    M = np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]])
    off = c - M @ c
    if img.ndim == 2: return ndimage.affine_transform(img, M, offset=off, order=order, mode='nearest')
    return np.stack([ndimage.affine_transform(img[..., k], M, offset=off, order=order, mode='nearest') for k in range(img.shape[2])], -1)

P, FX, FY = 5.725, 0.6, 5.32
def matriz(th=-7.0, shape=(527, 996)):
    H, W = shape; c = np.array([(H - 1) / 2, (W - 1) / 2]); t = np.radians(th)
    M = np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]]); off = c - M @ c
    return M, off
def para_celula(shape=(527, 996)):
    """Para cada pixel do original: coordenadas (j, i) contínuas da célula no espaço endireitado."""
    M, off = matriz(shape=shape); H, W = shape
    rr, cc = np.mgrid[0:H, 0:W].astype(float)
    Mi = np.linalg.inv(M)
    q0 = Mi[0, 0] * (rr - off[0]) + Mi[0, 1] * (cc - off[1]); q1 = Mi[1, 0] * (rr - off[0]) + Mi[1, 1] * (cc - off[1])
    return (q0 - FY) / P, (q1 - FX) / P          # (linha j, coluna i) contínuas
def de_celula(j, i, shape=(527, 996)):
    """Inverso: (j, i) contínuas -> pixel (r, c) do original."""
    M, off = matriz(shape=shape)
    q0 = FY + j * P; q1 = FX + i * P
    return M[0, 0] * q0 + M[0, 1] * q1 + off[0], M[1, 0] * q0 + M[1, 1] * q1 + off[1]
def classe_px(a):
    r, g_, b = a[..., 0], a[..., 1], a[..., 2]
    cls = np.zeros(a.shape[:2], np.uint8)            # 0 outro
    cls[(g_ > r + 12) & (g_ > 95)] = 1               # verde
    cls[(r > 130) & (g_ > 100) & (b < 130) & (r > b + 35)] = 2   # bege
    cls[a.sum(-1) < 45] = 3                          # preto
    cls[(a.min(-1) > 200)] = 4                       # branco (TM)
    return cls
def classe_celulas(a, J=46, I=100):
    jj, ii = para_celula(a.shape[:2]); cls = classe_px(a)
    J0 = np.floor(jj).astype(int); I0 = np.floor(ii).astype(int)
    ok = (J0 >= 0) & (J0 < J) & (I0 >= 0) & (I0 < I)
    cont = np.zeros((J, I, 5))
    np.add.at(cont, (J0[ok], I0[ok], cls[ok]), 1)
    return cont
