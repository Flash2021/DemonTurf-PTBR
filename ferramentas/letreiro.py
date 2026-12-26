# Letreiro "à mão": texto de uma fonte -> máscara sem suavização -> contorno (dilatação) -> sombra (extrusão).
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
def disco(r):
    k = int(np.ceil(r)); y, x = np.ogrid[-k:k + 1, -k:k + 1]; return x * x + y * y <= r * r
def mascara_texto(txt, fonte, tam, W, H, xy, ang=0.0, anchor='la', espaco=0):
    """renderiza em 4x e reduz com limiar (borda dura, como pixel desenhado)"""
    S = 4; im = Image.new('L', (W * S, H * S), 0); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(fonte, tam * S)
    if espaco:
        x, y = xy[0] * S, xy[1] * S
        for ch in txt:
            d.text((x, y), ch, font=f, fill=255, anchor=anchor); x += d.textlength(ch, font=f) + espaco * S
    else:
        d.text((xy[0] * S, xy[1] * S), txt, font=f, fill=255, anchor=anchor)
    if ang:
        im = im.rotate(ang, resample=Image.BICUBIC, center=(xy[0] * S, xy[1] * S))
    im = im.resize((W, H), Image.BOX)
    return np.array(im) > 127
def compoe(out, fill, cor, r_contorno=0, cor_contorno=(0, 0, 0, 255), extrusao=None, cor_sombra=(0, 0, 0, 191)):
    """out: array HxWx4 uint8 (alterado). extrusao: lista de (dx,dy)"""
    solid = ndimage.binary_dilation(fill, disco(r_contorno)) if r_contorno else fill.copy()
    if extrusao:
        sh = np.zeros_like(solid); H, W = solid.shape
        for dx, dy in extrusao:
            t = np.zeros_like(solid); t[dy:, dx:] = solid[:H - dy, :W - dx]; sh |= t
        sh &= ~solid; out[sh] = cor_sombra
    out[solid] = cor_contorno; out[fill] = cor
    return solid
