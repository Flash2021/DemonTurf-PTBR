import os, numpy as np
from PIL import Image, ImageDraw, ImageFont
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FT = os.path.join(RAIZ, 'extraido', 'fontes')
def fonte(nome, tam, peso=None):
    f = ImageFont.truetype(os.path.join(FT, nome), int(tam))
    if peso is not None: f.set_variation_by_axes([peso])
    return f
def texto_rot(txt, nome, peso, cap, ang, x, y, track=0.0, W=1024, H=1024, S=3):
    """máscara (H,W) float: texto com altura de maiúscula 'cap', início da linha de base em (x,y), girado 'ang' graus (anti-horário >0)."""
    f = fonte(nome, 200, peso); d0 = ImageDraw.Draw(Image.new('L', (8, 8)))
    bb = d0.textbbox((0, 0), 'H', font=f, anchor='ls'); k = cap * S / (bb[3] - bb[1])
    f = fonte(nome, 200 * k, peso)
    larg = int(sum(d0.textlength(c, font=f) for c in txt) + track * S * len(txt) + 40 * S); alt = int(cap * S * 2.2)
    im = Image.new('L', (larg, alt), 0); d = ImageDraw.Draw(im)
    cx = 20 * S; by = int(cap * S * 1.6)
    for c in txt:
        d.text((cx, by), c, font=f, fill=255, anchor='ls'); cx += d.textlength(c, font=f) + track * S
    im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    # após expand o ponto (20S, by) muda: recalcula pela transformação
    w0, h0 = larg, alt; t = np.radians(ang)
    cx0, cy0 = w0 / 2, h0 / 2; px, py = 20 * S - cx0, by - cy0
    nx = px * np.cos(t) + py * np.sin(t); ny = -px * np.sin(t) + py * np.cos(t)
    ax = im.width / 2 + nx; ay = im.height / 2 + ny
    out = Image.new('L', (W * S, H * S), 0); out.paste(im, (int(round(x * S - ax)), int(round(y * S - ay))))
    return np.array(out.resize((W, H), Image.BOX)) / 255.0

def texto_par(txt, nome, peso, peso_fino, cap, ang, x, y, track=0.0, W=1024, H=1024, S=3):
    """como texto_rot, mas devolve (pesado, fino): o fino de cada letra fica centrado na caixa da letra pesada."""
    f = fonte(nome, 200, peso); d0 = ImageDraw.Draw(Image.new('L', (8, 8)))
    bb = d0.textbbox((0, 0), 'H', font=f, anchor='ls'); k = cap * S / (bb[3] - bb[1])
    f = fonte(nome, 200 * k, peso); ff = fonte(nome, 200 * k, peso_fino)
    larg = int(sum(d0.textlength(c, font=f) for c in txt) + track * S * len(txt) + 40 * S); alt = int(cap * S * 2.2)
    ims = []
    for fo, fino in ((f, False), (ff, True)):
        im = Image.new('L', (larg, alt), 0); d = ImageDraw.Draw(im)
        cx = 20 * S; by = int(cap * S * 1.6)
        for c in txt:
            if fino:
                b1 = d0.textbbox((cx, by), c, font=f, anchor='ls'); b2 = d0.textbbox((cx, by), c, font=ff, anchor='ls')
                dx = ((b1[0] + b1[2]) - (b2[0] + b2[2])) / 2
                d.text((cx + dx, by), c, font=ff, fill=255, anchor='ls')
            else:
                d.text((cx, by), c, font=fo, fill=255, anchor='ls')
            cx += d0.textlength(c, font=f) + track * S
        ims.append(im)
    outs = []
    for im in ims:
        r = im.rotate(ang, resample=Image.BICUBIC, expand=True)
        t = np.radians(ang); cx0, cy0 = larg / 2, alt / 2; px, py = 20 * S - cx0, by - cy0
        nx = px * np.cos(t) + py * np.sin(t); ny = -px * np.sin(t) + py * np.cos(t)
        ax = r.width / 2 + nx; ay = r.height / 2 + ny
        out = Image.new('L', (W * S, H * S), 0); out.paste(r, (int(round(x * S - ax)), int(round(y * S - ay))))
        outs.append(np.array(out.resize((W, H), Image.BOX)) / 255.0)
    return outs
