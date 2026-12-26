# "INITIALIZING..." (atlas Title Screen) -> "INICIALIZANDO..."
# Fonte: ChevyRay Magic Book (a mesma do jogo), pixel = S px, preenchimento dilatado,
# contorno preto + sombra, degradê vertical, girado ANG graus sem suavização.
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'ferramentas'))
from fontTools.ttLib import TTFont
from fontTools.pens.pointInsidePen import PointInsidePen
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
F = TTFont(os.path.join(RAIZ, 'extraido', 'magicbook.ttf')); GS = F.getGlyphSet(); CM = F.getBestCmap(); P = 4096 / 12

def glifo(ch):
    gn = CM[ord(ch)]; adv = int(F['hmtx'][gn][0] / P + 0.5)
    m = np.zeros((17, adv), bool)  # linhas: py 12..-4
    for i, py in enumerate(range(12, -5, -1)):
        for px in range(adv):
            pen = PointInsidePen(GS, ((px + 0.5) * P, (py + 0.5) * P)); GS[gn].draw(pen); m[i, px] = pen.getResult()
    return m, adv

# acentos no mesmo desenho usado na fonte do jogo (fonte_magicbook.py)
def bitmap_texto(txt, track):
    cols = []
    for ch in txt:
        m, adv = glifo(ch); cols.append((m, adv))
    W = sum(a for _, a in cols) + track * (len(cols) - 1)
    out = np.zeros((17, W), bool); x = 0
    for m, adv in cols:
        out[:, x:x + adv] |= m; x += adv + track
    return out

def disco(r):
    y, x = np.ogrid[-r:r + 1, -r:r + 1]; return x * x + y * y <= r * r + 0.5

def render(txt, S=14.0, SY=None, track=1, d_fill=3, r_out=10, sh=(-1, 5), g0=0.35, g1=0.95):
    SY = SY or S
    bm = bitmap_texto(txt, track)
    rows = np.nonzero(bm.any(1))[0]; bm = bm[3:13]  # py 9..0 aprox (maiúsculas + pontos)
    H, W = bm.shape
    pad = 40
    big = np.zeros((int(H * SY) + 2 * pad, int(W * S) + 2 * pad), bool)
    for i in range(H):
        for k in range(W):
            if bm[i, k]:
                y0 = pad + int(round(i * SY)); y1 = pad + int(round((i + 1) * SY))
                x0 = pad + int(round(k * S)); x1 = pad + int(round((k + 1) * S))
                big[y0:y1, x0:x1] = True
    fill = ndimage.binary_dilation(big, disco(d_fill))
    out = ndimage.binary_dilation(fill, disco(r_out))
    out = out | np.roll(np.roll(out, sh[1], 0), sh[0], 1)
    ys = np.nonzero(fill.any(1))[0]; top, bot = ys.min(), ys.max()
    t = (np.arange(big.shape[0]) - top) / max(1, bot - top)
    u = np.clip((t - g0) / (g1 - g0), 0, 1); u = u * u * (3 - 2 * u)
    c0 = np.array([255, 180, 0]); c1 = np.array([153, 108, 0])
    col = c0[None, :] * (1 - u[:, None]) + c1[None, :] * u[:, None]
    img = np.zeros(big.shape + (4,), np.uint8)
    img[out] = (0, 0, 0, 255)
    cc = np.repeat(col[:, None, :], big.shape[1], 1)
    img[fill, :3] = cc[fill].round().astype(np.uint8); img[fill, 3] = 255
    return Image.fromarray(img), fill

if __name__ == '__main__':
    pass

def monta(txt='INICIANDO...', ANG=29.1):
    orig = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'initializing.png')).convert('RGBA')
    a = np.array(orig); ys, xs = np.nonzero(a[..., 3] > 100)
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    up, _ = render(txt, S=13.8, SY=15.0, track=1, d_fill=4)
    rot = up.rotate(ANG, resample=Image.NEAREST, expand=True)
    r = np.array(rot); ys, xs = np.nonzero(r[..., 3] > 100)
    rcx, rcy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    novo = Image.new('RGBA', orig.size, (0, 0, 0, 0))
    novo.alpha_composite(rot, (int(round(cx - rcx)), int(round(cy - rcy))))
    return orig, novo

if __name__ == '__main__':
    import glob
    orig, novo = monta()
    novo.save(os.path.join(RAIZ, 'texturas', 'pt', 'initializing_sprite.png'))
    at = glob.glob(os.path.join(RAIZ, 'extraido', 'tex_dt', '*Title Screen*3444036600772112227*'))[0]
    A = Image.open(at).convert('RGBA')
    A.paste(novo, (1779, 855))
    A.save(os.path.join(RAIZ, 'texturas', 'pt', 'titlescreen_atlas_2227.png'))
    # prévia lado a lado
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (orig.width * 2 + 20, orig.height), (40, 40, 90, 255))
    pv.alpha_composite(orig, (0, 0)); pv.alpha_composite(novo, (orig.width + 20, 0)); pv.save(T + 'init_pv.png')
    print('ok')
