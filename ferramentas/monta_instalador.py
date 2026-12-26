"""Gera instalador/DemonTurf_PTBR.iss (modelo Scarygirl, com lista de arquivos e SHA-1) e o LEIAME;
copia saida/<dt|ns|tw>/ para instalador/arquivos/ com o caminho a partir da pasta do Demon Turf.
Compilar: ISCC.exe DemonTurf_PTBR.iss  (e /DTeste para o teste em cópia)."""
import hashlib, os, re, shutil

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
import argparse
_ap = argparse.ArgumentParser(); _ap.add_argument('--versao', default='1.0'); VERSAO = _ap.parse_args().versao
sha = lambda p: hashlib.sha1(open(p, 'rb').read()).hexdigest()

DESTINO = {  # pasta de dados de cada jogo, a partir da pasta do Demon Turf na Steam
    'dt': 'Demon Turf_Data\\Demon Turf\\Demon Turf_Data',
    'ns': 'Demon Turf_Data\\Demon Turf Neon Splash\\Demon Turf NEON SPLASH_Data',
    'tw': 'Demon Turf_Data\\Demon Turf Tower\\Demon Turf TOWER_Data',
    'lancador': 'Demon Turf_Data',
}
if os.path.isdir('instalador/arquivos'): shutil.rmtree('instalador/arquivos')
lista = []
for j, dest in DESTINO.items():
    for d, _, fs in os.walk(f'saida/{j}'):
        for f in sorted(fs):
            p = os.path.join(d, f); rel = os.path.relpath(p, f'saida/{j}')
            alvo = dest + '\\' + rel.replace('/', '\\')
            lista.append((alvo, sha(os.path.join('backup', j, rel)), sha(p)))
            q = os.path.join('instalador', 'arquivos', alvo.replace('\\', '/'))
            os.makedirs(os.path.dirname(q), exist_ok=True)
            shutil.copyfile(p, q)
lista.sort()
assert len(lista) == 224, len(lista)

s = open('instalador/modelo/modelo_base.iss', encoding='utf-8-sig').read()  # modelo comum dos instaladores Flash21
s = s.replace('#define AppVer "1.0"', f'#define AppVer "{VERSAO}"')


def t(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b)


def corta(a, b, novo=''):
    global s
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + novo + s[j:]


corta('; Instalador da', '\n#define AppVer', f"""; Instalador da tradução PT-BR de Demon Turf (Steam): os 3 jogos da pasta (Demon Turf, Neon Splash e Tower)
; Compilar: ISCC.exe DemonTurf_PTBR.iss   (antes: a cadeia de ferramentas e ferramentas\\monta_instalador.py)
; Troca {len(lista)} arquivos (bundles com textos, fontes, imagens e 2 vídeos; resources.assets com o roteiro; level*; global-metadata.dat com os textos do código).
; Originais em PTBR_Traducao\\original. Desinstalar devolve os originais.
""")
t('"Scarygirl-PTBR"', '"DemonTurf-PTBR"')
t('5C6A2F31-0000-4B8E-9D27-202370A1B0AA', '7D2E9B44-0000-4C1A-A3F6-1325900B00AA')
t('5C6A2F31-8E41-4B8E-9D27-202370A1B062', '7D2E9B44-61C5-4C1A-A3F6-132590011D7F')
t('Scarygirl_Traducao', 'DemonTurf_Traducao')
FIM = ('É só abrir o jogo pela Steam. O português entra no lugar do inglês nos três jogos (Demon Turf, Neon Splash e Tower).%n%n'
       'As vozes continuam como no original, e as conquistas da Steam não são afetadas.%n%n'
       'Se a Steam restaurar os arquivos, execute este instalador de novo.')
