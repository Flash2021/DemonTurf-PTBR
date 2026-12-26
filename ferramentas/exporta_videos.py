# Exporta os VideoClip de um jogo para uma pasta: exporta_videos.py <j> <pasta>
import UnityPy, os, sys, re, glob
sys.path.insert(0, os.path.dirname(__file__))
from story_io import JOGOS, pasta_data
j, pasta = sys.argv[1], sys.argv[2]; os.makedirs(pasta, exist_ok=True)
D = pasta_data(JOGOS[j]) + '/StreamingAssets/aa/StandaloneWindows64/'
bs = sorted({l.split('\t')[0] for l in open(f'extraido/texturas_{j}.tsv', encoding='utf-8') if l.split('\t')[1] == 'VideoClip'})
for b in bs:
    env = UnityPy.load(D + b)
    for o in env.objects:
        if o.type.name != 'VideoClip': continue
        d = o.read(); nm = re.sub(r'[^\w\- ]', '_', d.m_Name)
        r = d.m_ExternalResources
        from UnityPy.helpers.ResourceReader import get_resource_data
        dados = get_resource_data(r.m_Source, d.assets_file, r.m_Offset, r.m_Size)
        ext = os.path.splitext(d.m_OriginalPath)[1] or '.mp4'
        open(f'{pasta}/{nm}{ext}', 'wb').write(dados); print(nm, ext, len(dados))
