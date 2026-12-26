# Grafite 2: "PIGS / RULE!" -> "PORCOS / MANDAM!" ao longo dos mesmos arcos.
# P R S ! da própria pichação; O C M A N D do cartaz do covil (mesmo traço), recoloridos. Sem sombra (como o original).
import os, sys, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'graf2.png')).convert('RGBA')
a = np.array(ORIG).astype(int); H, W = a.shape[:2]
vis = a[..., 3] > 0
pk = (np.abs(a[..., :3] - [179, 82, 107]).sum(-1) < 12) & vis
cr = (np.abs(a[..., :3] - [141, 44, 72]).sum(-1) < 12) & vis
blk = (a[..., :3].sum(-1) < 40) & vis
FILL = (141, 44, 73)
lab, n = ndimage.label(cr)
_, (iy, ix) = ndimage.distance_transform_edt(~cr, return_indices=True); dist = ndimage.distance_transform_edt(~cr)
dono = lab[iy, ix]
IDS = {'P': [4], 'I': [3], 'G': [2], 'S': [1], 'R': [11], 'U': [12], 'L': [10], 'E': [8], '!': [7, 9]}
def letra(ids):
    r = np.isin(lab, ids); s = r | (blk & np.isin(dono, ids) & (dist <= 7))
    return r, s
def centro(ids):
    ys, xs = np.nonzero(np.isin(lab, ids)); return np.array([xs.mean(), ys.mean()])
def circulo(pts):
    A = np.c_[2 * pts[:, 0], 2 * pts[:, 1], np.ones(len(pts))]; b = (pts ** 2).sum(1)
    cx, cy, c = np.linalg.lstsq(A, b, rcond=None)[0]; return np.array([cx, cy]), np.sqrt(c + cx * cx + cy * cy)
CIMA = ['P', 'I', 'G', 'S']; BAIXO = ['R', 'U', 'L', 'E', '!']
def tangente(c, p, sentido):
    v = p - c; t = np.array([-v[1], v[0]]) * sentido; return t / np.linalg.norm(t)
def recorta(m):
    ys, xs = np.nonzero(m); return ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
def endireita(ch, c, sentido):
    r, s = letra(IDS[ch]); p = centro(IDS[ch]); t = tangente(c, p, sentido)
    ang = np.degrees(np.arctan2(t[1], t[0]))          # ângulo da linha de base (y para baixo)
    y0, y1, x0, x1 = recorta(s); pad = 12
    rr = np.pad(r[y0:y1, x0:x1], pad); ss = np.pad(s[y0:y1, x0:x1], pad)
    rr = ndimage.rotate(rr.astype(float), ang, order=1, reshape=True) > 0.5
    ss = ndimage.rotate(ss.astype(float), ang, order=1, reshape=True) > 0.5
    y0, y1, x0, x1 = recorta(ss); return rr[y0:y1, x0:x1], ss[y0:y1, x0:x1], ang
C1, R1 = circulo(np.array([centro(IDS[k]) for k in CIMA]))
C2, R2 = circulo(np.array([centro(IDS[k]) for k in BAIXO]))
# sentido da leitura: da esquerda p/ a direita (x crescente)
S1 = 1 if tangente(C1, centro(IDS['P']), 1)[0] > 0 else -1
S2 = 1 if tangente(C2, centro(IDS['R']), 1)[0] > 0 else -1
if __name__ == '__main__':
    print('arco de cima', C1.round(1), round(R1, 1), 'arco de baixo', C2.round(1), round(R2, 1))
    T = os.environ.get('TEMP', '.') + '/fol/'
    tiles = []
    for ch in CIMA + BAIXO:
        c, sn = (C1, S1) if ch in CIMA else (C2, S2)
        r, s, ang = endireita(ch, c, sn); print(ch, 'ângulo', round(ang, 1), s.shape)
        im = np.zeros(s.shape + (3,), np.uint8) + 255; im[s] = 0; im[r] = FILL; tiles.append(Image.fromarray(im))
    sh = Image.new('RGB', (sum(t.width + 6 for t in tiles), max(t.height for t in tiles)), (200, 200, 200)); x = 0
    for t in tiles: sh.paste(t, (x, 0)); x += t.width + 6
    sh.resize((sh.width * 2, sh.height * 2), Image.NEAREST).save(T + 'graf2_up.png')

def fontes():
    import gui_lair as gl
    G = {}
    for ch in ('P', 'R', 'S', '!'):
        c, sn = (C1, S1) if ch in CIMA else (C2, S2); r, s, _ = endireita(ch, c, sn); G[ch] = (r, s)
    # do cartaz do covil (mesmo traço); para o "S"/"R" de baixo uso os de cima
    for ch, g in (('O', gl.O), ('C', gl.C), ('M', gl.M), ('A', gl.A), ('N', gl.N), ('D', gl.D)):
        r, s = g; y0, y1, x0, x1 = recorta(s); G[ch] = (r[y0:y1, x0:x1], s[y0:y1, x0:x1])
    return G
