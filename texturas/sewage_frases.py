# Citação do pôster 1 do esgoto: '"Best sludge in the business." / Some Hermit.' -> '"O melhor lodo do ramo." / Um Ermitão Qualquer.'
import os, sys, numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pixelfonte as pf
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
P = 3.28; FX = 1.13
VERM = np.array([214, 0, 0]); AMAR = np.array([232, 171, 5])
def apaga_colunas(out, buraco):
    """preenche cada coluna interpolando entre os pixels conhecidos acima e abaixo (fundo de faixas verticais)."""
    H, W = buraco.shape
    for x in np.nonzero(buraco.any(0))[0]:
        col = buraco[:, x]; ys = np.nonzero(~col)[0]
        for c in range(3): out[col, x, c] = np.interp(np.nonzero(col)[0], ys, out[ys, x, c])
    return out
def desenha(out, txt, i0, j_topo, fy, cor, cores_pal=None):
    m = pf.linha(txt); H, W = out.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    J = np.floor((yy - fy) / P).astype(int) - j_topo; I = np.floor((xx - FX) / P).astype(int) - i0
    ok = (J >= 0) & (J < m.shape[0]) & (I >= 0) & (I < m.shape[1])
    txt_px = np.zeros((H, W), bool); txt_px[ok] = m[J[ok], I[ok]]
    som = np.zeros((H, W), bool); Js, Is = J - 1, I - 1
    ok2 = (Js >= 0) & (Js < m.shape[0]) & (Is >= 0) & (Is < m.shape[1]); som[ok2] = m[Js[ok2], Is[ok2]]
    out[som & ~txt_px] = (8, 6, 6); out[txt_px] = cor
    return out, m.shape[1]
def monta(a):
    out = a.copy()
    reg = np.zeros(a.shape[:2], bool); reg[10:70, 595:990] = True
    texto = ((a[..., 0] > 90) & (a[..., 1] < 60) & (a[..., 0] > a[..., 2] + 50) | (a[..., 0] > 140) & (a[..., 1] > 90) & (a[..., 2] < 70) & (a[..., 0] > a[..., 2] + 80)) & reg
    sombra = ndimage.binary_dilation(texto, np.ones((9, 9), bool)) & (a.sum(-1) < 40) & reg
    buraco = (ndimage.binary_dilation(texto, np.ones((9, 9), bool)) | ndimage.binary_dilation(sombra, iterations=1)) & reg
    out = apaga_colunas(out, buraco)
    # linha vermelha: topo das maiúsculas na célula 5 (fy 0.8); amarela: célula 13 (fy 2.58). índice pf: topo=2
    out, w1 = desenha(out, '"O melhor lodo do ramo."', 183, 5 - 2, 0.8, VERM)
    out, w2 = desenha(out, 'Um Ermitão Qualquer.', 183, 13 - 2, 2.58, AMAR)
    return out, w1, w2
if __name__ == '__main__':
    a = np.array(Image.open(os.path.join(RAIZ, 'texturas', 'pt', 'sewage1.png')).convert('RGB')).astype(float)
    o = np.array(Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'sewage1.png')).convert('RGB')).astype(float)
    out, w1, w2 = monta(a); print('larguras', w1, w2, 'fim x', round(FX + (183 + w1) * P), round(FX + (183 + w2) * P))
    Image.fromarray(out.astype(np.uint8)).save(os.path.join(RAIZ, 'texturas', 'pt', 'sewage1_frase.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGB', (400, 130)); pv.paste(Image.fromarray(o[5:70, 590:990].astype(np.uint8)), (0, 0)); pv.paste(Image.fromarray(out[5:70, 590:990].astype(np.uint8)), (0, 65))
    pv.resize((1200, 390), Image.NEAREST).save(T + 'sew_q.png')
