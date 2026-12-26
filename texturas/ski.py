# Quadros do "vídeo" do Pós-Esqui: "WELCOME TO / APRES SKI" -> "BEM-VINDO AO / PÓS-ESQUI" (nome usado na UI: Pós-Esqui).
# Fonte RussoOne condensada (ajustada por otimização sobre o texto original), branca com sombra escura (1,2).
# Fundo sob o texto antigo reconstruído por difusão; o texto novo cobre quase toda a área.
import os, sys, json, numpy as np
from PIL import Image, ImageFont, ImageDraw
from scipy import ndimage
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ski_fit import render, alvo, RAIZ
FONTE = 'RussoOne.ttf'
def duas(l1, l2, p):
    size, ang, x, y, sx, dx2, dy2 = p
    return np.clip(render(l1, '', FONTE, [size, ang, x, y, sx, 0, 0]) + render(l2, '', FONTE, [size, ang, x + dx2, y + dy2, sx, 0, 0]), 0, 1)
def ajusta(k, p0):
    m, a = alvo(k); soft = np.clip((a.min(-1) - 140) / 100, 0, 1)
    reg = np.zeros_like(m); reg[0:115, 86:250] = 1
    def custo(p):
        r = duas('WELCOME TO', 'APRES SKI', p); return -((np.minimum(r, soft) * reg).sum() / (np.maximum(r, soft) * reg).sum())
    best = None
    for ddx in (-4, -2, 0, 2, 4):
        for ddy in (-30, -27, -24, -9, -6, -3, 0):
            q = list(p0); q[2] += ddx; q[3] += ddy; c = custo(q)
            if best is None or c < best[0]: best = (c, q)
    res = minimize(custo, best[1], method='Nelder-Mead', options={'maxiter': 3000, 'xatol': 0.01, 'fatol': 1e-6})
    return list(map(float, res.x)), -res.fun
def difusao(img, buraco, it=400):
    out = img.astype(float).copy(); known = ~buraco
    out[buraco] = out[known].mean(0)
    k = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], float)
    for _ in range(it):
        for c in range(3):
            s = ndimage.convolve(out[..., c], k, mode='nearest') / 4.0
            out[..., c] = np.where(buraco, s, out[..., c])
    return out
def monta(k, p):
    m, a = alvo(k)
    reg = np.zeros(m.shape, bool); reg[0:118, 84:250] = True
    soft = np.clip((a.min(-1) - 140) / 100, 0, 1)
    r_fit = duas('WELCOME TO', 'APRES SKI', p)
    zona = ndimage.binary_dilation(r_fit > 0.2, iterations=3) & reg
    # componentes brancos inteiros que tocam a zona (pega pontas de letra que o ajuste não cobriu)
    lab, n = ndimage.label((soft > 0.12) & reg)
    ids = np.unique(lab[zona & (lab > 0)]); comp = np.isin(lab, ids) & (lab > 0)
    velho = ndimage.binary_dilation(comp, iterations=1) & (soft > 0.03) | ((soft > 0.12) & zona)
    sombra = np.zeros_like(velho); sombra[2:, 1:] = velho[:-2, :-1]
    buraco = ndimage.binary_dilation(velho | sombra, iterations=2)
    base = difusao(a, buraco)
    size = p[0]
    while True:
        f = size / p[0]
        t = duas('BEM-VINDO AO', 'PÓS-ESQUI', [size, p[1], p[2], p[3], p[4], p[5] * f, p[6] * f + 1.5])
        ys, xs = np.nonzero(t > 0.3)
        if xs.max() <= 246 or size < 12: break
        size -= 0.25
    sh = np.zeros_like(t); sh[2:, 1:] = t[:-2, :-1]
    out = base * (1 - 0.32 * sh[..., None])
    out = out * (1 - t[..., None]) + 255 * t[..., None]
    return Image.fromarray(out.clip(0, 255).round().astype(np.uint8)), size
if __name__ == '__main__':
    arq = os.path.join(RAIZ, 'texturas', 'ski_params.json')
    P = json.load(open(arq)) if os.path.exists(arq) else {}
    for par in ('1_1', '2_1'):
        if par not in P:
            P[par], iou = ajusta(par); print(par, 'ajuste IoU', round(iou, 3), np.round(P[par], 2))
    json.dump(P, open(arq, 'w'), indent=1)
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGB', (500, 564))
    for i, k in enumerate(['1_1', '1_2', '2_1', '2_2']):
        img, s = monta(k, P[k[0] + '_1']); img.save(os.path.join(RAIZ, 'texturas', 'pt', f'ski_{k}.png'))
        print(k, 'tamanho', s)
        pv.paste(Image.open(os.path.join(RAIZ, 'texturas', 'orig', f'ski_{k}.png')), ((i % 2) * 250, (i // 2) * 282)); pv.paste(img, ((i % 2) * 250, (i // 2) * 282 + 141))
    pv.resize((1000, 1128), Image.NEAREST).save(T + 'ski_pv.png')
