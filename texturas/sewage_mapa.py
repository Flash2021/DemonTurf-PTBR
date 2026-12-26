import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sewage_grade as g
P, FX, FY = 5.725, 0.6, 5.32
def celulas(a, j0=0, j1=40, i0=0, i1=100):
    M = np.full((j1 - j0, i1 - i0), '.', dtype='<U1')
    for j in range(j0, j1):
        y = FY + (j + 0.5) * P
        for i in range(i0, i1):
            x = FX + (i + 0.5) * P
            if not (0 <= int(y) < a.shape[0] and 0 <= int(x) < a.shape[1]): continue
            c = a[int(y), int(x)]
            M[j - j0, i - i0] = 'G' if (c[1] > c[0] + 12 and c[1] > 95) else ('#' if c.sum() < 45 else '.')
    return M
