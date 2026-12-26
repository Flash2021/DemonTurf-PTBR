import numpy as np
from scipy.ndimage import distance_transform_edt
def sdf_frac(pix, s, W, H, ox, oy, pad, ss=16):
    """pix: (x,y) em px da fonte, y para cima a partir de y0=min; retângulo do glifo W x H px do atlas;
    contorno começa em (ox,oy) px do atlas dentro do retângulo. Devolve SDF (H+2pad, W+2pad) linha 0 = topo."""
    Wt, Ht = W + 2*pad, H + 2*pad
    hm = np.zeros((Ht*ss, Wt*ss), bool)
    y0 = min(y for _, y in pix)
    for x, y in pix:
        X0 = (pad + ox + x*s) * ss; X1 = (pad + ox + (x+1)*s) * ss
        Yb0 = (pad + oy + (y-y0)*s) * ss; Yb1 = (pad + oy + (y-y0+1)*s) * ss
        r0 = int(round(Ht*ss - Yb1)); r1 = int(round(Ht*ss - Yb0))
        hm[r0:r1, int(round(X0)):int(round(X1))] = True
    din = distance_transform_edt(hm); dout = distance_transform_edt(~hm)
    d = (din - dout) / ss
    c = d[ss//2::ss, ss//2::ss][:Ht, :Wt]
    return np.clip(np.floor(127.5 + 25.5*c + 0.5), 0, 255).astype(np.uint8)
