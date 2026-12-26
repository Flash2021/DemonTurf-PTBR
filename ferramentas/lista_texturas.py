# Lista nomes de Texture2D/Sprite/VideoClip de todos os bundles de um jogo
import UnityPy, glob, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from story_io import JOGOS, pasta_data
j = sys.argv[1]
D = pasta_data(JOGOS[j])
fs = glob.glob(D + '/StreamingAssets/aa/StandaloneWindows64/*.bundle') + glob.glob(D + '/*.assets')
out = open(f'extraido/texturas_{j}.tsv', 'w', encoding='utf-8')
for f in fs:
    try: env = UnityPy.load(f)
    except Exception as e: print('ERRO', f, e); continue
    for o in env.objects:
        if o.type.name in ('Texture2D', 'VideoClip'):
            try: d = o.read()
            except Exception: continue
            nm = getattr(d, 'm_Name', '') or getattr(d, 'name', '')
            w = getattr(d, 'm_Width', '') ; h = getattr(d, 'm_Height', '')
            out.write(f'{os.path.basename(f)}\t{o.type.name}\t{o.path_id}\t{nm}\t{w}x{h}\n')
out.close()
