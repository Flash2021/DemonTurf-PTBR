"""Copia do jogo para backup/ os arquivos ORIGINAIS que a tradução usa e confere cada um pelo SHA-1 guardado no .iss.
Uso: python ferramentas/copia_originais.py ["C:/Program Files (x86)/Steam/steamapps/common/Demon Turf"]
Se a tradução estiver instalada, pega o original de PTBR_Traducao/original (a cópia que o instalador guarda).
Também extrai a fonte Magic Book (extraido/magicbook.ttf) e grava jogo.txt com a pasta do jogo."""
import os, re, sys, shutil, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import RAIZ, pasta_jogo
JOGO = (sys.argv[1] if len(sys.argv) > 1 else pasta_jogo()).replace('\\', '/').rstrip('/')
if not os.path.exists(JOGO + '/Demon Turf.exe'): sys.exit(f'Não achei "Demon Turf.exe" em {JOGO}')
sha = lambda p: hashlib.sha1(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else None
DESTINO = {'dt': 'Demon Turf_Data/Demon Turf/Demon Turf_Data/', 'ns': 'Demon Turf_Data/Demon Turf Neon Splash/Demon Turf NEON SPLASH_Data/',
           'tw': 'Demon Turf_Data/Demon Turf Tower/Demon Turf TOWER_Data/', 'lancador': 'Demon Turf_Data/'}
iss = open(os.path.join(RAIZ, 'instalador', 'DemonTurf_PTBR.iss'), encoding='utf-8-sig').read()
lista = re.findall(r"Lista\[\d+\] := '([^']+)'; ShaO\[\d+\] := '([0-9a-f]+)'; ShaP\[\d+\] := '([0-9a-f]+)'", iss)
ok = 0; ruins = []
for alvo, so, sp in lista:
    alvo = alvo.replace('\\', '/')
    j = next(k for k, v in sorted(DESTINO.items(), key=lambda kv: -len(kv[1])) if alvo.startswith(v))
    dst = os.path.join(RAIZ, 'backup', j, alvo[len(DESTINO[j]):])
    if sha(dst) == so: ok += 1; continue
    for src in (f'{JOGO}/{alvo}', f'{JOGO}/PTBR_Traducao/original/{alvo}'):
        if sha(src) == so:
            os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copyfile(src, dst); ok += 1; break
    else:
        s = sha(f'{JOGO}/{alvo}')
        ruins.append((alvo, 'é o arquivo TRADUZIDO e não achei o original guardado' if s == sp else
                      'não existe no jogo' if s is None else 'mudou (a Steam atualizou o jogo?)'))
# arquivos do lançador que a tradução não troca, mas que as ferramentas precisam ler junto do level0
for f in ('globalgamemanagers', 'globalgamemanagers.assets', 'resources.assets', 'sharedassets0.assets'):
    shutil.copyfile(f'{JOGO}/Demon Turf_Data/{f}', os.path.join(RAIZ, 'backup', 'lancador', f))
print(f'{ok} de {len(lista)} originais conferidos em backup/')
for a, m in ruins: print('  PROBLEMA:', a, '-', m)
# fonte Magic Book (TTF de dentro do jogo), usada para desenhar os acentos
import UnityPy
env = UnityPy.load(os.path.join(RAIZ, 'backup', 'dt', 'StreamingAssets/aa/StandaloneWindows64/fontscore_assets_all.bundle'))
for o in env.objects:
    if o.type.name == 'Font' and o.path_id == -6224542360751006100:
        os.makedirs(os.path.join(RAIZ, 'extraido'), exist_ok=True)
        dados = bytes(o.read_typetree()['m_FontData'])
        open(os.path.join(RAIZ, 'extraido', 'magicbook.ttf'), 'wb').write(dados)
        print('magicbook.ttf', 'OK' if hashlib.sha1(dados).hexdigest() == '333752095691796812586e187d5cdada18442fcc' else 'DIFERENTE do esperado')
open(os.path.join(RAIZ, 'jogo.txt'), 'w', encoding='utf-8').write(JOGO + '\n')
sys.exit(1 if ruins else 0)
