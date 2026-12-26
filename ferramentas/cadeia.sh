#!/bin/bash
# Cadeia de um jogo (a partir de backup/ e de saida/<j>/resources.assets já com o roteiro): cadeia.sh <dt|ns|tw>
set -e
cd "$(dirname "$0")/.."
P=${PY:-$( [ -x venv/Scripts/python.exe ] && echo venv/Scripts/python.exe || echo python )}; j=$1
export PYTHONIOENCODING=utf-8
mkdir -p teste_jogo
$P ferramentas/aplica_ui.py $j > teste_jogo/log_ui_$j.txt 2>&1
$P ferramentas/aplica_fontes.py $j > teste_jogo/log_fontes_$j.txt 2>&1
$P ferramentas/aplica_texturas.py $j > teste_jogo/log_tex_$j.txt 2>&1
if [ $j = dt ]; then
  $P ferramentas/malha_retangular.py dt spriteatlases_assets__uiatlas-gui.bundle "Shark Danger" "Do Not Enter Lair" "Blocker Weight Shell" > teste_jogo/log_malha.txt 2>&1
  $P ferramentas/aplica_videos.py dt > teste_jogo/log_videos.txt 2>&1
fi
$P ferramentas/confere_caixas.py $j > teste_jogo/caixas_$j.txt 2>&1
$P ferramentas/ajusta_caixas.py $j > teste_jogo/log_ajusta_$j.txt 2>&1
echo FIM $j
