# Pasta do Demon Turf na Steam. Ordem: variável DEMONTURF_JOGO, arquivo jogo.txt na raiz (gravado pelo copia_originais.py), padrão da Steam.
import os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PADRAO = 'C:/Program Files (x86)/Steam/steamapps/common/Demon Turf'
def pasta_jogo():
    p = os.environ.get('DEMONTURF_JOGO')
    if not p and os.path.exists(os.path.join(RAIZ, 'jogo.txt')):
        p = open(os.path.join(RAIZ, 'jogo.txt'), encoding='utf-8').read().strip()
    return (p or PADRAO).replace('\\', '/').rstrip('/')