def disco(r):
    k = int(np.ceil(r)); y, x = np.ogrid[-k:k + 1, -k:k + 1]; return x * x + y * y <= r * r
def escala(g, alt, contorno=4.0):
    f = alt / g[1].shape[0]
    r = ndimage.zoom(np.pad(g[0], 6).astype(float), f, order=1) > 0.5
    s = ndimage.zoom(np.pad(g[1], 6).astype(float), f, order=1) > 0.5
    s = s | ndimage.binary_dilation(r, disco(contorno))     # contorno com a grossura da pichação
    y0, y1, x0, x1 = recorta(s); return r[y0:y1, x0:x1], s[y0:y1, x0:x1]
def arco_disp(ids, c, R, sn):
    ps = [centro(IDS[k]) for k in ids]
    ang = [np.arctan2(p[1] - c[1], p[0] - c[0]) for p in ps]
    return np.mean([ang[0], ang[-1]]), abs(ang[-1] - ang[0]) * R
def poe(txt, G, c, R, sn, phi0, alt, gap, Rm, Sm, fim=None):
    gl = [escala(G[ch], alt) for ch in txt]
    larg = [g[1].shape[1] for g in gl]; total = sum(larg) + gap * (len(gl) - 1)
    u = -total / 2 if fim is None else fim - total
    for (r, s), w in zip(gl, larg):
        uc = u + w / 2; phi = phi0 + uc / (sn * R)
        p = c + R * np.array([np.cos(phi), np.sin(phi)]); t = tangente(c, p, sn); ang = np.degrees(np.arctan2(t[1], t[0]))
        pad = 6; rr = ndimage.rotate(np.pad(r, pad).astype(float), -ang, order=1, reshape=True) > 0.5
        ss = ndimage.rotate(np.pad(s, pad).astype(float), -ang, order=1, reshape=True) > 0.5
        hh, ww = ss.shape; y = int(round(p[1] - hh / 2)); x = int(round(p[0] - ww / 2))
        Rm[y:y + hh, x:x + ww] |= rr; Sm[y:y + hh, x:x + ww] |= ss
        u += w + gap
    return total
def monta(alt1=46, alt2=40, gap=0):
    G = fontes()
    velho = np.zeros((H, W), bool)
    for ids in IDS.values(): velho |= letra(ids)[1]
    velho = ndimage.binary_dilation(velho, iterations=1) & vis | letra(sum(IDS.values(), []))[1]
    conhecido = (pk | ~vis) & ~velho
    _, (jy, jx) = ndimage.distance_transform_edt(~conhecido, return_indices=True)
    out = a.copy(); out[velho] = a[jy[velho], jx[velho]]
    desenho = vis & ~pk & ~velho
    Rm = np.zeros((H, W), bool); Sm = np.zeros((H, W), bool)
    ph1, L1 = arco_disp(CIMA, C1, R1, S1); ph2, L2 = arco_disp(BAIXO, C2, R2, S2)
    # "PORCOS" termina onde terminava o S (antes dos raios); fim em comprimento de arco a partir de ph1
    s_r, s_s = letra(IDS['S']); ys, xs = np.nonzero(s_s); pS = np.array([xs.max(), ys[np.argmax(xs)]])
    fimS = (np.arctan2(pS[1] - C1[1], pS[0] - C1[0]) - ph1) * S1 * R1
    while True:
        Rm[:] = False; Sm[:] = False
        t1 = poe('PORCOS', G, C1, R1, S1, ph1, alt1, gap, Rm, Sm, fim=fimS)
        if not (Sm & ndimage.binary_dilation(desenho, iterations=2)).any() or alt1 < 26: break
        alt1 -= 1
    R1m, S1m = Rm.copy(), Sm.copy()
    # contorno pode encostar nas linhas pretas do desenho (como no original); nunca nas partes coloridas
    cor = desenho & ~blk; perto = ndimage.binary_dilation(desenho, iterations=1)
    alt2 = 38; Rm[:] = False; Sm[:] = False
    t2 = poe('MANDAM!', G, C2, R2, S2, ph2 + np.radians(-2), alt2, gap, Rm, Sm)
    assert not (Sm & cor).any() and not (Rm & perto).any()
    Rm |= R1m; Sm |= S1m
    print('alturas', alt1, alt2)
    livre = ~desenho
    out[Sm & livre] = (0, 0, 0, 255); out[Rm & livre] = FILL + (255,)
    return Image.fromarray(out.astype(np.uint8)), (t1, L1), (t2, L2)
