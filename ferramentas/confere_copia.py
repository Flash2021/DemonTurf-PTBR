# Confere a cópia de teste: confere_copia.py <pt|orig>  -> compara os 224 arquivos (2º arg opcional: pasta do jogo) com saida (pt) ou backup (orig)
import os, sys, hashlib
sha = lambda p: hashlib.sha1(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else 'FALTA'
T = sys.argv[2] if len(sys.argv) > 2 else 'teste_copia/Demon Turf/'
D = {'dt': 'Demon Turf_Data/Demon Turf/Demon Turf_Data', 'ns': 'Demon Turf_Data/Demon Turf Neon Splash/Demon Turf NEON SPLASH_Data',
     'tw': 'Demon Turf_Data/Demon Turf Tower/Demon Turf TOWER_Data', 'lancador': 'Demon Turf_Data'}
ref = 'saida' if sys.argv[1] == 'pt' else 'backup'
ok = ruim = 0
for j, sub in D.items():
    for d, _, fs in os.walk(f'saida/{j}'):
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), f'saida/{j}')
            if sha(os.path.join(ref, j, rel)) == sha(T + sub + '/' + rel): ok += 1
            else: ruim += 1; print('  difere:', j, rel)
print(sys.argv[1], 'iguais', ok, 'diferentes', ruim)
