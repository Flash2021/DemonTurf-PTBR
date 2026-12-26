"""Imagens do instalador com a arte do próprio jogo (arte e logo da biblioteca da Steam):
logo em cima sobre o fundo desfocado, Beebz embaixo. icone.ico e creditos.bmp são os de todos os projetos."""
from PIL import Image, ImageFilter
L = 'C:/Program Files (x86)/Steam/appcache/librarycache/1325900/'
h = Image.open(L + 'library_hero.jpg').convert('RGB')
logo = Image.open(L + 'logo.png').convert('RGBA')
fundo = Image.open(L + 'library_hero_blur.jpg').convert('RGB')
W, H = 410, 785
fw = round(fundo.height * W / H)
can = fundo.crop((fundo.width // 2 - fw // 2, 0, fundo.width // 2 - fw // 2 + fw, fundo.height)).resize((W, H), Image.LANCZOS)
can = can.filter(ImageFilter.GaussianBlur(6))
cena = h.crop((800, 0, 1460, 620)).resize((W, round(620 * W / 660)), Image.LANCZOS)
# funde a borda de cima da cena com o fundo
m = Image.linear_gradient('L').resize(cena.size)
m = m.point(lambda v: min(255, v * 4))
can.paste(cena, (0, H - cena.height), m)
lw = 380; lg = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
can.paste(lg, ((W - lw) // 2, 40), lg)
can.save('instalador/imagens/wizard.bmp')
h.crop((960, 170, 1320, 530)).resize((138, 138), Image.LANCZOS).save('instalador/imagens/wizard_pequena.bmp')
