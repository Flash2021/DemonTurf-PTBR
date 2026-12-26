# Pôster 2 do esgoto: logo (sewage_logo) + faixa "CLOSED FOR RENOVATIONS" -> "FECHADO PARA REFORMA"
# + citação '"We promise 95% less sludge." / Amazing Queen and Dope Ruler Beebz' -> '"Prometemos 95% menos lodo." / Rainha Incrível e Soberana Irada Beebz'.
# Fonte FiraSans-ExtraBold condensada com o mesmo fator que o texto original precisou para caber na sua caixa.
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sewage_logo as L, sewage_grade as g
RAIZ = g.RAIZ
FONTE = os.path.join(RAIZ, 'extraido', 'fontes', 'FiraSans-ExtraBold.ttf')
AMARELO = np.array([215, 165, 13]); ROXO = np.array([133, 74, 138])
def mascara(txt, cap, sx, S=4):
    """máscara do texto com altura de maiúscula 'cap' px, condensada por sx; retorna (máscara, y do topo das maiúsculas)."""
    f = ImageFont.truetype(FONTE, int(cap * S * 1.45))
    im = Image.new('L', (int(cap * S * 1.45 * len(txt)), int(cap * S * 3)), 0); d = ImageDraw.Draw(im)
    d.text((10, cap * S), txt, font=f, fill=255, anchor='ls')     # baseline em y = cap*S
    bb = d.textbbox((10, cap * S), 'H', font=f, anchor='ls'); caph = bb[3] - bb[1]
    m = np.array(im); ys, xs = np.nonzero(m > 127)
    m = m[:, xs.min():xs.max() + 1]
    esc = cap / caph
    out = Image.fromarray(m).resize((max(1, int(m.shape[1] * esc * sx / S * S)), int(m.shape[0] * esc)), Image.LANCZOS)
    out = out.resize((max(1, int(m.shape[1] * esc * sx)), int(m.shape[0] * esc / S * S)), Image.LANCZOS)
    arr = np.array(out.resize((max(1, int(m.shape[1] * esc * sx / S)), int(m.shape[0] * esc / S)), Image.BOX)) / 255.0
    base = cap / S * esc * S
    return arr, int(round(cap * esc * S / S - cap))  # topo das maiúsculas relativo à linha 0 do array
def mascara2(txt, cap, sx):
    """versão direta: renderiza a 4x e reduz; devolve (alfa float, deslocamento do topo das maiúsculas, largura da tinta)."""
    S = 4; f = ImageFont.truetype(FONTE, 400)
    d0 = ImageDraw.Draw(Image.new('L', (10, 10)))
    bb = d0.textbbox((0, 0), 'H', font=f, anchor='ls'); caph = bb[3] - bb[1]
    k = cap * S / caph
    f = ImageFont.truetype(FONTE, max(8, int(round(400 * k))))
    tb = d0.textbbox((0, 0), txt, font=f, anchor='ls'); capb = d0.textbbox((0, 0), 'H', font=f, anchor='ls')
    w = tb[2] - tb[0] + 8; h = tb[3] - tb[1] + 8
    im = Image.new('L', (w, h), 0); ImageDraw.Draw(im).text((4 - tb[0], 4 - tb[1]), txt, font=f, fill=255, anchor='ls')
    ww = max(1, int(round(w * sx / S))); hh = int(round(h / S))
    arr = np.array(im.resize((ww, hh), Image.BOX)) / 255.0
    topo = (capb[1] - tb[1] + 4) / S          # linha do topo das maiúsculas dentro do array
    cols = np.nonzero(arr.max(0) > 0.5)[0]
    return arr, topo, cols.min(), cols.max()
def ajusta_sx(txt, cap, largura):
    arr, topo, c0, c1 = mascara2(txt, cap, 1.0); return largura / (c1 - c0 + 1)
def cola(out, alfa, x, y, cor):
    h, w = alfa.shape; H, W = out.shape[:2]
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, W), min(y + h, H)
    a_ = alfa[y0 - y:y1 - y, x0 - x:x1 - x][..., None]
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - a_) + np.array(cor, float) * a_
def disco(r):
    k = int(np.ceil(r)); yy, xx = np.ogrid[-k:k + 1, -k:k + 1]; return xx * xx + yy * yy <= r * r
def difusao(out, buraco, it=400):
    ys, xs = np.nonzero(buraco)
    y0, y1, x0, x1 = max(ys.min() - 3, 0), ys.max() + 4, max(xs.min() - 3, 0), xs.max() + 4
    sub = out[y0:y1, x0:x1]; b = buraco[y0:y1, x0:x1]
    _, (iy, ix) = ndimage.distance_transform_edt(b, return_indices=True); sub[b] = sub[iy[b], ix[b]]
    K = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], float) / 4
    for _ in range(it):
        for c in range(3):
            v = ndimage.convolve(sub[..., c], K, mode='nearest'); sub[..., c] = np.where(b, v, sub[..., c])
    out[y0:y1, x0:x1] = sub
