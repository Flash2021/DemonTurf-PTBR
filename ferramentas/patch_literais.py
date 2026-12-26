# Traduz literais de string do código (global-metadata.dat, il2cpp v24).
# Uso: patch_literais.py <dt|ns|tw>
# Origem: backup/<j>/il2cpp_data/Metadata/global-metadata.dat (ou o do jogo, que vira backup).
# Saída: saida/<j>/il2cpp_data/Metadata/global-metadata.dat
# O bloco de dados das strings é refeito; se crescer, vai para o fim do arquivo.
import os, sys, struct, shutil
sys.path.insert(0, os.path.dirname(__file__))
from story_io import JOGOS, pasta_data

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL = os.path.join('il2cpp_data', 'Metadata', 'global-metadata.dat')

def carrega_mapa():
    m = {}
    for l in open(os.path.join(RAIZ, 'traducao', 'pt', 'literais.tsv'), encoding='utf-8'):
        l = l.rstrip('\n')
        if not l: continue
        en, pt = l.split('\t')
        en = en.replace('\\n', '\n'); pt = pt.replace('\\n', '\n')
        if en in m and m[en] != pt: raise SystemExit('duplicado com traduções diferentes: ' + en)
        m[en] = pt
    return m

def main(j):
    orig = os.path.join(pasta_data(JOGOS[j]), REL)
    bk = os.path.join(RAIZ, 'backup', j, REL)
    sai = os.path.join(RAIZ, 'saida', j, REL)
    if not os.path.exists(bk):
        os.makedirs(os.path.dirname(bk), exist_ok=True); shutil.copy2(orig, bk)
    d = bytearray(open(bk, 'rb').read())
    sanity, ver = struct.unpack_from('<Ii', d, 0)
    assert sanity == 0xFAB11BAF and ver == 24, (hex(sanity), ver)
    slo, slc, sdo, sdc = struct.unpack_from('<iiii', d, 8)
    n = slc // 8
    mapa = carrega_mapa()
    usados = set(); trocas = 0
    novo = bytearray(); ents = []; esperado = []
    for i in range(n):
        ln, off = struct.unpack_from('<II', d, slo + i * 8)
        b = bytes(d[sdo + off: sdo + off + ln])
        s = b.decode('utf-8')
        if s in mapa:
            b = mapa[s].encode('utf-8'); usados.add(s); trocas += 1
        ents.append((len(b), len(novo))); novo += b; esperado.append(b)
    if len(novo) <= sdc:
        novo_off = sdo
        d[sdo:sdo + sdc] = bytes(novo) + b'\0' * (sdc - len(novo))
    else:
        while len(d) % 8: d.append(0)
        novo_off = len(d); d += novo
        while len(d) % 8: d.append(0)
    for i, (ln, off) in enumerate(ents):
        struct.pack_into('<II', d, slo + i * 8, ln, off)
    struct.pack_into('<ii', d, 16, novo_off, len(novo))
    os.makedirs(os.path.dirname(sai), exist_ok=True)
    open(sai, 'wb').write(d)
    # verificação: relê e confere cada literal
    d2 = open(sai, 'rb').read()
    slo2, slc2, sdo2, sdc2 = struct.unpack_from('<iiii', d2, 8)
    for i in range(n):
        ln, off = struct.unpack_from('<II', d2, slo2 + i * 8)
        assert d2[sdo2 + off: sdo2 + off + ln] == esperado[i], i
    print(f'{j}: {trocas} literais trocados de {n}; dados {sdc} -> {len(novo)} bytes; '
          f'{"no lugar" if novo_off == sdo else "no fim do arquivo"}')
    return usados

if __name__ == '__main__':
    tot = set()
    for j in sys.argv[1:]: tot |= main(j)
    faltam = [k for k in carrega_mapa() if k not in tot]
    if faltam: print('Não encontrados em nenhum jogo:', faltam)
