# Aplica os acentos em todas as cópias da Magic Book SDF de um jogo. Uso: aplica_fontes.py <dt|ns|tw>
import sys, os, shutil, UnityPy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_io import JOGOS, pasta_data
from fonte_magicbook import processa
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
j = sys.argv[1]; DATA = pasta_data(JOGOS[j])
# lista vinda da varredura (acha_fontes.py)
blocos = open(RAIZ + '/extraido/fontes_tmp.txt', encoding='utf-8').read().split('### ')[1:]
nome = {'dt': 'Demon Turf/', 'ns': 'Demon Turf Neon Splash/', 'tw': 'Demon Turf Tower/'}[j]
rels = []
for b in blocos:
    if not b.startswith(nome): continue
    for l in b.splitlines()[1:]:
        if 'ChevyRay' in l:
            r = l.split(' ChevyRay')[0].replace('\\', '/')
            if r not in rels: rels.append(r)
for rel in rels:
    orig = os.path.join(DATA, rel); bk = os.path.join(RAIZ, 'backup', j, rel); sai = os.path.join(RAIZ, 'saida', j, rel)
    if not os.path.exists(bk):
        os.makedirs(os.path.dirname(bk), exist_ok=True); shutil.copy2(orig, bk)
    src = sai if os.path.exists(sai) else bk
    env = UnityPy.load(src)
    print(rel, flush=True)
    f = processa(env)
    if not f: print('  nada'); continue
    dados = list(env.files.values())[0].save(packer='original')
    os.makedirs(os.path.dirname(sai), exist_ok=True); open(sai, 'wb').write(dados)
