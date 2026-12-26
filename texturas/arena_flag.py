# Arena Flag: "THE / COLOSSEUM" -> "O / COLISEU" com as letras da própria bandeira.
# I = metade esquerda da haste do H espelhada (sem a barra). Sombra marrom (115,69,16) refeita com deslocamento (3,4).
import os, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'arena_flag.png')).convert('RGBA')
a = np.array(ORIG).astype(int); H, W = a.shape[:2]
FUNDO = (194, 112, 32); SOMBRA = (115, 69, 16)
blk = a[..., :3].sum(-1) < 30
shd = np.abs(a[..., :3] - SOMBRA).sum(-1) < 20
razao = a[..., 1] / np.maximum(a[..., 0], 1)
tom_txt = (a[..., 0] >= a[..., 1]) & (a[..., 1] >= a[..., 2]) & (razao > 0.45) & (razao < 0.72)  # preto->marrom->laranja
cor = ~blk & ~tom_txt & (a[..., :3].sum(-1) > 40)      # desenho do demônio (vermelho, cinza)
# máscara do texto: preto na faixa do texto, menos o contorno do chifre (preto colado na cor do demônio)
faixa = np.zeros_like(blk); faixa[395:540, 185:765] = True
perto_cor = ndimage.binary_dilation(cor, iterations=4)
txt_blk = blk & faixa & ~perto_cor
txt_shd = shd & faixa
ORIGENS = {}
def glifo(x0, x1, y0, y1):
    m = txt_blk[y0:y1, x0:x1].copy(); lab, n = ndimage.label(m)
    big = max(range(1, n + 1), key=lambda i: (lab == i).sum()); g = lab == big
    ORIGENS[id(g)] = (x0, y0); return g
def remendo(g):
    """pixels originais (preto + borda suavizada + sombra) da letra g, relativos à origem do recorte"""
    x0, y0 = ORIGENS[id(g)]; h, w = g.shape
    full = np.zeros((H, W), bool); full[y0:y0 + h, x0:x0 + w] = g
    d = ndimage.binary_dilation(full, iterations=2)
    sh = np.zeros_like(d); sh[4:, 3:] = d[:-4, :-3]
    m = (d | sh) & (blk | shd | tom_txt) & faixa & ~cor
    m &= ~(np.abs(a[..., :3] - FUNDO).sum(-1) < 6)
    ys, xs = np.nonzero(m)
    return ys - y0, xs - x0, a[ys, xs, :3]
C = glifo(197, 254, 460, 535); O = glifo(257, 322, 460, 535); L = glifo(329, 370, 460, 535)
S = glifo(449, 483, 460, 535); E = glifo(535, 575, 460, 535); U = glifo(585, 644, 460, 535)
Hh = glifo(255, 322, 400, 470)
# I: metade esquerda da haste do H (até o centro da haste) + espelho
lin = Hh[Hh.shape[0] * 3 // 4]; xs = np.nonzero(lin)[0]; run_end = xs[0]
while run_end + 1 < len(lin) and lin[run_end + 1]: run_end += 1
cx = (xs[0] + run_end) / 2.0; c = int(np.floor(cx)) + 1
left = Hh[:, :c]; I = np.concatenate([left, left[:, ::-1][:, (1 if cx == int(cx) else 0):]], 1)
cols = np.nonzero(I.any(0))[0]; I = I[:, cols.min():cols.max() + 1]
POS = []
def monta():
    out = a.copy()
    apaga = (txt_blk | txt_shd | (tom_txt & faixa)) & ~perto_cor | (txt_shd | (tom_txt & faixa & ~blk))
    apaga &= ~(np.abs(a[..., :3] - FUNDO).sum(-1) < 10)   # variações do fundo ficam
    out[apaga, :3] = FUNDO
    novo = np.zeros((H, W), bool)
    POS.clear()
    def poe(g, x, ytop): novo[ytop:ytop + g.shape[0], x:x + g.shape[1]] |= g; POS.append((g, x, ytop))
    # linha 1: O (topo alinhado ao topo do T: 405; mesmo deslocamento que separa o C)
    oy = 405 - 3   # o O tem sobra ótica de ~3 px em cima
    poe(O, 197, oy)
    y2 = 460  # recortes da linha 2 começam em y=460
    x = 197
    for g, gap in [(C, 4), (O, 8), (L, 8), (I, 10), (S, 9), (E, 11), (U, 0)]:
        poe(g, x, y2); x += g.shape[1] + gap
    sh = np.zeros_like(novo); sh[4:, 3:] = novo[:-4, :-3]; sh &= ~novo
    out[sh & ~cor, :3] = SOMBRA
    out[novo & ~cor, :3] = (0, 0, 0)
    # letras originais: cola os pixels de verdade (borda suave e sombra) por cima
    for g, xg, yt in POS:
        if id(g) in ORIGENS:
            ry, rx, px = remendo(g); yy, xx = ry + yt, rx + xg
            ok = ~cor[yy, xx]; out[yy[ok], xx[ok], :3] = px[ok]
    return Image.fromarray(out.astype(np.uint8)), x
if __name__ == '__main__':
    img, fim = monta(); print('fim linha 2', fim, 'I', I.shape)
    img.save(os.path.join(RAIZ, 'texturas', 'pt', 'arena_flag.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (580, 360)); pv.paste(ORIG.crop((180, 380, 760, 550)), (0, 0)); pv.paste(img.crop((180, 380, 760, 550)), (0, 185))
    pv.resize((1160, 720), Image.NEAREST).save(T + 'arena_pv.png')
