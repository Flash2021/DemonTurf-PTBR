# Demon Turf — Tradução PT-BR

**Tradução PT-BR: Flash21** · versão 1.0 · para a versão Steam do jogo

Vale para os três jogos da pasta do Demon Turf: o jogo principal, o **Neon Splash** e o **Tower**, além do launcher (a tela de escolha do jogo).

## Baixar

👉 **[Baixe o instalador na página de Releases](https://github.com/Flash2021/DemonTurf-PTBR/releases/latest)** (`DemonTurf_Traducao_PTBR_v1.0.exe`).

1. Feche o jogo.
2. Execute o instalador. Ele encontra o jogo sozinho (ou selecione o `Demon Turf.exe` na pasta do jogo).
3. Abra o jogo pela Steam. O português entra no lugar do inglês nos três jogos.

O instalador guarda uma cópia dos arquivos originais (cerca de 2 GB) para poder desinstalar. Se a Steam restaurar os arquivos do jogo, é só executar o instalador de novo. Para remover, desinstale pelo Windows (Configurações > Aplicativos). Mais detalhes no [LEIAME](instalador/LEIAME.txt).

As cópias separadas do Neon Splash e do Tower na Steam (se você tiver) não são traduzidas: o instalador traduz as versões que ficam dentro da pasta do Demon Turf. As conquistas e os jogos salvos não são afetados.

## Sobre a tradução

Tradução completa para português do Brasil, feita a partir do **inglês**, o idioma original do jogo, sem censura.

- Todos os diálogos (cerca de 1.900 falas), com o jeito de falar de cada personagem
- Menus, opções, tutoriais, lista de golpes, loja, mods, tinturas, mascotes, fotos, nomes de fases, recordes, galeria de bastidores e créditos
- Textos que ficam dentro do código do jogo (`global-metadata.dat`)
- Imagens com texto (31 trocas), refeitas com as letras e as cores do próprio jogo: placas, cartazes ("Beebz para Rainha", Fábrica de Esgoto, "Resista!"), grafites, letreiros (Fliperama do Vlad, Coliseu), o logo do Super Mega Futegolfe Demoníaco Deluxe, a tela "INICIANDO..." e as placas do Tower
- Os dois telões da pista de esqui ("BEM-VINDO AO PÓS-ESQUI"), que são vídeos
- Acentos que faltavam desenhados na fonte principal (Magic Book)
- Caixas de texto com ajuste automático de tamanho onde o português não cabia

Continuam no original: o logotipo do jogo e os da abertura, os nomes nos créditos, o grafite "ARMADAY4LIFE" (nome da gangue), os cartazes em japonês, o anúncio pixelado no telão da cidade, os vídeos da galeria de bastidores e o que a Steam mostra fora do jogo. As vozes não mudam.

![Amostra da tradução no jogo](docs/amostra.jpg)

![Cartaz: original e tradução](docs/comparacao/beebz_para_rainha.png)

![Fliperama do Vlad: original e tradução](docs/comparacao/fliperama.png)

![Fábrica de Esgoto: original e tradução](docs/comparacao/fabrica_de_esgoto.png)

![Telão do Pós-Esqui: original e tradução](docs/comparacao/pos_esqui.png)

## Apoie o tradutor

A tradução é **gratuita**. Se ela te ajudou e você quiser apoiar o trabalho (totalmente opcional):

**LivePix: https://livepix.gg/flash21**

<img src="apoio_livepix.png" alt="QR code do LivePix de Flash21" width="220">

## O que tem neste repositório

Tudo o que é preciso para refazer ou corrigir a tradução, menos os arquivos do jogo (é só ter o jogo instalado pela Steam).

| Pasta | Conteúdo |
|---|---|
| `traducao/` | Texto original e tradução. Diálogos: `falas_ids.tsv` (id e inglês), `falas_en.txt` (roteiro em inglês com cena e personagem) e `pt/falas_*.tsv` (id e português); nomes de quem fala em `falantes.tsv`. Interface: `ui_en.tsv` (id, campo, quantas vezes aparece, jogos, inglês) e `pt/ui_*.tsv` (id e português; `=` mantém o original). Launcher: `pt/lancador.tsv`. Textos do código: `pt/literais.tsv`. Glossário e ficha dos personagens: `glossario.md` |
| `texturas/` | Imagens com texto: `orig/` (recortes do original), `pt/` (as imagens prontas que vão para o jogo), `lista.tsv` (jogo, arquivo, objeto e PNG) e os scripts que montaram cada uma |
| `videos/` | Os dois telões refeitos (`pt/*.mp4`) e a lista de onde entram |
| `extraido/` | Dados de apoio: medidas calculadas para as imagens (`*.npy`), lista dos arquivos com as fontes do jogo e as fontes livres (SIL OFL/Apache) usadas nas imagens |
| `ferramentas/` | Scripts Python e Bash: leitura e gravação do roteiro (Fleece.Story), interface (TextMeshPro/Text nos bundles Addressables), textos do código, fontes, imagens, vídeos, launcher (Mono), medição das caixas de texto, montagem e teste do instalador, fotos da tela no jogo |
| `instalador/` | Script do Inno Setup, LEIAME, imagens e o modelo comum dos instaladores |
| `docs/` | Amostra no jogo, comparações original x tradução e, em `steam/`, o texto e a capa do guia da Steam |

Encontrou um erro? Abra uma *issue* dizendo onde aparece e como está.

## Como refazer a tradução a partir daqui

Requer Windows, Git Bash, Python 3.12, Inno Setup 6 e o jogo instalado pela Steam (com ou sem a tradução).

1. Prepare o ambiente: `python -m venv venv` e `venv/Scripts/pip install -r requirements.txt`.
2. `venv/Scripts/python ferramentas/copia_originais.py "C:/Program Files (x86)/Steam/steamapps/common/Demon Turf"` — copia do jogo os 224 arquivos originais para `backup/` e confere cada um pela assinatura SHA-1 do `.iss`. Se a tradução estiver instalada, ele pega o original da cópia que o instalador guarda em `PTBR_Traducao/original`. Também extrai a fonte Magic Book do jogo e grava a pasta do jogo em `jogo.txt`. Se a Steam tiver atualizado o jogo, ele avisa quais arquivos mudaram.
3. Corrija o que precisar em `traducao/` (o id de cada frase liga o português ao inglês).
4. `ferramentas/montar.sh` (no Git Bash) — monta tudo em `saida/`: roteiro, textos do código, interface, fontes, imagens, vídeos, ajuste das caixas de texto e launcher (uns 25 minutos). Os registros ficam em `teste_jogo/`; `teste_jogo/caixas_<jogo>.txt` lista os textos que passaram da caixa.
5. `venv/Scripts/python ferramentas/monta_instalador.py` (com `--versao 1.1` para mudar a versão) — atualiza a lista de arquivos e assinaturas no `.iss` e o LEIAME e copia `saida/` para `instalador/arquivos/`.
6. Compile `instalador/DemonTurf_PTBR.iss` no Inno Setup 6 (`ISCC.exe`); o instalador sai em `instalador/saida/`. Para testar numa cópia do jogo, compile também com `/DTeste` e confira com `ferramentas/confere_copia.py`.

Para ver o jogo enquanto testa: `ferramentas/tela.py foto <nome>` tira uma foto da tela (em `teste_jogo/`) e `ferramentas/tela.py tecla <tecla> [vezes]` manda teclas para o jogo aberto.

Para refazer uma imagem, rode o script dela em `texturas/` (alguns leem as texturas originais exportadas pelas ferramentas `lista_texturas.py` e `exporta_tex.py` para `extraido/`); depois copie o PNG para `texturas/pt/` e monte de novo. O grafite 3 usa a fonte Ink Free do Windows.

Para voltar ao original, desinstale ou use "Verificar integridade dos arquivos" na Steam.

## Aviso

Tradução feita por fã, gratuita e sem vínculo com as empresas detentoras do jogo.
Demon Turf é um jogo da Fabraz, publicado pela Playtonic Friends; os direitos do jogo, dos textos originais e das imagens originais pertencem a eles.
Este repositório não contém o jogo: é preciso ter a versão Steam original.
