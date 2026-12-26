# Shark Danger (Neon Splash e Tower): "DANGER" -> "PERIGO" com as próprias letras desenhadas à mão.
# P = R sem a perna; I = haste do D; O = metade direita do D + espelho; E, R, G originais.
# Contorno original mantido; só nos cortes ele é refeito (dilatação 4 px). Sombra = preto alfa 143 deslocado (4,5).
import os, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'shark_danger.png')).convert('RGBA')
A = np.array(ORIG); TOPO = 95
a = A[:TOPO].astype(int); sol = a[..., 3] == 255; red = sol & (a[..., 0] > 100)
H, Wd = sol.shape
lab, n = ndimage.label(red)
# cada pixel de contorno vai para a letra (componente vermelho) mais próxima
_, (iy, ix) = ndimage.distance_transform_edt(~red, return_indices=True)
dono = lab[iy, ix]
def letra(x0, x1):
    ids = [i for i in range(1, n + 1) if x0 <= np.nonzero(lab == i)[1].mean() < x1 and (lab == i).sum() > 50]
    r = np.isin(lab, ids); s = sol & np.isin(dono, ids) & ndimage.binary_dilation(r, iterations=8)
    return r, s
def recorta(r, s):
    xs = np.nonzero(s.any(0))[0]; return r[:, xs.min():xs.max() + 1], s[:, xs.min():xs.max() + 1]
def refaz(r_novo, s_orig, corte):
    # contorno original fora do corte + contorno novo de 4 px em volta do vermelho
    s = (s_orig & ~corte) | ndimage.binary_dilation(r_novo, np.ones((3, 3)), iterations=4) & ~(~ndimage.binary_dilation(s_orig | corte, iterations=6))
    return r_novo, (s | r_novo)
D_r, D_s = letra(0, 82); G_r, G_s = letra(205, 266); E_r, E_s = letra(266, 320); R_r, R_s = letra(320, 400)
Y, X = np.mgrid[0:H, 0:Wd]
# P: corta a perna do R (abaixo de uma curva que fecha a barriga)
xb = 341; yb = np.where(X >= xb, 47 - ((np.clip(X, xb, 366) - xb) / 25.0) ** 2 * 10, 999)
corte = (Y > yb) & (X >= xb)
P_r, P_s = refaz(R_r & ~corte, R_s, corte)
# I: haste do D
corte = X >= 35
I_r, I_s = refaz(D_r & ~corte, D_s, corte)
# O: D da coluna 42 em diante + espelho
xm = 42
Dr_m = D_r.copy(); Dr_m[:, :xm] = False; Ds_m = D_s.copy(); Ds_m[:, :xm] = False
def espelha(m):
    out = m.copy(); w = Wd
    for x in range(xm, w):
        xx = 2 * xm - 1 - x
        if 0 <= xx < w: out[:, xx] |= m[:, x]
    return out
O_r = espelha(Dr_m); O_s = espelha(Ds_m)
G_ = [recorta(*v) for v in [(P_r, P_s), (E_r, E_s), (R_r, R_s), (I_r, I_s), (G_r, G_s), (O_r, O_s)]]
def monta(gap=4):
    larg = sum(g[1].shape[1] for g in G_) + gap * (len(G_) - 1)
    x = int(round((12 + 383) / 2 - larg / 2)); R = np.zeros((H, Wd), bool); S = np.zeros((H, Wd), bool)
    for r, s in G_:
        R[:, x:x + r.shape[1]] |= r; S[:, x:x + s.shape[1]] |= s; x += s.shape[1] + gap
    sh = np.zeros_like(S); sh[5:, 4:] = S[:-5, :-4]; sh &= ~S
    out = A.copy(); top = out[:TOPO]; top[:] = 0
    top[sh] = (0, 0, 0, 143); top[S] = (0, 0, 0, 255); top[R] = (182, 44, 44, 255)
    return Image.fromarray(out), larg
if __name__ == '__main__':
    img, larg = monta(); print('largura', larg)
    img.save(os.path.join(RAIZ, 'texturas', 'pt', 'shark_danger.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (400, 200), (255, 0, 255, 255)); pv.alpha_composite(ORIG.crop((0, 0, 400, 95)), (0, 0)); pv.alpha_composite(img.crop((0, 0, 400, 95)), (0, 100))
    pv.resize((1200, 600), Image.NEAREST).save(T + 'shark_pv.png')
