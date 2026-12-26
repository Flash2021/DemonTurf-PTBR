import numpy as np, os
from PIL import Image, ImageDraw, ImageFont
from scipy.optimize import minimize
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FT = os.path.join(RAIZ, 'extraido', 'fontes')
def render(l1, l2, fonte, p, W=250, H=141, S=4):
    size, ang, x, y, sx, sp, shear = p
    f = ImageFont.truetype(os.path.join(FT, fonte), max(4, int(size * S)))
    tw = int(max(400, W * 1.3) * S); th = int(max(200, H * 0.8) * S)
    im = Image.new('L', (tw, th), 0); d = ImageDraw.Draw(im)
    d.text((10 * S, 10 * S), l1, font=f, fill=255, anchor='lt'); d.text((10 * S, 10 * S + sp * S), l2, font=f, fill=255, anchor='lt')
    # condensar + endireitar itálico + girar, ancorado no canto (10,10)
    im = im.transform(im.size, Image.AFFINE, (1 / sx, -shear, 10 * S - 10 * S / sx, 0, 1, 0), resample=Image.BILINEAR)
    im = im.rotate(ang, resample=Image.BILINEAR, center=(10 * S, 10 * S))
    out = Image.new('L', (W * S, H * S), 0); out.paste(im, (int((x - 10) * S), int((y - 10) * S)))
    return np.array(out.resize((W, H), Image.BOX)) / 255.0
def alvo(k):
    a = np.array(Image.open(os.path.join(RAIZ, 'texturas', 'orig', f'ski_{k}.png')).convert('RGB')).astype(int)
    return (a.min(-1) > 215).astype(float), a
