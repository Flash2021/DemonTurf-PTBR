# Grafite 3: "WATCHING YOU ALWAYS..." -> "SEMPRE DE OLHO EM VOCÊ..." no mesmo arco.
# Letras da própria pichação (S O L H C, M = W de ALWAYS virado, reticências); E P R D V Ê na Inkfree engrossada até o traço original.
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'graf3.png')).convert('RGBA')
a = np.array(ORIG).astype(int); H, W = a.shape[:2]
vis = a[..., 3] > 0
blk = (a[..., :3].sum(-1) == 0) & vis
lab, _ = ndimage.label(blk, structure=np.ones((3, 3)))
caixa = np.zeros((H, W), bool); caixa[416:442, 312:337] = True
labv, _ = ndimage.label(vis & ~blk & caixa)
A2 = labv == labv[426, 316]                     # "A" de ALWAYS (cor da mancha, só encosta nela)
assert 60 < A2.sum() < 400, A2.sum()
ORDEM = [8, 13, 15, 17, 19, 22, 21, 23, 24, 26, 25, 'A2', 20, 16, 14, 12, 11, 10, 9, 7]
def m(i): return A2 if i == 'A2' else lab == i
TEXTO = np.zeros((H, W), bool)
for i in ORDEM: TEXTO |= m(i)
def centro(mk): ys, xs = np.nonzero(mk); return np.array([xs.mean(), ys.mean()])
def recorta(mk): ys, xs = np.nonzero(mk); return ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
pts = np.array([centro(m(i)) for i in ORDEM[1:17]])          # sem o W grande e as reticências
A_ = np.c_[2 * pts[:, 0], 2 * pts[:, 1], np.ones(len(pts))]; b_ = (pts ** 2).sum(1)
cx, cy, cc = np.linalg.lstsq(A_, b_, rcond=None)[0]; C = np.array([cx, cy]); R = np.sqrt(cc + cx * cx + cy * cy)
def ang_de(p): return np.arctan2(p[1] - C[1], p[0] - C[0])
def tang(p):
    v = p - C; t = np.array([v[1], -v[0]]); t = t if t[0] > 0 else -t; return np.degrees(np.arctan2(t[1], t[0]))
def endireita(mk):
    p = centro(mk); ang = tang(p); y0, y1, x0, x1 = recorta(mk)
    g = ndimage.rotate(np.pad(mk[y0:y1, x0:x1], 8).astype(float), ang, order=1, reshape=True) > 0.5
    y0, y1, x0, x1 = recorta(g); return g[y0:y1, x0:x1]
def disco(r):
    k = int(np.ceil(r)); y, x = np.ogrid[-k:k + 1, -k:k + 1]; return x * x + y * y <= r * r
_ink = os.path.join(RAIZ, 'extraido', 'fontes', 'Inkfree.ttf')  # fonte do Windows (não vai no repositório)
FONTE = ImageFont.truetype(_ink if os.path.exists(_ink) else 'C:/Windows/Fonts/Inkfree.ttf', 104)
def da_fonte(ch, alt, raio=2.3):
    im = Image.new('L', (200, 220), 0); ImageDraw.Draw(im).text((40, 180), ch, font=FONTE, fill=255, anchor='ls')
    g = np.array(im) > 127; y0, y1, x0, x1 = recorta(g); g = g[y0:y1, x0:x1]
    capH = recorta(np.array(ImageDraw.Draw(im2 := Image.new('L', (200, 220), 0)).text((40, 180), 'E', font=FONTE, fill=255, anchor='ls') or im2) > 127)
    f = alt / (capH[1] - capH[0])
    g = ndimage.zoom(np.pad(g, 4).astype(float), f, order=1) > 0.5
    g = ndimage.binary_dilation(np.pad(g, 4), disco(raio)); y0, y1, x0, x1 = recorta(g); return g[y0:y1, x0:x1]
