# Aplica a tradução de interface (traducao/ui_en.tsv + pt/ui_*.tsv) e os nomes de falantes
# nos bundles/assets de um jogo. Uso: aplica_ui.py <dt|ns|tw>
# Lê sempre do backup (backup/<j>/...) se existir, senão do jogo; grava em saida/<j>/<caminho relativo>.
# resources.assets: parte de saida/<j>/resources.assets (já com o roteiro traduzido).
import UnityPy, sys, os, re, json, glob, shutil
from TypeTreeGeneratorAPI import TypeTreeGenerator
from UnityPy.helpers.TypeTreeNode import TypeTreeNode
sys.path.insert(0, os.path.dirname(__file__))
from story_io import JOGOS, pasta_data

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
j = sys.argv[1]
GDIR = JOGOS[j]; DATA = pasta_data(GDIR)

def unesc(s):
    out = []; i = 0
    while i < len(s):
        c = s[i]
        if c == '\\' and i + 1 < len(s):
            n = s[i+1]
            if n in 'nrt\\':
                out.append({'n': '\n', 'r': '\r', 't': '\t', '\\': '\\'}[n]); i += 2; continue
        out.append(c); i += 1
    return ''.join(out)

def linhas(f):
    return [l.rstrip('\r') for l in open(f, encoding='utf-8', newline='').read().split('\n') if l.strip()]

en = {}
for l in linhas(RAIZ + '/traducao/ui_en.tsv'):
    r = l.split('\t'); en[r[0]] = (r[1], r[4])
pt = {}
for f in sorted(glob.glob(RAIZ + '/traducao/pt/ui_*.tsv')):
    for l in linhas(f):
        i, t = l.split('\t', 1); pt[i] = t
MAPA = {}; MAPA_CALL = {}
for i, (campo, t) in en.items():
    if i not in pt: print('FALTA', i); continue
    if pt[i] == '=': continue
    a, b = unesc(t), unesc(pt[i])
    if campo.startswith('call:'): MAPA_CALL[a] = b
    MAPA[a] = b
FALA = {}
for l in linhas(RAIZ + '/traducao/falantes.tsv'):
    r = l.split('\t')
    if len(r) >= 2 and r[1]: FALA[r[0]] = r[1]

FOLHAS = {'m_text', 'm_Text', 'dialogue', 'levelName', 'hint', 'artistStatement', 'description',
          'labelName', 'unlockedLabel', 'completeableLabel', 'challengeLabel', 'label', 'promptContent',
          'petShopHint', 'modShopHint', 'dyeShopHint', 'disclaimerActive', 'disclaimerOver',
          'bindingPromptText', 'nextHexIndicatorContent', 'displayName', 'customText'}
NOME_OK = re.compile(r'(Records(Hair|Dress)?\._values\[\d+\]\.name$)|(\.(warning|pullWarning|escapeWarning|transitionWarning|bellyHitHint|popInDialogue_\w+|warningPopIn_\w+)\.name$)|(Dialogue\[\d+\]\.name$)|(dialogueContent\[\d+\]\.name$)')

cont = {'trocas': 0}
def troca(t, path=''):
    """percorre e troca no lugar; devolve True se mudou"""
    mud = False
    if isinstance(t, dict):
        if 'm_MethodName' in t and 'm_Arguments' in t and isinstance(t['m_Arguments'], dict):
            a = t['m_Arguments']; s = a.get('m_StringArgument')
            if t.get('m_MethodName') in ('set_text', 'ProcessText') and (s in MAPA_CALL or s in MAPA):
                a['m_StringArgument'] = MAPA_CALL.get(s, MAPA.get(s)); cont['trocas'] += 1; mud = True
            return mud
        for k in list(t.keys()):
            v = t[k]; p = path + '.' + k
            if isinstance(v, str):
                ok = False
                if k in FOLHAS and 'PersistentCalls' not in p: ok = True
                elif k == 'name' and NOME_OK.search(p): ok = True
                if ok and v in MAPA:
                    t[k] = MAPA[v]; cont['trocas'] += 1; mud = True
                elif k == 'speakerName' and v in FALA:
                    t[k] = FALA[v]; cont['trocas'] += 1; mud = True
            else:
                if troca(v, p): mud = True
    elif isinstance(t, list):
        for i, v in enumerate(t):
            if isinstance(v, str): continue
            if troca(v, path + '[%d]' % i): mud = True
    return mud

gen = TypeTreeGenerator("2019.4.26f1")
from story_io import metadata
gen.load_il2cpp(open(GDIR + '/GameAssembly.dll', 'rb').read(), open(metadata(GDIR), 'rb').read())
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

# texto em bruto para filtrar rápido quais arquivos podem ter algo
CHAVES = [s.encode('utf-8') for s in list(MAPA)[:0]]
alvos = set(list(MAPA) + list(FALA))
def candidato(path):
    b = open(path, 'rb').read()
    return b

mudados = 0
for dp, dn, fn in os.walk(DATA):
    for f in sorted(fn):
        if 'customscenes_' in f: continue
        if not (f.endswith(('.bundle', '.assets')) or (f.startswith('level') and '.' not in f)): continue
        orig = os.path.join(dp, f); rel = os.path.relpath(orig, DATA).replace('\\', '/')
        bk = os.path.join(RAIZ, 'backup', j, rel)
        if rel == 'resources.assets': src = os.path.join(RAIZ, 'saida', j, 'resources.assets')
        else: src = bk if os.path.exists(bk) else orig
        try: env = UnityPy.load(src)
        except Exception as e: print('ERR', rel, e); continue
        objs = list(env.objects)
        if '/' not in rel and rel != 'globalgamemanagers.assets':
            # scripts (m_Script) destes arquivos ficam no globalgamemanagers.assets da pasta do jogo
            env.load_file(os.path.join(DATA, 'globalgamemanagers.assets'))
        antes = cont['trocas']; mudou = False
        for o in objs:
            if o.type.name != 'MonoBehaviour': continue
            nd = None
            try: t = o.read_typetree()
            except Exception:
                try:
                    ms = o.read(check_read=False).m_Script.read()
                    asm = ms.m_AssemblyName.replace('.dll', ''); full = (ms.m_Namespace + '.' if ms.m_Namespace else '') + ms.m_ClassName
                    nd = nodes(asm, full)
                    t = o.read_typetree(nd) if nd else None
                except Exception: t = None
            if t is None: continue
            if troca(t):
                if nd: o.save_typetree(t, nd)
                else: o.save_typetree(t)
                mudou = True
        if not mudou: continue
        dst = os.path.join(RAIZ, 'saida', j, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if rel != 'resources.assets' and not os.path.exists(bk):
            os.makedirs(os.path.dirname(bk), exist_ok=True); shutil.copy2(orig, bk)
        fobj = env.files.get(src) or list(env.files.values())[0]
        dados = fobj.save(packer='original') if hasattr(fobj, 'signature') and str(getattr(fobj, 'signature', '')).startswith('Unity') else fobj.save()
        open(dst, 'wb').write(dados)
        mudados += 1
        print(rel, cont['trocas'] - antes, flush=True)
print('arquivos', mudados, 'trocas', cont['trocas'])
