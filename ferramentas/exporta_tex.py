# exporta Texture2D cujo nome casa com o regex: exporta_tex.py <j> <regex> <pasta>
import UnityPy, os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from story_io import JOGOS, pasta_data
j, rx, pasta = sys.argv[1], re.compile(sys.argv[2], re.I), sys.argv[3]
D = pasta_data(JOGOS[j]) + '/StreamingAssets/aa/StandaloneWindows64/'
os.makedirs(pasta, exist_ok=True)
alvos = {}
for l in open(f'extraido/texturas_{j}.tsv', encoding='utf-8'):
    b, t, pid, nm, wh = l.rstrip('\n').split('\t')
    if t == 'Texture2D' and rx.search(nm): alvos.setdefault(b, []).append(int(pid))
for b, pids in alvos.items():
    f = D + b if os.path.exists(D + b) else pasta_data(JOGOS[j]) + '/' + b
    env = UnityPy.load(f)
    for o in env.objects:
        if o.path_id in pids:
            d = o.read(); nm = re.sub(r'[^\w\- ]', '_', d.m_Name)
            try:
                im = d.image; im.save(f'{pasta}/{nm}__{o.path_id}.png')
                print(nm, im.size)
            except Exception as e: print('ERRO', nm, e)