# letras a pincel (traços em coordenadas 0..1 de largura x altura; y para baixo), mesmo traço de ~5 px
TRACOS = {
    'E': [[(0.12, 0.02), (0.08, 0.98)], [(0.1, 0.03), (0.92, 0.0)], [(0.1, 0.5), (0.75, 0.48)], [(0.08, 0.97), (0.95, 0.95)]],
    'P': [[(0.14, 0.02), (0.12, 1.0)], [(0.14, 0.03), (0.62, 0.02), (0.88, 0.16), (0.88, 0.36), (0.62, 0.52), (0.14, 0.53)]],
    'R': [[(0.14, 0.02), (0.12, 1.0)], [(0.14, 0.03), (0.62, 0.02), (0.88, 0.16), (0.88, 0.34), (0.62, 0.5), (0.14, 0.51)], [(0.45, 0.5), (0.92, 0.98)]],
    'D': [[(0.12, 0.02), (0.1, 0.98)], [(0.12, 0.03), (0.55, 0.05), (0.88, 0.3), (0.9, 0.65), (0.6, 0.94), (0.1, 0.97)]],
    'V': [[(0.04, 0.0), (0.5, 1.0), (0.96, 0.02)]],
}
TRACOS['Ê'] = TRACOS['E']
def pincel(ch, alt, larg_rel=0.72, r=2.6):
    S = 4; h = alt * S; w = alt * larg_rel * S; pad = int(6 * S)
    extra = int(alt * 0.85 * S) if ch == 'Ê' else 0
    im = Image.new('L', (int(w) + 2 * pad, int(h) + 2 * pad + extra), 0); d = ImageDraw.Draw(im)
    for tr in TRACOS[ch]:
        pts = [(pad + x * w, pad + extra + y * h) for x, y in tr]
        d.line(pts, fill=255, width=int(2 * r * S), joint='curve')
        for x, y in (pts[0], pts[-1]): d.ellipse((x - r * S, y - r * S, x + r * S, y + r * S), fill=255)
    if ch == 'Ê':
        y0 = pad + extra * 0.0; y1 = pad + extra * 0.6
        d.line([(pad + w * 0.05, y1), (pad + w * 0.5, y0), (pad + w * 0.95, y1)], fill=255, width=int(1.9 * r * S), joint='curve')
    g = np.array(im.resize((im.width // S, im.height // S), Image.BOX)) > 127
    y0, y1, x0, x1 = recorta(g); return g[y0:y1, x0:x1]
def glifos():
    G = {}
    for ch, i in (('S', 11), ('O', 26), ('L', 20), ('H', 19), ('C', 17)): G[ch] = endireita(m(i))
    G['M'] = endireita(m(16))[::-1]
    alt = int(np.median([G[k].shape[0] for k in 'SOLHC']))
    for ch in 'EPRDVÊ': G[ch] = pincel(ch, alt)
    return G, alt
DR = 11
DU = 0
DRF = 11   # raio extra no fim da frase (cresce linearmente desde DR)
def monta(frase="SEMPRE DE OLHO EM VOCÊ", esc=0.9, gap=1, esp=8):
    G, alt = glifos()
    _, (iy, ix) = ndimage.distance_transform_edt(TEXTO, return_indices=True)
    out = a.copy(); out[TEXTO] = a[iy[TEXTO], ix[TEXTO]]
    # extensão do original em arco (do W até o S, sem reticências)
    u0 = ang_de(centro(m(8))) * R; u1 = ang_de(centro(m(11))) * R
    itens = []
    for ch in frase:
        if ch == ' ': itens.append(None); continue
        g = G[ch]; g = ndimage.zoom(g.astype(float), esc, order=1) > 0.5; itens.append(g)
    larg = [esp if g is None else g.shape[1] for g in itens]
    total = sum(larg) + gap * (len(larg) - 1)
    SG = 1 if u1 > u0 else -1          # sentido de leitura no arco
    meio = (u0 + u1) / 2; u = SG * meio - total / 2 + DU
    novo = np.zeros((H, W), bool); u_ini = u
    for g, w in zip(itens, larg):
        if g is not None:
            phi = SG * (u + w / 2) / R; fr = (u + w / 2 - u_ini) / total; p = C + (R + DR + (DRF - DR) * fr) * np.array([np.cos(phi), np.sin(phi)])
            gg = ndimage.rotate(np.pad(g, 6).astype(float), -tang(p), order=1, reshape=True) > 0.5
            hh, ww = gg.shape; y = int(round(p[1] - hh / 2)); x = int(round(p[0] - ww / 2)); novo[y:y + hh, x:x + ww] |= gg
        u += w + gap
    # reticências originais, logo depois da última letra, com o mesmo deslocamento relativo
    fim = u - gap
    ds = [10, 9, 7]
    sR = SG * ang_de(centro(m(11))) * R + m(11).sum() ** 0.5 / 2
    for i in ds:
        mk = m(i); p = centro(mk); du = SG * ang_de(p) * R - sR + 3
        dphi = SG * (fim + du) / R - ang_de(p)
        rot = np.array([[np.cos(dphi), -np.sin(dphi)], [np.sin(dphi), np.cos(dphi)]])
        ys, xs = np.nonzero(mk); q = (rot @ (np.c_[xs, ys] - C).T).T + C
        novo[np.clip(np.round(q[:, 1]).astype(int), 0, H - 1), np.clip(np.round(q[:, 0]).astype(int), 0, W - 1)] = True
    novo = ndimage.binary_closing(novo, iterations=1) | novo
    out[novo] = (0, 0, 0, 255)
    return Image.fromarray(out.astype(np.uint8)), total, abs(u1 - u0)
if __name__ == '__main__':
    img, t, L = monta(); print('largura nova', round(t), 'original', round(L), 'raio', round(R), C.round())
    img.save(os.path.join(RAIZ, 'texturas', 'pt', 'graf3.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (830, 300), (255, 255, 255, 255))
    pv.alpha_composite(ORIG.crop((50, 320, 465, 470)).resize((415 * 2 // 2, 150)), (0, 0)); pv.alpha_composite(img.crop((50, 320, 465, 470)), (415, 0))
    pv.resize((1660, 600), Image.NEAREST).save(T + 'graf3_pv.png')
