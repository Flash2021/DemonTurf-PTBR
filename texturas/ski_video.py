# Vídeos T4B1S1/T4B1S2 (telões da pista do Pós-Esqui): "WELCOME TO / APRES SKI" -> "BEM-VINDO AO / PÓS-ESQUI".
# Mesmo método das miniaturas vid_ski (ski.py), em 640x360: RussoOne ajustada, texto parado, fundo refeito por difusão quadro a quadro.
import os, sys, json, glob, numpy as np
from PIL import Image
from scipy import ndimage
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ski_fit import render, RAIZ
FONTE = 'RussoOne.ttf'; W, H = 640, 360; K = 640 / 250
def duas(l1, l2, p):
    size, ang, x, y, sx, dx2, dy2 = p
    return np.clip(render(l1, '', FONTE, [size, ang, x, y, sx, 0, 0], W, H) + render(l2, '', FONTE, [size, ang, x + dx2, y + dy2, sx, 0, 0], W, H), 0, 1)
def quadros(nome):
    return sorted(glob.glob(os.path.join(sys.argv[2] if len(sys.argv) > 2 else '.', f'q_{nome}', '*.png')))
REG = (slice(0, 300), slice(215, 640))
def ajusta(med, p0):
    soft = np.clip((med.min(-1) - 140) / 100, 0, 1)
    reg = np.zeros(soft.shape); reg[REG] = 1
    def custo(p):
        r = duas('WELCOME TO', 'APRES SKI', p); return -((np.minimum(r, soft) * reg).sum() / (np.maximum(r, soft) * reg).sum())
    res = minimize(custo, p0, method='Nelder-Mead', options={'maxiter': 3000, 'xatol': 0.01, 'fatol': 1e-6})
    return list(map(float, res.x)), -res.fun
def linha(txt, p):
    size, ang, x, y, sx, sh = p
    return render(txt, '', FONTE, [size, ang, x, y, sx, 0, sh], W, H)
def ajusta_linha(txt, soft, reg, p0):
    def custo(p):
        r = linha(txt, p); return -((np.minimum(r, soft) * reg).sum() / (np.maximum(r, soft) * reg).sum())
    best = None
    for da in (-4, -2, 0, 2):
        for dy in (-6, -3, 0, 3, 6):
            q = list(p0); q[1] += da; q[3] += dy; c = custo(q)
            if best is None or c < best[0]: best = (c, q)
    res = minimize(custo, best[1], method='Nelder-Mead', options={'maxiter': 4000, 'xatol': 0.01, 'fatol': 1e-6})
    return list(map(float, res.x)), -res.fun
import scipy.sparse as sp
from scipy.sparse.linalg import splu
def laplace_prep(buraco):
    idx = -np.ones(buraco.shape, int); ys, xs = np.nonzero(buraco); idx[ys, xs] = np.arange(len(ys))
    n = len(ys); rows, cols, vals = [], [], []
    viz = []
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        yy = np.clip(ys + dy, 0, buraco.shape[0] - 1); xx = np.clip(xs + dx, 0, buraco.shape[1] - 1)
        viz.append((yy, xx))
    rows = np.concatenate([np.arange(n)] * 5); cols = [np.arange(n)]; vals = [np.full(n, 4.0)]
    rows = [np.arange(n)]
    for yy, xx in viz:
        j = idx[yy, xx]; dentro = j >= 0
        rows.append(np.arange(n)[dentro]); cols.append(j[dentro]); vals.append(-np.ones(dentro.sum()))
    A = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    return splu(A), (ys, xs), viz, idx
def laplace(img, prep):
    lu, (ys, xs), viz, idx = prep; out = img.astype(float).copy()
    for c in range(3):
        b = np.zeros(len(ys))
        for yy, xx in viz:
            fora = idx[yy, xx] < 0; b[fora] += img[yy[fora], xx[fora], c]
        out[ys, xs, c] = lu.solve(b)
    return out
def mascaras(med, L):
    soft = np.clip((med.min(-1) - 140) / 100, 0, 1)
    reg = np.zeros(soft.shape, bool); reg[REG] = True
    fit = np.maximum(linha('WELCOME TO', L['l1']), linha('APRES SKI', L['l2']))
    zona = ndimage.binary_dilation(fit > 0.2, iterations=4) & reg
    lab, n = ndimage.label((soft > 0.12) & reg)
    ids = np.unique(lab[zona & (lab > 0)]); comp = np.isin(lab, ids) & (lab > 0)
    velho = (ndimage.binary_dilation(comp, iterations=2) & (soft > 0.02)) | ((soft > 0.12) & zona)
    somb = np.zeros_like(velho)
    for dy, dx in ((2, 1), (3, 1), (3, 2), (4, 2)):
        s = np.zeros_like(velho); s[dy:, dx:] = velho[:-dy, :-dx]; somb |= s
    return ndimage.binary_dilation(velho | somb, iterations=2)
def texto_novo(L, xmax=632):
    f = 1.0
    while True:
        p1 = list(L['l1']); p1[0] *= f
        t1 = linha('BEM-VINDO AO', p1)
        if np.nonzero(t1.max(0) > 0.3)[0].max() <= xmax or f < 0.6: break
        f -= 0.005
    g = min(1.0, f + 0.05)
    while True:
        p2 = list(L['l2']); p2[0] *= g
        t2 = linha('PÓS-ESQUI', p2)
        if np.nonzero(t2.max(0) > 0.3)[0].max() <= xmax or g < 0.6: break
        g -= 0.005
    return np.maximum(t1, t2), (f, g)
def sombra(t):
    s = np.zeros_like(t)
    for (dy, dx), w in (((2, 1), 1.0), ((3, 1), 0.8), ((3, 2), 0.5)):
        z = np.zeros_like(t); z[dy:, dx:] = t[:-dy, :-dx]; s = np.maximum(s, z * w)
    return ndimage.gaussian_filter(s, 0.6)
def monta_video(nome, pasta):
    L = json.load(open(os.path.join(RAIZ, 'texturas', 'ski_video_linhas.json')))[nome]
    fs = sorted(glob.glob(os.path.join(pasta, f'q_{nome}', '*.png')))
    med = np.median(np.stack([np.array(Image.open(f).convert('RGB')) for f in fs[::5]]).astype(float), 0)
    bur = mascaras(med, L); prep = laplace_prep(bur)
    t, esc = texto_novo(L); s = sombra(t) * (1 - t)
    branco = med[(med.min(-1) > 235) & ~ndimage.binary_erosion(bur, iterations=1) & bur].mean(0) if False else np.array([252, 252, 252])
    od = os.path.join(pasta, f'pt_{nome}'); os.makedirs(od, exist_ok=True)
    for f in fs:
        a = np.array(Image.open(f).convert('RGB')).astype(float)
        b = laplace(a, prep)
        o = b * (1 - 0.62 * s[..., None]) * np.array([1, 0.97, 1])[None, None] ** s[..., None]
        o = o * (1 - t[..., None]) + branco * t[..., None]
        Image.fromarray(o.clip(0, 255).round().astype(np.uint8)).save(os.path.join(od, os.path.basename(f)))
    print(nome, 'escalas', esc, 'buraco px', bur.sum())
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'monta':
    for nome in ('T4B1S1', 'T4B1S2'): monta_video(nome, sys.argv[2])
