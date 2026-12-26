# Cartaz "BEEBZ / FOR / QUEEN" -> "BEEBZ / PARA / RAINHA". BEEBZ fica (nome).
# Fonte Jost 900 (ajustada sobre QUEEN e FOR). RAINHA: preto + fio roxo interno (anel 12.5-16.5 px da borda, escalado);
# PARA: preto com fio vazado (mostra o fundo). Sombra = cópia deslocada (8,9) a 50%.
# Fundo: sol de raios (centro 508.7,494.6; cor por ângulo), sombra do BEEBZ reaplicada; moldura/borda refeitas por coluna.
import os, sys, numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beebz_fonte as bf
RAIZ = bf.RAIZ
ORIG = np.array(Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'beebz_poster.png')).convert('RGBA')).astype(float)
a = ORIG[..., :3]; H, W = a.shape[:2]
AM = np.array([209, 160, 43]); LA = np.array([212, 139, 52]); ROXO = np.array([133, 72, 139])
CX, CY = 508.7, 494.6; SH = (8, 9)
_q = np.load(os.path.join(RAIZ, 'extraido', 'beebz_queen_fit.npy'))
QPAR = dict(cap=_q[0], x=_q[1], y=_q[2], tr=_q[3], ang=_q[4])
FPAR = np.load(os.path.join(RAIZ, 'extraido', 'beebz_for_fit.npy'))   # cap, x, y, tr, ang
def desl(m, dx, dy):
    s = np.zeros_like(m); s[dy:, dx:] = m[:H - dy, :W - dx]; return s
def raios():
    Y = np.all(a == AM, -1); O = np.all(a == LA, -1); nb = 2880
    yy, xx = np.mgrid[0:H, 0:W]
    b = ((np.arctan2(yy - CY, xx - CX) + np.pi) / (2 * np.pi) * nb).astype(int) % nb
    ny = np.bincount(b[Y], minlength=nb); no = np.bincount(b[O], minlength=nb)
    # bins vazios: vizinho mais próximo
    ok = (ny + no) > 0; idx = np.arange(nb)
    ehY = np.interp(idx, idx[ok], (ny[ok] > no[ok]).astype(float)) > 0.5
    return np.where(ehY[b][..., None], AM, LA)
def mascaras():
    Q = np.load(os.path.join(RAIZ, 'extraido', 'beebz_Q.npy'))
    blk = np.all(a == 0, -1) & (ORIG[..., 3] > 0)
    red = np.all(a == [181, 73, 73], -1); red[:560] = False; red[:, 700:] = False
    B = (blk & ndimage.binary_dilation(red, iterations=24) | red) & ~Q
    B[871:] = False
    return Q, B, blk
