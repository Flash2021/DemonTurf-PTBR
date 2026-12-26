# TOWER_Beaten: "BEATEN" -> "VENCIDA" (torre vencida), mesma fonte pixelada com serifa.
# Glifos E, N, A tirados da própria textura (grade de 9,75 px); V, C, I, D desenhados no mesmo padrão.
import os, numpy as np
from PIL import Image
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
rows = open(os.path.join(RAIZ, 'texturas', 'orig', 'beaten_grid.txt')).read().split('\n')
Wg = max(map(len, rows)); rows = [r.ljust(Wg, '.').replace('s', '.') for r in rows]
def corta(s, e): return [r[s:e] for r in rows[1:28]]
G = {'B': corta(1, 20), 'E': corta(25, 42), 'A': corta(46, 67), 'T': corta(68, 89), 'N': corta(115, 136)}
G['C'] = [r if not (12 <= i <= 14) else '#####............' for i, r in enumerate(G['E'])]
G['I'] = ['#########'] * 3 + ['..#####..'] * 21 + ['#########'] * 3
G['D'] = (['#############......'] * 2 + ['###############....', '#####.....#####....', '#####.....#######..',
          '#####.......#####..', '#####.......#######'] + ['#####.........#####'] * 13 +
          ['#####.......#######', '#####.......#####..', '#####.....#######..', '#####.....#####....',
           '###############....', '#############......', '#############......'])
V = G['A'][::-1]; G['V'] = [('..#####.......#####..' if 8 <= i <= 10 else r) for i, r in enumerate(V)]
for k, g in G.items(): assert len(g) == 27 and len(set(map(len, g))) == 1, k

def grade(txt, gap):
    W = sum(len(G[c][0]) for c in txt) + gap * (len(txt) - 1)
    m = np.zeros((27, W), bool); x = 0
    for c in txt:
        g = np.array([[ch == '#' for ch in r] for r in G[c]]); m[:, x:x + g.shape[1]] = g; x += g.shape[1] + gap
    return m

ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'beaten.png')).convert('RGBA')
A0 = np.array(ORIG)
X0, Y0, S = 108, 84, 9.75     # canto da 1ª célula do texto original (px, no recorte)

def mascara(m, x0, cw, ch=S, y0=Y0):
    H, W = A0.shape[:2]; out = np.zeros((H, W), bool)
    for i in range(m.shape[0]):
        for k in range(m.shape[1]):
            if m[i, k]:
                out[int(round(y0 + i * ch)):int(round(y0 + (i + 1) * ch)), int(round(x0 + k * cw)):int(round(x0 + (k + 1) * cw))] = True
    return out

def render(txt='VENCIDA', gap=3, cw=9.45, ch=S, y0=Y0, ext=25, SS=4):
    from scipy import ndimage
    m = grade(txt, gap); H, W = A0.shape[:2]
    larg = m.shape[1] * cw; x0 = (51 + 1484) / 2 - larg / 2
    big = np.zeros((H * SS, W * SS), bool)
    for i in range(27):
        for k in range(m.shape[1]):
            if m[i, k]:
                big[int(round((y0 + i * ch) * SS)):int(round((y0 + (i + 1) * ch) * SS)),
                    int(round((x0 + k * cw) * SS)):int(round((x0 + (k + 1) * cw) * SS))] = True
    # cantos levemente arredondados como no original
    big = ndimage.binary_opening(big, np.ones((3, 3), bool), iterations=2)
    sh = np.zeros_like(big)
    for t in range(1, ext * SS + 1): sh[t:] |= big[:-t]
    cov_f = big.reshape(H, SS, W, SS).mean((1, 3)); cov_s = (sh | big).reshape(H, SS, W, SS).mean((1, 3))
    # degradê por linha medido no original
    c = A0.astype(float); green = (c[..., 3] > 250) & (c[..., 1] > 100) & (c[..., 1] > c[..., 0])
    reg = np.zeros_like(green); reg[78:350, 95:1440] = True
    cor = np.zeros((H, 3)); ys = []
    for y in range(H):
        sel = green[y] & reg[y]
        if sel.sum() > 20: cor[y] = c[y][sel][:, :3].mean(0); ys.append(y)
    for y in range(H):
        if y < ys[0]: cor[y] = cor[ys[0]]
        if y > ys[-1]: cor[y] = cor[ys[-1]]
    # limpa letras antigas: tudo que não é a moldura (componente que toca a borda)
    lab, n = ndimage.label(A0[..., 3] > 0)
    borda = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    out = A0.astype(float).copy()
    limpa = ~np.isin(lab, list(borda)) & (lab > 0)
    out[limpa] = 0
    # sombra (preta) e depois letra por cima, compondo "over"
    def over(dst, rgb, a):
        a = a[..., None]; da = dst[..., 3:4] / 255
        oa = a + da * (1 - a)
        orgb = np.where(oa > 0, (rgb * a + dst[..., :3] * da * (1 - a)) / np.maximum(oa, 1e-6), 0)
        dst[..., :3] = orgb; dst[..., 3:4] = oa * 255
    over(out, np.zeros((H, W, 3)), cov_s)
    over(out, np.repeat(cor[:, None, :], W, 1), cov_f)
    return Image.fromarray(out.round().clip(0, 255).astype(np.uint8)), limpa

if __name__ == '__main__':
    import glob
    img, limpa = render()
    full = Image.open(glob.glob(os.path.join(RAIZ, 'extraido', 'tex_tw', 'TOWER_Beaten*'))[0]).convert('RGBA')
    full.paste(img, (256, 808))
    full.save(os.path.join(RAIZ, 'texturas', 'pt', 'tower_beaten.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (img.width, img.height * 2 + 20), (60, 30, 80, 255))
    pv.alpha_composite(ORIG, (0, 0)); pv.alpha_composite(img, (0, img.height + 20)); pv.resize((pv.width // 2, pv.height // 2)).save(T + 'beaten_pv.png')
    print('ok', limpa.sum())
