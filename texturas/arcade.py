# Arcade: "VLAD'S / ARCADES" -> "FLIPERAMA / DO VLAD" na fonte pixelada do letreiro (grade 13,8 px, letras 5x9).
# Letras da própria placa (V L A D S R C E) + F, I, P, M, O desenhadas no mesmo padrão.
# Contorno preto quadrado 5 px + sombra 10 px; degradê por linha medido no original; fundo de raios refeito (arcade_fundo.py).
import os, sys, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arcade_fundo import modelo
ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'arcade.png')).convert('RGB')
a = np.array(ORIG).astype(int); H, W = a.shape[:2]
S = 13.8; X0 = 27; Y1, Y2 = 15, 172
def grade(nm): return np.array([[c == '#' for c in r] for r in open(os.path.join(RAIZ, 'texturas', 'orig', f'arcade_{nm}.txt')).read().split('\n')])
G1, G2 = grade('L1'), grade('L2')
def cols(G, a_, b_): return G[:, a_:b_ + 1]
GL = {'V': cols(G1, 0, 4), 'L': cols(G1, 6, 9), 'A': cols(G2, 6, 10), 'D': cols(G2, 30, 34), 'R': cols(G2, 12, 16),
      'C': cols(G2, 18, 22), 'E': cols(G2, 36, 40), 'S': cols(G1, 25, 29)}
def g(*rows): return np.array([[c == '#' for c in r] for r in rows])
GL['F'] = g('..##.', '.#...', '#....', '#....', '####.', '#....', '#....', '#....', '#....')
GL['P'] = g('..##.', '.#..#', '#...#', '#..#.', '###..', '#....', '#....', '#....', '#....')
GL['I'] = g('###', '.#.', '.#.', '.#.', '.#.', '.#.', '.#.', '.#.', '###')
GL['M'] = g('#...#', '##.##', '#.#.#', '#.#.#', '#...#', '#...#', '#...#', '#...#', '#...#')
GL['O'] = g('..##.', '.#..#', '#...#', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.')
for k, v in GL.items(): assert v.shape[0] == 9, k
def linha(txt):
    out = []; 
    for ch in txt:
        if ch == ' ': out.append(np.zeros((9, 1), bool)); continue
        out.append(GL[ch])
    W_ = sum(o.shape[1] for o in out) + len(out) - 1; m = np.zeros((9, W_), bool); x = 0
    for o in out: m[:, x:x + o.shape[1]] = o; x += o.shape[1] + 1
    return m
def raster(G, cx0, y0):
    m = np.zeros((H, W), bool)
    for i in range(G.shape[0]):
        for k in range(G.shape[1]):
            if G[i, k]:
                x = X0 + (cx0 + k) * S
                m[int(round(y0 + i * S)):int(round(y0 + (i + 1) * S)), int(round(x)):int(round(x + S))] = True
    return m
def solido(m):
    s = ndimage.binary_dilation(m, np.ones((11, 11), bool)); e = s.copy()
    for t in range(1, 11): e[t:] |= s[:-t]
    return e
fill_o = (a.min(-1) > 150) & (np.abs(a[..., 0] - a[..., 2]) < 6)
def degrade(y0):
    cor = np.zeros((int(9 * S) + 2, 3))
    for dy in range(cor.shape[0]):
        y = y0 + dy; sel = fill_o[y] & (np.arange(W) < 640) if y < H else None
        cor[dy] = a[y][sel].mean(0) if sel is not None and sel.sum() > 5 else cor[dy - 1]
    return cor
COR1, COR2 = degrade(Y1), degrade(Y2)
def monta():
    bg, _, _ = modelo()
    # letras antigas (modelo pela grade) e o desenho (morcego, joystick) que fica
    antigo = solido(raster(G1, 0, Y1) | raster(G2, 0, Y2))
    antigo = ndimage.binary_dilation(antigo, iterations=2)
    cinza = (np.abs(a[..., 0] - a[..., 1]) < 6) & (np.abs(a[..., 1] - a[..., 2]) < 6)
    fundo = np.all(a == (118, 180, 222), -1) | np.all(a == (59, 132, 182), -1)
    # mistura preto↔azul do fundo (borda suavizada do contorno antigo) também é texto
    mistura = np.zeros((H, W), bool)
    for c in ((118, 180, 222), (59, 132, 182)):
        c = np.array(c, float); t = (a @ c) / (c @ c)
        mistura |= (np.abs(a - t[..., None] * c).sum(-1) < 18) & (t >= 0) & (t <= 1.05)
    desenho = ~cinza & ~fundo & ~mistura
    perto = ndimage.binary_fill_holes(ndimage.binary_dilation(desenho, iterations=3))   # inclui brilhos dentro da bola
    apaga = antigo & (cinza | fundo | mistura) & ~perto
    out = a.copy(); out[apaga] = bg[apaga]
    for txt, cx, y0, cor in [('FLIPERAMA', 0, Y1, COR1), ('DO VLAD', 6, Y2, COR2)]:
        f = raster(linha(txt), cx, y0); s = solido(f)
        livre = ~perto
        out[s & livre] = 0
        ys, xs = np.nonzero(f & livre); out[ys, xs] = cor[np.clip(ys - y0, 0, len(cor) - 1)].round()
    return Image.fromarray(out.astype(np.uint8))
if __name__ == '__main__':
    img = monta(); img.save(os.path.join(RAIZ, 'texturas', 'pt', 'arcade.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGB', (850, 700)); pv.paste(ORIG.crop((0, 0, 850, 340)), (0, 0)); pv.paste(img.crop((0, 0, 850, 340)), (0, 350)); pv.save(T + 'arcade_pv.png')
