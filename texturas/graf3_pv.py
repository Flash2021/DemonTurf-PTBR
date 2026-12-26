import os, sys
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
o = Image.open(os.path.join(R, 'texturas', 'orig', 'graf3.png')).convert('RGBA'); n = Image.open(os.path.join(R, 'texturas', 'pt', 'graf3.png')).convert('RGBA')
pv = Image.new('RGBA', (420, 300), (255, 255, 255, 255))
pv.alpha_composite(o.crop((50, 320, 470, 470)), (0, 0)); pv.alpha_composite(n.crop((50, 320, 470, 470)), (0, 150))
pv.resize((1260, 900), Image.NEAREST).save(os.environ['TEMP'] + '/fol/graf3_pv.png')
