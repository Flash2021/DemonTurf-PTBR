# Lançador (Mono). lancador.py lista | aplica
import sys, os, json, glob, UnityPy
from TypeTreeGeneratorAPI import TypeTreeGenerator
from UnityPy.helpers.TypeTreeNode import TypeTreeNode
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import pasta_jogo
JOGO = pasta_jogo() + '/Demon Turf_Data'
B = RAIZ + '/backup/lancador'
gen = TypeTreeGenerator('2019.4.26f1')
for dll in glob.glob(JOGO + '/Managed/*.dll'):
    try: gen.load_dll(open(dll, 'rb').read())
    except Exception: pass
cache = {}
def nodes(asm, full):
    k = (asm, full)
    if k in cache: return cache[k]
    try: js = json.loads(gen.get_nodes_as_json(asm, full))
    except Exception: cache[k] = None; return None
    rootn = None; st = []
    for n in js:
        nd = TypeTreeNode(m_Level=n['m_Level'], m_Type=n['m_Type'], m_Name=n['m_Name'], m_ByteSize=0, m_Version=0, m_MetaFlag=n['m_MetaFlag'])
        while st and st[-1].m_Level >= nd.m_Level: st.pop()
        if st: st[-1].m_Children.append(nd)
        else: rootn = nd
        st.append(nd)
    cache[k] = rootn; return rootn
def abre(src):
    env = UnityPy.load(src + '/globalgamemanagers', src + '/globalgamemanagers.assets', src + '/level0')
    return env
def mbs(env):
    for o in env.objects:
        if o.type.name != 'MonoBehaviour' or o.assets_file.name != 'level0': continue
        try:
            sc = o.read(check_read=False).m_Script.read()
            nd = nodes(sc.m_AssemblyName.replace('.dll', ''), (sc.m_Namespace + '.' if sc.m_Namespace else '') + sc.m_ClassName)
            if nd is None: continue
            yield o, nd, o.read_typetree(nd, check_read=False), sc.m_ClassName
        except Exception as e: pass
if sys.argv[1] == 'lista':
    for o, nd, d, cls in mbs(abre(B)):
        for k, v in d.items():
            if isinstance(v, str) and v.strip() and k not in ('m_Name',): print(o.path_id, cls, k, repr(v))
            if isinstance(v, list):
                for i, x in enumerate(v):
                    if isinstance(x, str) and x.strip(): print(o.path_id, cls, f'{k}[{i}]', repr(x))
                    if isinstance(x, dict):
                        for kk, vv in x.items():
                            if isinstance(vv, str) and vv.strip(): print(o.path_id, cls, f'{k}[{i}].{kk}', repr(vv))
if sys.argv[1] == 'fontes':
    env = abre(B); vis = set()
    for o, nd, d, cls in mbs(env):
        if 'm_fontAsset' in d:
            p = d['m_fontAsset']; vis.add((p['m_FileID'], p['m_PathID']))
    print(vis)
    lv = [f for f in env.files.values() if getattr(f, 'name', '') == 'level0'][0]
    print([e.path for e in lv.externals])
if sys.argv[1] == 'acentos':
    env = UnityPy.load(B + '/sharedassets0.assets')
    for o in env.objects:
        if o.path_id in (398, 399):
            raw = o.get_raw_data()
            # tabela de caracteres: busca por unicode simples
            d = o.read_typetree(check_read=False) if False else None
    import re
    gen2 = nodes('Unity.TextMeshPro', 'TMPro.TMP_FontAsset')
    for o in env.objects:
        if o.path_id in (398, 399):
            d = o.read_typetree(gen2, check_read=False)
            u = {c['m_Unicode'] for c in d['m_CharacterTable']}
            print(d['m_Name'], len(u), 'falta:', [c for c in 'áàâãéêíóôõúçÁÀÂÃÉÊÍÓÔÕÚÇ' if ord(c) not in u], 'modo', d.get('m_AtlasPopulationMode'), 'fallbacks', d.get('m_FallbackFontAssetTable'))
if sys.argv[1] == 'aplica':
    import shutil
    S = RAIZ + '/saida/lancador'; os.makedirs(S, exist_ok=True)
    T = {}
    for l in open(RAIZ + '/traducao/pt/lancador.tsv', encoding='utf-8'):
        l = l.rstrip('\r\n')
        if l: a, b = l.split('\t', 1); T[int(a)] = b
    CALL = {'PLAY': 'JOGAR'}  # set_text dos seletores de jogo (Toggle)
    env = abre(B); n = 0; nc = 0
    for o, nd, d, cls in mbs(env):
        if o.path_id in T:
            d['m_text'] = T[o.path_id]; o.save_typetree(d, nd); n += 1
        elif cls == 'Toggle':
            mud = False
            for c in d['onValueChanged']['m_PersistentCalls']['m_Calls']:
                a = c['m_Arguments']
                if c['m_MethodName'] == 'set_text' and a['m_StringArgument'] in CALL:
                    a['m_StringArgument'] = CALL[a['m_StringArgument']]; mud = True; nc += 1
            if mud: o.save_typetree(d, nd)
    print('set_text trocados', nc)
    lv = [f for f in env.files.values() if getattr(f, 'name', '') == 'level0'][0]
    open(S + '/level0', 'wb').write(lv.save())
    print('trocados', n, 'de', len(T))
if sys.argv[1] == 'objeto':
    env = abre(B); alvo = [int(x) for x in sys.argv[2:]]
    for o in env.objects:
        if o.path_id in alvo and o.type.name == 'MonoBehaviour':
            sc = o.read(check_read=False).m_Script.read()
            print(o.path_id, o.assets_file.name, sc.m_AssemblyName, sc.m_Namespace, sc.m_ClassName, flush=True)
            nd = nodes(sc.m_AssemblyName.replace('.dll', ''), (sc.m_Namespace + '.' if sc.m_Namespace else '') + sc.m_ClassName)
            if nd: d = o.read_typetree(nd, check_read=False); print({k: v for k, v in d.items() if not isinstance(v, (bytes,))}, flush=True)
