# mostra os glifos da Magic Book como grade de pixels
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
import sys
f=TTFont('extraido/magicbook.ttf'); gs=f.getGlyphSet(); cm=f.getBestCmap()
coords=set()
for c in cm:
    g=f['glyf'][cm[c]]
    if g.numberOfContours>0:
        for x,y in g.getCoordinates(f['glyf'])[0]: coords.add(x); coords.add(y)
import math
vals=sorted(coords); 
# passo do pixel = mdc das coordenadas
from functools import reduce
P=4096/12
print('pixel',P,'em',f['head'].unitsPerEm, 'asc',f['hhea'].ascent,'desc',f['hhea'].descent)
def bitmap(ch):
    gn=cm[ord(ch)]; g=f['glyf'][gn]; adv=f['hmtx'][gn][0]
    from fontTools.pens.pointInsidePen import PointInsidePen
    rows=[]
    for py in range(12,-5,-1):
        r=''
        for px in range(0,int(adv/P+0.5)):
            pen=PointInsidePen(gs,((px+0.5)*P,(py+0.5)*P))
            gs[gn].draw(pen); r+='#' if pen.getResult() else '.'
        rows.append(r)
    return rows,int(adv/P+0.5)
for ch in sys.argv[1]:
    rows,a=bitmap(ch); print(repr(ch),'adv',a)
    print('\n'.join(rows))
