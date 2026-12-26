# Atlas GUI "Blocker Weight Shell": rótulo "Shell" -> "Casco" (GochiHand engrossada, preto, sem suavização).
import os, sys, numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(RAIZ, 'ferramentas'))
from letreiro import mascara_texto, disco
ORIG = Image.open(os.path.join(RAIZ, 'texturas', 'orig', 'gui_shell.png')).convert('RGBA')
a = np.array(ORIG); H, W = a.shape[:2]
blk = (a[..., 3] == 255) & (a[..., :3].sum(-1) < 30)
lab, n = ndimage.label(blk)
caixa = np.zeros((H, W), bool); caixa[46:92, 74:166] = True
palavra = np.zeros((H, W), bool)
for i in range(1, n + 1):
    m = lab == i; ys, xs = np.nonzero(m)
    if (m & caixa).sum() == m.sum(): palavra |= m
def monta(t=44, xy=(119, 86), g=1.0):
    out = a.copy(); out[palavra] = 0
    m = mascara_texto('Casco', os.path.join(RAIZ, 'extraido', 'fontes', 'GochiHand-Regular.ttf'), t, W, H, xy, anchor='ms')
    m = ndimage.binary_dilation(m, disco(g)); out[m] = (0, 0, 0, 255)
    return Image.fromarray(out)
if __name__ == '__main__':
    print('pixels da palavra:', palavra.sum())
    img = monta(); img.save(os.path.join(RAIZ, 'texturas', 'pt', 'gui_shell.png'))
    T = os.environ.get('TEMP', '.') + '/fol/'
    pv = Image.new('RGBA', (694, 201), (255, 255, 255, 255)); pv.alpha_composite(ORIG, (0, 0)); pv.alpha_composite(img, (352, 0)); pv.resize((1388, 402), Image.NEAREST).save(T + 'shell_pv.png')
