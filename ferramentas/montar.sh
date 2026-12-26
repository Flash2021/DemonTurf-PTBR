#!/bin/bash
# Monta TODA a tradução em saida/ a partir de backup/ (rode antes ferramentas/copia_originais.py). Uso: ferramentas/montar.sh
set -e
cd "$(dirname "$0")/.."
P=${PY:-$( [ -x venv/Scripts/python.exe ] && echo venv/Scripts/python.exe || echo python )}
export PYTHONIOENCODING=utf-8
rm -rf saida; mkdir -p teste_jogo
for j in dt ns tw; do $P ferramentas/build_story.py $j; done          # roteiro (resources.assets)
$P ferramentas/patch_literais.py dt ns tw                                # textos do código (global-metadata.dat)
ferramentas/cadeia.sh ns & a=$!; ferramentas/cadeia.sh tw & b=$!; ferramentas/cadeia.sh dt & c=$!
wait $a; wait $b; wait $c   # interface, fontes, imagens, vídeos, caixas
$P ferramentas/lancador.py aplica                                        # launcher
echo "Pronto: saida/. Agora: $P ferramentas/monta_instalador.py e ISCC instalador/DemonTurf_PTBR.iss"