def monta(esc_R=None, esc_P=None):
    Q, B, blk = mascaras()
    fo = bf.texto_rot('FOR', 'Jost.ttf', 900, FPAR[0], FPAR[4], FPAR[1], FPAR[2], FPAR[3]) > 0.3
    Fv = np.load(os.path.join(RAIZ, 'extraido', 'beebz_F.npy'))
    B &= ~ndimage.binary_dilation(fo | Fv, iterations=3)
    qq = bf.texto_rot('QUEEN', 'Jost.ttf', 900, QPAR['cap'], QPAR['ang'], QPAR['x'], QPAR['y'], QPAR['tr']) > 0.3
    velho = ndimage.binary_dilation(Q | qq, iterations=4) | ndimage.binary_dilation(fo, iterations=5)
    velho |= desl(velho, *SH)
    velho &= ~B & (ORIG[..., 3] > 0)
    out = a.copy()
    # interior: raios + sombra do BEEBZ
    interior = np.zeros((H, W), bool); interior[:871] = True
    fundo = raios().astype(float)
    sB = desl(B, *SH) & ~B
    fundo[sB] *= 0.5
    sel = velho & interior
    out[sel] = fundo[sel]
    # moldura e borda (y >= 871): copia da mesma linha, 70 px à esquerda (faixa horizontal uniforme)
    sel2 = velho & ~interior
    ys, xs = np.nonzero(sel2); out[ys, xs] = a[ys, np.clip(xs - 70, 0, W - 1)]
    # --- RAINHA ---
    if esc_R is None:
        # cabe até o fim do QUEEN + o que houver até a moldura direita (x<=812) e abaixo do corpo
        esc_R = 1.0
        while True:
            m = bf.texto_rot('RAINHA', 'Jost.ttf', 900, QPAR['cap'] * esc_R, QPAR['ang'], QPAR['x'], QPAR['y'], QPAR['tr'] * esc_R)
            xs_ = np.nonzero(m.max(0) > 0.5)[0]
            if xs_.max() + SH[0] <= 812 or esc_R < 0.7: break
            esc_R -= 0.01
    if esc_P is None:
        esc_P = 1.0
        while True:
            m = bf.texto_rot('PARA', 'Jost.ttf', 900, FPAR[0] * esc_P, FPAR[4], FPAR[1], FPAR[2], FPAR[3] * esc_P)
            if np.nonzero(m.max(1) > 0.5)[0].max() + SH[1] <= 898 or esc_P < 0.6: break
            esc_P -= 0.01
    print('escala PARA', round(esc_P, 2))
    mR, fR = bf.texto_par('RAINHA', 'Jost.ttf', 900, 200, QPAR['cap'] * esc_R, QPAR['ang'], QPAR['x'], QPAR['y'], QPAR['tr'] * esc_R)
    mP, fP = bf.texto_par('PARA', 'Jost.ttf', 900, 300, FPAR[0] * esc_P, FPAR[4], FPAR[1], FPAR[2], FPAR[3] * esc_P)
    def engrossa(m, r):
        """dilata a máscara em r px mantendo a borda suave."""
        dfora = ndimage.distance_transform_edt(m < 0.5)
        return np.where(m >= 0.5, 1.0, np.clip(r + 0.5 - dfora, 0, 1)) if r > 0 else m
    kP = (FPAR[0] * esc_P) / 87.9
    mR = np.maximum(mR, engrossa(mR, 2.85 * esc_R)); mP = np.maximum(mP, engrossa(mP, 2.85 * kP))
    for m, fino, f, anel_cor in ((mP, fP, kP, None), (mR, fR, esc_R, ROXO)):
        mb = m > 0.5
        s = desl(m, *SH); s = np.clip(s - m, 0, 1) * (1 - B)
        out *= (1 - 0.5 * s[..., None])
        d = ndimage.distance_transform_edt(mb)
        anel = (fino > 0.5) & (d > 2)
        alfa = m * (1 - B)
        if anel_cor is None:
            alfa = alfa * (1 - anel)          # vazado: mostra o fundo (já com a sombra)
            out = out * (1 - alfa[..., None])
        else:
            out = out * (1 - alfa[..., None])
            out[anel & ~B] = anel_cor
    # limpeza: restos do texto antigo perto dele (preto ou sombra que não pertencem ao desenho novo)
    perto = ndimage.binary_dilation(Q | qq | fo, iterations=18) & interior & (ORIG[..., 3] > 0)
    novo = (mR > 0.05) | (mP > 0.05)
    somb_esp = (desl(np.maximum(mR, mP), *SH) > 0.05) | sB
    preto_ok = novo | ndimage.binary_dilation(B, iterations=1)
    fim = out
    eh_preto = fim.sum(-1) < 30
    eh_somb = (np.abs(fim - AM * 0.5).sum(-1) < 12) | (np.abs(fim - LA * 0.5).sum(-1) < 12)
    lixo = perto & ((eh_preto & ~preto_ok) | (eh_somb & ~somb_esp & ~novo))
    fim[lixo] = fundo[lixo]
    return fim, esc_R
if __name__ == '__main__':
    out, e = monta(); print('escala RAINHA', round(e, 3))
    rgba = np.dstack([out, ORIG[..., 3]]).clip(0, 255).round().astype(np.uint8)
    Image.fromarray(rgba, 'RGBA').save(os.path.join(RAIZ, 'texturas', 'pt', 'beebz_poster.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    o = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'beebz_poster.png')).convert('RGBA'); n = Image.fromarray(rgba, 'RGBA')
    pv = Image.new('RGBA', (1120, 400), (255, 255, 255, 255)); pv.alpha_composite(o.crop((240, 520, 800, 920)), (0, 0)); pv.alpha_composite(n.crop((240, 520, 800, 920)), (560, 0))
    pv.save(T + 'beebz_pv.png')
