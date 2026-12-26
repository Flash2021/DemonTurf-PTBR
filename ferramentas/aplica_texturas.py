# Troca imagens de Texture2D nos bundles.  Uso: aplica_texturas.py <dt|ns|tw>
# Tabela: texturas/lista.tsv  (jogo<TAB>bundle<TAB>path_id<TAB>png relativo a texturas/pt)
# Origem do bundle: saida (se já existir, p.ex. com textos/fontes) senão backup senão jogo.
# Mantém formato e número de mipmaps originais.
import UnityPy, os, sys, shutil
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from story_io import JOGOS, pasta_data

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
j = sys.argv[1]
DATA = pasta_data(JOGOS[j])
por_bundle = {}
for l in open(os.path.join(RAIZ, 'texturas', 'lista.tsv'), encoding='utf-8'):
    l = l.rstrip('\r\n')
    if not l or l.startswith('#'): continue
    jj, b, pid, png = l.split('\t')
    if jj == j: por_bundle.setdefault(b, {})[int(pid)] = png
for b, mapa in por_bundle.items():
    rel = 'StreamingAssets/aa/StandaloneWindows64/' + b
    orig = os.path.join(DATA, rel); bk = os.path.join(RAIZ, 'backup', j, rel); sai = os.path.join(RAIZ, 'saida', j, rel)
    if not os.path.exists(bk):
        os.makedirs(os.path.dirname(bk), exist_ok=True); shutil.copy2(orig, bk)
    src = sai if os.path.exists(sai) else bk
    env = UnityPy.load(src)
    feitos = 0
    for o in env.objects:
        if o.path_id in mapa and o.type.name == 'Texture2D':
            d = o.read()
            im = Image.open(os.path.join(RAIZ, 'texturas', 'pt', mapa[o.path_id])).convert('RGBA')
            assert im.size == (d.m_Width, d.m_Height), (mapa[o.path_id], im.size, d.m_Width, d.m_Height)
            d.set_image(im, target_format=d.m_TextureFormat, mipmap_count=max(1, d.m_MipCount))
            d.save(); feitos += 1
            print(f'  {d.m_Name} ({d.m_TextureFormat}, mips {d.m_MipCount}) <- {mapa[o.path_id]}')
    assert feitos == len(mapa), (b, feitos, len(mapa))
    os.makedirs(os.path.dirname(sai), exist_ok=True)
    dados = env.file.save(packer='original')
    open(sai, 'wb').write(dados)
    print(b, 'ok', feitos)
