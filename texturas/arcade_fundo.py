# Modelo do fundo de raios do letreiro Arcade: bordas como retas ajustadas, cor pela paridade.
import numpy as np, os
from PIL import Image
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CL, CE = (118, 180, 222), (59, 132, 182)
def modelo():
    a = np.array(Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'arcade.png')).convert('RGB')).astype(int)
    L = np.all(a == CL, -1); D = np.all(a == CE, -1); bg = L | D; H, W = L.shape
    pts = []
    for y in range(0, H):
        for x in np.nonzero(bg[y, 1:] & bg[y, :-1] & (L[y, 1:] != L[y, :-1]))[0] + 1: pts.append((x - 0.5, y))
    pts = np.array(pts, float)
    P = np.load(os.path.join(RAIZ, 'extraido', 'arcade_peaks.npy')); P = P[P[:, 2] > 25]
    retas = []
    for th, rho, _ in P:
        d = np.abs(pts[:, 0] * np.cos(th) + pts[:, 1] * np.sin(th) - rho); sel = pts[d < 4]
        if len(sel) < 20: continue
        for _ in range(3):   # x = m*y + q (retas quase verticais/diagonais)
            m, q = np.polyfit(sel[:, 1], sel[:, 0], 1)
            r = np.abs(pts[:, 0] - (m * pts[:, 1] + q)); sel = pts[r < 2.5]
        retas.append((m, q, len(sel)))
    # remove duplicadas
    retas.sort(key=lambda t: t[0] * H / 2 + t[1]); uni = []
    for m, q, n in retas:
        if not uni or abs((m * H / 2 + q) - (uni[-1][0] * H / 2 + uni[-1][1])) > 8: uni.append((m, q, n))
    Y, X = np.mgrid[0:H, 0:W]
    lado = sum((X > m * Y + q).astype(int) for m, q, _ in uni)
    # paridade -> cor: decide pela maioria dos pixels conhecidos
    par = lado % 2
    claro_se = 1 if (L & (par == 1)).sum() + (D & (par == 0)).sum() > (L & (par == 0)).sum() + (D & (par == 1)).sum() else 0
    img = np.where((par == claro_se)[..., None], np.array(CL), np.array(CE))
    acerto = ((img == a).all(-1) & bg).sum() / bg.sum()
    return img.astype(np.uint8), uni, acerto
if __name__ == '__main__':
    img, uni, ac = modelo(); print(len(uni), 'retas; acerto no fundo conhecido:', round(ac, 4))
    Image.fromarray(img).save(os.environ.get('TEMP', '.') + '/fol/arc_bg.png')