def monta():
    o = g.carrega('sewage2.png')
    out = L.renderiza(o)
    out[258:364] = o[258:364]                       # faixa por cima do logo, como no original
    # --- faixa ---
    fx = np.zeros(o.shape[:2], bool); fx[263:359, 0:700] = True
    texto_f = fx & (np.abs(o - AMARELO).sum(-1) > 12)
    out[texto_f] = AMARELO
    # perto da menina: preto a até 6 px da pele é contorno dela; o resto (fim do "S") vira amarelo
    pele = (np.abs(o - [210, 173, 173]).sum(-1) < 40) | (np.abs(o - [172, 133, 133]).sum(-1) < 30)
    dpele = ndimage.distance_transform_edt(~pele)
    zona = np.zeros(o.shape[:2], bool); zona[263:359, 700:760] = True
    resto = zona & (np.abs(o - AMARELO).sum(-1) > 12) & ~pele & (dpele > 6)
    out[resto] = AMARELO
    sx = ajusta_sx('CLOSED FOR RENOVATIONS', 73, 707)
    arr, topo, c0, c1 = mascara2('FECHADO PARA REFORMA', 73, sx)
    larg = c1 - c0 + 1; xc = (15 + 721) / 2
    cola(out, arr, int(round(xc - larg / 2 - c0)), int(round(283 - topo)), (0, 0, 0))
    # --- citação ---
    reg = np.zeros(o.shape[:2], bool); reg[364:446, 205:745] = True
    wh = (o.min(-1) > 200) & reg; pu = (o[..., 0] > 90) & (o[..., 2] > 110) & (o[..., 1] < 90) & reg
    letras = wh | pu
    halo = ndimage.binary_dilation(letras, disco(6.5)) & reg
    menina = np.zeros_like(reg); menina[:, 712:] = True
    buraco = halo & ~(menina & ~ndimage.binary_dilation(letras, disco(6.5)))
    difusao(out, buraco)
    sx1 = ajusta_sx('“We promise 95% less sludge.”', 29 - 6, 478)
    novas = []
    for txt, cap, y_topo, sxx in (('“Prometemos 95% menos lodo.”', 23, 375 + 5, sx1),):
        pass
    # linha 1: altura de maiúscula ≈ 375..403 (com aspas acima); linha 2: 415..434
    l1, t1, a1, b1 = mascara2('“Prometemos 95% menos lodo.”', 24, ajusta_sx('“We promise 95% less sludge.”', 24, 705 - 228 + 1))
    sx2 = ajusta_sx('Amazing Queen and Dope Ruler Beebz', 19, 705 - 299 + 1)
    l2a, t2a, a2a, b2a = mascara2('Rainha Incrível e Soberana Irada ', 19, sx2)
    l2b, t2b, a2b, b2b = mascara2('Beebz', 19, sx2)
    # alinhado à direita em x=705
    x1 = 705 - b1; y1 = int(round(379 - t1))
    xb = 705 - b2b; esp = int(round(5 * sx2)); xa = xb - esp - (b2a + 1) + a2a - a2a
    y2 = int(round(415 - t2a))
    camadas = [(l1, x1, y1, (255, 255, 255)), (l2a, xb - esp - (b2a + 1), y2, (255, 255, 255)), (l2b, xb, int(round(415 - t2b)), tuple(ROXO))]
    H, W = out.shape[:2]
    cont = np.zeros((H, W))
    for al, x, y, c in camadas:
        m = np.zeros((H, W)); h, w = al.shape; m[y:y + h, x:x + w] = al
        cont = np.maximum(cont, ndimage.grey_dilation(m, footprint=disco(5.0)))
    out = out * (1 - cont[..., None]) + 0 * cont[..., None]
    for al, x, y, c in camadas: cola(out, al, x, y, c)
    # a menina fica na frente
    frente = menina & ~ndimage.binary_dilation(letras, disco(7)) & (np.abs(out - o).sum(-1) > 0)
    frente[:364] = False; frente[446:] = False
    out[frente] = o[frente]
    return out, sx
if __name__ == '__main__':
    out, sx = monta(); print('condensação da faixa', round(sx, 3))
    Image.fromarray(out.clip(0, 255).round().astype(np.uint8)).save(os.path.join(RAIZ, 'texturas', 'pt', 'sewage2.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    o = g.carrega('sewage2.png')
    pv = Image.new('RGB', (760, 520)); pv.paste(Image.fromarray(o[200:460, 0:760].astype(np.uint8)), (0, 0)); pv.paste(Image.fromarray(out[200:460, 0:760].clip(0, 255).astype(np.uint8)), (0, 260))
    pv.save(T + 'sew2_pv.png')
