# Troca VideoClips nos bundles.  Uso: aplica_videos.py <dt|ns|tw>
# Tabela: videos/lista.tsv (jogo<TAB>bundle<TAB>nome do VideoClip<TAB>arquivo em videos/pt)
# Reescreve o .resource do bundle com todos os clipes (novos ou originais) em sequência e acerta offset/tamanho.
import UnityPy, os, sys, shutil
from UnityPy.streams import EndianBinaryReader
from UnityPy.helpers.ResourceReader import get_resource_data
sys.path.insert(0, os.path.dirname(__file__))
from story_io import JOGOS, pasta_data
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
j = sys.argv[1]; DATA = pasta_data(JOGOS[j])
por_bundle = {}
for l in open(os.path.join(RAIZ, 'videos', 'lista.tsv'), encoding='utf-8'):
    l = l.rstrip('\r\n')
    if not l or l.startswith('#'): continue
    jj, b, nome, arq = l.split('\t')
    if jj == j: por_bundle.setdefault(b, {})[nome] = arq
for b, mapa in por_bundle.items():
    rel = 'StreamingAssets/aa/StandaloneWindows64/' + b
    orig = os.path.join(DATA, rel); bk = os.path.join(RAIZ, 'backup', j, rel); sai = os.path.join(RAIZ, 'saida', j, rel)
    if not os.path.exists(bk):
        os.makedirs(os.path.dirname(bk), exist_ok=True); shutil.copy2(orig, bk)
    env = UnityPy.load(open(sai if os.path.exists(sai) and os.path.getsize(sai) > 0 else bk, 'rb').read())
    clipes = [o for o in env.objects if o.type.name == 'VideoClip']
    res_nome = None; novo = bytearray(); feitos = 0
    for o in clipes:
        d = o.read(); r = d.m_ExternalResources
        nome_res = r.m_Source.split('/')[-1]
        assert res_nome in (None, nome_res); res_nome = nome_res
        if d.m_Name in mapa:
            dados = open(os.path.join(RAIZ, 'videos', 'pt', mapa[d.m_Name]), 'rb').read(); feitos += 1
        else:
            dados = bytes(get_resource_data(r.m_Source, d.assets_file, r.m_Offset, r.m_Size))
        while len(novo) % 16: novo.append(0)
        t = o.read_typetree()
        t['m_ExternalResources']['m_Offset'] = len(novo); t['m_ExternalResources']['m_Size'] = len(dados)
        o.save_typetree(t); novo += dados
        print(f'  {d.m_Name} offset {t["m_ExternalResources"]["m_Offset"]} tamanho {len(dados)}' + (' <- ' + mapa[d.m_Name] if d.m_Name in mapa else ''))
    assert feitos == len(mapa), (b, feitos, len(mapa))
    velho = env.file.files[res_nome]; rd = EndianBinaryReader(bytes(novo)); rd.flags = velho.flags
    env.file.files[res_nome] = rd
    os.makedirs(os.path.dirname(sai), exist_ok=True)
    dados = env.file.save(packer='original')
    open(sai + '.tmp', 'wb').write(dados); os.replace(sai + '.tmp', sai)
    print(b, 'ok', feitos)