corta('WelcomeLabel2=', 'BeveledLabel=', f"""WelcomeLabel2=Este assistente vai instalar em Demon Turf (versão Steam) a tradução para português do Brasil, feita a partir do inglês, o idioma original do jogo.%n%nVale para os três jogos da pasta do Demon Turf: o jogo principal, o Neon Splash e o Tower. Textos: diálogos, menus, opções, tutoriais, loja, nomes de fases, recordes e créditos, além das placas, cartazes e telões com texto.%n%nFeche o jogo antes de continuar.
FinishedHeadingLabel=Tradução instalada!
FinishedLabel={FIM}
FinishedLabelNoIcons={FIM}
""")
linhas = ''.join(f"  Lista[{i}] := '{a}'; ShaO[{i}] := '{o}'; ShaP[{i}] := '{p}';\n" for i, (a, o, p) in enumerate(lista))
corta('procedure InitLista;', 'function JogoEm(Dir: String): Boolean;', f"""procedure InitLista;
begin
  if GetArrayLength(Lista) > 0 then exit;
  SetArrayLength(Lista, {len(lista)}); SetArrayLength(ShaO, {len(lista)}); SetArrayLength(ShaP, {len(lista)});
{linhas}end;

""")
corta('  GAMEDIR =', '  GUARDA =', "  GAMEDIR = 'Demon Turf';\n  GAMEEXE = 'Demon Turf.exe';\n  PASTA = '';\n  GAM = 'Demon Turf_Data\\Demon Turf\\Demon Turf.exe';\n")
t("DirExists(AddBackslash(Dir) + 'Maps\\eng');", "DirExists(AddBackslash(Dir) + 'Demon Turf_Data\\Demon Turf Tower') and\n            DirExists(AddBackslash(Dir) + 'Demon Turf_Data\\Demon Turf Neon Splash');")
t("'Selecione o executável de Scarygirl.'", "'Selecione o executável de Demon Turf.'")
t("'Scarygirl|'", "'Demon Turf|'")
t('Não encontrei os arquivos do jogo (pastas Games e Maps) na pasta do executável escolhido.',
  'Não encontrei os três jogos (Demon Turf, Neon Splash e Tower) dentro da pasta Demon Turf_Data do executável escolhido.')
t('Scarygirl', 'Demon Turf')
assert not re.search(r'Scarygirl|narrador|Games e Maps|\.loc|\.gam', s), \
    re.findall(r'.*(?:Scarygirl|narrador|Games e Maps|\.loc|\.gam).*', s)
open('instalador/DemonTurf_PTBR.iss', 'w', encoding='utf-8-sig').write(s)

open('instalador/LEIAME.txt', 'w', encoding='utf-8-sig').write(f"""DEMON TURF - TRADUÇÃO PT-BR v{VERSAO}
================================

Tradução PT-BR: Flash21
Apoie o tradutor (opcional): https://livepix.gg/flash21
Arquivos da tradução: https://github.com/Flash2021/DemonTurf-PTBR

Jogo original: Demon Turf, da Fabraz / Playtonic Friends (versão Steam).

O QUE É INSTALADO
A tradução vale para os três jogos que vêm na pasta do Demon Turf:
o jogo principal, o Demon Turf: Neon Splash e o Demon Turf Tower
(os dois últimos abrem pelo menu do próprio Demon Turf). O launcher,
a tela de escolha do jogo que abre primeiro, também está traduzido.

Textos em português: todos os diálogos, nomes de personagens, menus,
opções, tutoriais e lista de golpes, loja, mods, tinturas, mascotes,
fotos, nomes de fases, desafios, recordes, dicas, avisos, a galeria de
bastidores e os créditos. A tradução foi feita a partir do inglês, o
idioma original do jogo.

Também foram traduzidas as imagens com texto, refeitas com as letras
e as cores do próprio jogo: placas, cartazes ("Beebz para Rainha",
Fábrica de Esgoto, "Resista!"), grafites, letreiros (Fliperama do Vlad,
Coliseu, Pós-Esqui), os telões da pista de esqui, o logo do Super Mega
Futegolfe Demoníaco Deluxe, a tela "INICIANDO..." e as placas do Tower.
A fonte principal ganhou os acentos que faltavam.

Continuam no original: o logotipo do jogo e os da abertura, os nomes nos
créditos, o grafite "ARMADAY4LIFE" (nome da gangue), os cartazes em
japonês, o anúncio no telão da cidade, os vídeos da galeria de
bastidores (filmagens de versões antigas do jogo) e o que a Steam mostra
fora do jogo. As vozes não mudam.

As conquistas da Steam e os jogos salvos não são afetados.

Se você tiver o Neon Splash ou o Tower instalados como jogos separados
na Steam, essas cópias separadas continuam em inglês: este instalador
traduz as versões que ficam dentro da pasta do Demon Turf.

COMO INSTALAR
1. Feche o jogo.
2. Execute o instalador. Ele procura o jogo sozinho; confira o caminho
   do "Demon Turf.exe" (ou clique em Procurar e selecione o executável
   na pasta do jogo) e clique em Avançar.
3. Abra o jogo pela Steam.

O instalador confere se os arquivos do jogo são da versão esperada
antes de mexer em qualquer coisa. Ele guarda uma cópia dos arquivos
originais (cerca de 2 GB) para poder desinstalar.

COMO DESINSTALAR
Painel de Controle > Programas > "Demon Turf - Tradução PT-BR".
Os arquivos do jogo voltam a ser os originais.

SE A STEAM ATUALIZAR O JOGO
Se a Steam restaurar os arquivos, basta executar o instalador de novo.
Se ele disser que um arquivo não é da versão esperada, o jogo recebeu
uma atualização e a tradução precisa ser ajustada.
""")
print('ok', len(lista), 'arquivos')
