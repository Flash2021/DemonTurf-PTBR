# Liga o ajuste automático de tamanho nas caixas que o confere_caixas marcou. Uso: ajusta_caixas.py <j>
# (roda sobre a saida; manter DEPOIS de toda a cadeia; ler teste_jogo/caixas_<j>.json)
import sys, os, json, UnityPy
from collections import defaultdict
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
j = sys.argv[1]; MIN = 0.62
marc = json.load(open(os.path.join(RAIZ, 'teste_jogo', f'caixas_{j}.json'), encoding='utf-8'))
por = defaultdict(dict)
for rel, pid, tipo, k, fs, t, en, pt in marc: por[rel][pid] = (tipo, k, fs, t, en, pt)
curtos = []
for rel, alvos in por.items():
    cam = os.path.join(RAIZ, 'saida', j, rel)
    env = UnityPy.load(open(cam, 'rb').read()); mud = 0
    for o in env.objects:
        if o.path_id not in alvos or o.type.name != 'MonoBehaviour': continue
        tipo, k, fs, t, en, pt = alvos[o.path_id]; d = o.read_typetree()
        if 'm_FontData' in d:
            fd = d['m_FontData']; s = fd['m_FontSize']
            fd['m_BestFit'] = 1; fd['m_MaxSize'] = s; fd['m_MinSize'] = max(1, int(s * MIN))
        else:
            s = d['m_fontSize'] if not d['m_enableAutoSizing'] else d['m_fontSizeMax']
            if d['m_enableAutoSizing']: d['m_fontSizeMin'] = min(d['m_fontSizeMin'], round(d['m_fontSizeMax'] * MIN, 1))
            else: d['m_enableAutoSizing'] = 1; d['m_fontSizeMax'] = s; d['m_fontSizeMin'] = round(s * MIN, 1)
        o.save_typetree(d); mud += 1
        base = fs if k != 'tmpauto' else s
        if t < s * MIN - 0.01: curtos.append((round(t / s, 2), en, pt, os.path.basename(rel)))
    if mud:
        dados = list(env.files.values())[0].save(packer='original')
        open(cam + '.tmp', 'wb').write(dados); os.replace(cam + '.tmp', cam)
        print(rel, mud, flush=True)
vis = set()
for c in sorted(curtos):
    if (c[1], c[2]) in vis: continue
    vis.add((c[1], c[2])); print('ENCURTAR', *c, sep=' | ')

# Passo global: todo Text legado com quebra de linha e corte vertical ganha BestFit (sem efeito quando o texto cabe).
base = os.path.join(RAIZ, 'saida', j); tot = 0
for dp, dn, fn in os.walk(base):
    for f in fn:
        if f.endswith(('.resource', '.ress', '.resS', '.dat')) or 'globalgamemanagers' in f: continue
        cam = os.path.join(dp, f)
        dados0 = open(cam, 'rb').read()
        if b'm_FontData' not in dados0 and not f.endswith('.bundle'): continue
        try: env = UnityPy.load(dados0)
        except Exception: continue
        mud = 0
        for o in env.objects:
            if o.type.name != 'MonoBehaviour': continue
            try: d = o.read_typetree()
            except Exception: continue
            fd = d.get('m_FontData')
            if not fd or 'm_Text' not in d: continue
            if fd['m_BestFit'] or fd['m_HorizontalOverflow'] != 0 or fd['m_VerticalOverflow'] != 0: continue
            s = fd['m_FontSize']; fd['m_BestFit'] = 1; fd['m_MaxSize'] = s; fd['m_MinSize'] = max(1, int(s * MIN))
            o.save_typetree(d); mud += 1
        if mud:
            dados = list(env.files.values())[0].save(packer='original')
            open(cam + '.tmp', 'wb').write(dados); os.replace(cam + '.tmp', cam); tot += mud
            print('global', os.path.relpath(cam, base), mud, flush=True)
print('global total', tot)
