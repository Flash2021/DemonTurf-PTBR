# Aplica traducao/pt/falas_*.tsv + traducao/falantes.tsv no Fleece.Story de cada jogo.
# Saída: saida/<jogo>/resources.assets  (lê sempre do backup original)
import sys, os, re, glob, json
sys.path.insert(0, os.path.dirname(__file__))
import story_io

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINHA = re.compile(r'^(\s*)([^:<]{1,30}):(\s?)(.*)$')

def carrega():
    ler = lambda f: [l.rstrip('\r') for l in open(f, encoding='utf-8', newline='').read().split('\n')]
    en = dict(l.split('\t', 1) for l in ler(RAIZ + '/traducao/falas_ids.tsv') if l)
    pt = {}
    for f in sorted(glob.glob(RAIZ + '/traducao/pt/falas_*.tsv')):
        for l in ler(f):
            if l.strip():
                k, v = l.split('\t', 1); pt[k] = v
    mapa = {en[k]: pt[k] for k in en}
    fal = dict(l.split('\t', 1) for l in ler(RAIZ + '/traducao/falantes.tsv') if l.strip())
    return mapa, fal

def traduz_texto(txt, mapa, fal, faltas):
    out = []
    for linha in txt.split('\n'):
        s = linha.strip()
        if not s or s.startswith('<<') or s.startswith('//'):
            out.append(linha); continue
        m = LINHA.match(linha)
        if m:
            ws, nome, sep, corpo = m.groups()
            chave = corpo.rstrip() if corpo.rstrip() in mapa else corpo.strip()
            if chave not in mapa: faltas.append(s); out.append(linha); continue
            nome2 = fal.get(nome.strip(), nome.strip()) if nome.strip() else nome
            out.append(ws + nome2 + ':' + sep + mapa[chave])
        else:
            if s not in mapa: faltas.append(s); out.append(linha); continue
            out.append(linha[:len(linha) - len(linha.lstrip())] + mapa[s])
    return '\n'.join(out)

def main(jogos):
    mapa, fal = carrega()
    for jogo in jogos:
        orig = RAIZ + f'/backup/{jogo}/resources.assets'
        env, o, t, nd = story_io.abre(jogo, orig)
        fo = {f['id']: (f['name'], f['folderId']) for f in t['folders']}
        def pasta(fid):
            s = []
            while fid in fo and fid != 0: s.append(fo[fid][0]); fid = fo[fid][1]
            return '/'.join(reversed(s))
        faltas = []; n = 0
        for p in t['passages']:
            if p['name'] in ('_Sample Dialogue', '_Command Key') or pasta(p['folderId']) in ('Names',) or pasta(p['folderId']).startswith('Other/Cutscene'):
                continue
            novo = traduz_texto(p['text'], mapa, fal, faltas)
            if novo != p['text']: p['text'] = novo; n += 1
        o.save_typetree(t, nd)
        dst = RAIZ + f'/saida/{jogo}'
        os.makedirs(dst, exist_ok=True)
        arq = list(env.files.values())[0]
        open(dst + '/resources.assets', 'wb').write(arq.save())
        print(jogo, 'passagens trocadas:', n, 'sem tradução:', len(faltas), faltas[:5])

if __name__ == '__main__':
    main(sys.argv[1:] or ['dt', 'ns', 'tw'])
