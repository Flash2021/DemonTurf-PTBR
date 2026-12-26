# Fundo de raios da faixa vermelha do pôster RESIST: listras (40,0,0) sobre (66,0,2).
# Cada borda de listra = reta x = a + b*y ajustada nas linhas acima (745-768) e abaixo (928-968) do texto.
import os, numpy as np
from PIL import Image
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
A = np.array(Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'resist.png')).convert('RGB')).astype(int)
CX, CY = 518.5, 588.8
CLARO = np.array([66, 0, 2]); ESCURO = np.array([40, 0, 0])
def faixas(y):
    c0 = (np.abs(A[y] - ESCURO).sum(-1) < 8); c1 = (np.abs(A[y] - CLARO).sum(-1) < 8)
    d = np.diff(np.r_[0, c0.astype(int), 0]); s = np.nonzero(d == 1)[0]; e = np.nonzero(d == -1)[0]
    out = []
    for s_, e_ in zip(s, e):
        # só aceita se as duas bordas encostam em CLARO (borda real, não cortada por desenho)
        if s_ > 0 and e_ < 1024 and c1[s_ - 1] and c1[e_]: out.append((s_ - 0.5, e_ - 0.5))
    return out
LINHAS = list(range(745, 769)) + list(range(928, 969))
def ajusta():
    # chave de cada listra: posição do centro projetada na linha 958
    pts = {}
    for y in LINHAS:
        for l, r in faixas(y):
            c = (l + r) / 2; k = CX + (c - CX) * (958 - CY) / (y - CY)
            pts.setdefault(int(round(k / 12)), []).append((y, l, r))
    lst = []
    for k, v in sorted(pts.items()):
        v = np.array(v)
        if len(v) < 10 or v[:, 0].min() > 900 or v[:, 0].max() < 900: continue   # precisa ter dos dois lados
        bl = np.polyfit(v[:, 0], v[:, 1], 1); br = np.polyfit(v[:, 0], v[:, 2], 1)
        res = max(np.abs(np.polyval(bl, v[:, 0]) - v[:, 1]).max(), np.abs(np.polyval(br, v[:, 0]) - v[:, 2]).max())
        lst.append((bl, br, len(v), res))
    return lst
LST = ajusta()
def modelo(H=1024, W=1024, y0=0, y1=1024):
    yy, xx = np.mgrid[y0:y1, 0:W]
    esc = np.zeros(yy.shape, bool)
    for bl, br, _, _ in LST:
        esc |= (xx >= np.polyval(bl, yy)) & (xx <= np.polyval(br, yy))
    out = np.where(esc[..., None], ESCURO, CLARO)
    return out, esc
if __name__ == '__main__':
    for bl, br, n, res in LST: print('listra', np.round(bl, 3), np.round(br, 3), n, 'resíduo', round(res, 2))
    m, _ = modelo(y0=735, y1=975)
    reg = A[735:975]
    conhecido = (np.abs(reg - CLARO).sum(-1) < 8) | (np.abs(reg - ESCURO).sum(-1) < 8)
    print('acerto nas áreas conhecidas', round(((np.abs(m - reg).sum(-1) < 8) & conhecido).sum() / conhecido.sum(), 4))
