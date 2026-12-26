# Acentos PT-BR na ChevyRay - Magic Book SDF (fonte pixel: 12 px de linha, maiúscula 9 px, x-height 5 px).
# Glifo novo = letra base + acento desenhado na grade de pixels da própria fonte, no mesmo traço.
#  - atlas modo SDF (4134): a letra base é copiada da máscara exata do atlas original e o SDF é refeito
#    com a fórmula do original (v = 127.5 + 25.5*distância em px; conferido: erro 0 em todos os glifos);
#  - atlas modo SDF32 (Overlay): contorno fracionário supersampleado (erro <= 5/255 nos glifos originais).
# Uso: fonte_magicbook.py <bundle_entrada> <bundle_saida> [--previa pasta]
import UnityPy, sys, os
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt
from fontTools.ttLib import TTFont
from fontTools.pens.pointInsidePen import PointInsidePen
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sdf_frac import sdf_frac

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TTF = TTFont(RAIZ + '/extraido/magicbook.ttf'); GS = TTF.getGlyphSet(); CM = TTF.getBestCmap()
PX = 4096 / 12

def bits(ch):
    gn = CM[ord(ch)]; adv = TTF['hmtx'][gn][0]; w = int(adv / PX + 0.5)
    s = set()
    for py in range(-4, 13):
        for px in range(-2, w + 1):
            pen = PointInsidePen(GS, ((px + 0.5) * PX, (py + 0.5) * PX)); GS[gn].draw(pen)
            if pen.getResult(): s.add((px, py))
    return s

# acentos em pixels (dx, dy) a partir do canto inferior esquerdo do acento
ACENTO = {'agudo': [(1, 1), (0, 0)], 'grave': [(0, 1), (1, 0)], 'circ': [(1, 1), (0, 0), (2, 0)],
          'til': [(1, 1), (3, 1), (0, 0), (2, 0)], 'cedilha': [(1, 0), (0, -1)]}
MIN, MAI = 6, 10   # linha (py) onde começa o acento: minúsculas 1 px acima da x-height; maiúsculas 1 px acima da maiúscula
NOVOS = {  # caractere: (base, acento, deslocamento x em px, py do acento)
    'á': ('a', 'agudo', 1, MIN), 'à': ('a', 'grave', 1, MIN), 'â': ('a', 'circ', 1, MIN), 'ã': ('a', 'til', 0, MIN),
    'é': ('e', 'agudo', 1, MIN), 'ê': ('e', 'circ', 0, MIN),
    'ó': ('o', 'agudo', 1, MIN), 'ô': ('o', 'circ', 0, MIN), 'õ': ('o', 'til', 0, MIN),
    'ú': ('u', 'agudo', 1, MIN), 'í': ('i', 'agudo', 0, MIN), 'ç': ('c', 'cedilha', 1, -1),
    'Á': ('A', 'agudo', 2, MAI), 'À': ('A', 'grave', 1, MAI), 'Â': ('A', 'circ', 1, MAI), 'Ã': ('A', 'til', 1, MAI),
    'É': ('E', 'agudo', 2, MAI), 'Ê': ('E', 'circ', 1, MAI),
    'Ó': ('O', 'agudo', 2, MAI), 'Ô': ('O', 'circ', 1, MAI), 'Õ': ('O', 'til', 1, MAI),
    'Ú': ('U', 'agudo', 2, MAI), 'Í': ('I', 'agudo', 1, MAI), 'Ç': ('C', 'cedilha', 1, -1),
}
COPIAS = {'“': '"', '”': '"', '‘': "'", '’': "'"}

def pixels_novo(ch):
    b, ac, dx, yb = NOVOS[ch]
    s = bits(b)
    if b == 'i': s = {(x, y) for x, y in s if y < 6}    # i sem pingo
    ac_px = {(x + dx, y + yb) for x, y in ACENTO[ac]}
    return s, ac_px

def sdf_mask(m, pad):
    M = np.pad(m, pad)
    din = distance_transform_edt(M); dout = distance_transform_edt(~M)
    v = np.where(M, 127.5 + 25.5 * din, 127.5 - 25.5 * dout)
    return np.clip(np.floor(v + 0.5), 0, 255).astype(np.uint8)

def processa(env, previa=None):
    feitos = []
    for o in env.objects:
        if o.type.name != 'MonoBehaviour': continue
        try: t = o.read_typetree()
        except Exception: continue
        if 'm_CharacterTable' not in t or 'ChevyRay' not in t.get('m_Name', ''): continue
        modo = t['m_AtlasRenderMode']
        tex_o = [x for x in env.objects if x.assets_file == o.assets_file and x.path_id == t['m_AtlasTextures'][0]['m_PathID']][0]
        tex = tex_o.read(); A = np.array(tex.image)[:, :, 3].copy()
        H, Wd = A.shape
        gl = {g['m_Index']: g for g in t['m_GlyphTable']}
        ch = {c['m_Unicode']: c for c in t['m_CharacterTable']}
        s_px = gl[ch[ord('.')]['m_GlyphIndex']]['m_Metrics']['m_Width']   # 1 px da fonte em unidades
        un = lambda k: round(k * s_px * 64) / 64
        for c_, base in COPIAS.items():
            if ord(c_) not in ch and ord(base) in ch:
                e = dict(ch[ord(base)]); e['m_Unicode'] = ord(c_); t['m_CharacterTable'].append(e); ch[ord(c_)] = e
        ocup = A > 0
        prox = max(gl) + 1; n = 0
        for c_, (b, ac, dx, yb) in NOVOS.items():
            if ord(c_) in ch or ord(b) not in ch: continue
            bg = gl[ch[ord(b)]['m_GlyphIndex']]; bm = bg['m_Metrics']; br = bg['m_GlyphRect']
            base_px, ac_px = pixels_novo(c_)
            b_top = int(round(bm['m_HorizontalBearingY'] / s_px)); b_bot = b_top - int(round(bm['m_Height'] / s_px))
            ys = [y for _, y in ac_px]; xs = [x for x, _ in ac_px]
            top = max(b_top, max(ys) + 1); bot = min(b_bot, min(ys))
            wpx = max(int(round(bm['m_Width'] / s_px)), max(xs) + 1)
            if modo not in (4134, 32806): raise SystemExit('modo de atlas não previsto: %s' % modo)
            if modo == 4134:
                sa = t["m_FaceInfo"]["m_PointSize"] / 12.0
                Bf = lambda k: int(round(k * sa))
                Hh = Bf(top - bot); W = max(br['m_Width'], Bf(wpx))
                m = np.zeros((Hh, W), bool)
                # letra base copiada da máscara do atlas original
                y_img = H - (br['m_Y'] + br['m_Height'])
                bmask = A[y_img:y_img + br['m_Height'], br['m_X']:br['m_X'] + br['m_Width']] >= 128
                if b == 'i':   # tira o pingo: linhas acima de py 5
                    corte = br['m_Height'] - Bf(5 - b_bot)
                    bmask = bmask.copy(); bmask[:max(corte, 0)] = False
                off_b = Hh - Bf(b_bot - bot) - br['m_Height']
                m[off_b:off_b + br['m_Height'], :br['m_Width']] |= bmask
                for x, y in ac_px:
                    r1 = Hh - Bf(y - bot); r0 = Hh - Bf(y + 1 - bot)
                    m[max(r0, 0):r1, Bf(x):Bf(x + 1)] = True
                g = sdf_mask(m, 5); rw, rh = W, Hh; marg = 5
            else:
                hfrac = (top - bot) * s_px; Hh = int(np.ceil(hfrac)); W = int(np.ceil(wpx * s_px))
                oy = max(0.05, Hh - hfrac - 0.17)
                pix = {(x, y) for x, y in base_px | ac_px}
                # sdf_frac mede y a partir do menor y dos pixels; garante que o menor seja 'bot'
                g = sdf_frac(pix | set(), s_px, W, Hh, 0.05, oy + (min(y for _, y in pix) - bot) * s_px, 5)
                rw, rh = W, Hh; marg = 5
            gh, gw = g.shape
            pos = None
            for yy in range(H - gh - 1, 0, -1):
                for xx in range(1, Wd - gw - 1):
                    if not ocup[yy:yy + gh, xx:xx + gw].any(): pos = (xx, yy); break
                if pos: break
            if not pos: raise SystemExit('atlas cheio')
            xx, yy = pos
            A[yy:yy + gh, xx:xx + gw] = np.maximum(A[yy:yy + gh, xx:xx + gw], g)
            ocup[max(yy - 1, 0):yy + gh + 1, max(xx - 1, 0):xx + gw + 1] = True
            rx = xx + marg; ry = H - (yy + marg + rh)
            met = {'m_Width': un(wpx), 'm_Height': un(top - bot), 'm_HorizontalBearingX': bm['m_HorizontalBearingX'],
                   'm_HorizontalBearingY': un(top), 'm_HorizontalAdvance': bm['m_HorizontalAdvance']}
            ng = {'m_Index': prox, 'm_Metrics': met, 'm_GlyphRect': {'m_X': rx, 'm_Y': ry, 'm_Width': rw, 'm_Height': rh},
                  'm_Scale': 1.0, 'm_AtlasIndex': 0}
            t['m_GlyphTable'].append(ng); gl[prox] = ng
            t['m_UsedGlyphRects'].append({'m_X': rx - 4, 'm_Y': ry - 4, 'm_Width': rw + 8, 'm_Height': rh + 8})
            e = dict(ch[ord(b)]); e['m_Unicode'] = ord(c_); e['m_GlyphIndex'] = prox
            t['m_CharacterTable'].append(e); ch[ord(c_)] = e
            prox += 1; n += 1; feitos.append(c_)
        t['m_AtlasPopulationMode'] = 0   # estática: o TMP não reaproveita o espaço dos glifos novos
        print(' ', t['m_Name'], 'modo', modo, 'novos', n)
        o.save_typetree(t)
        novo = Image.fromarray(A, 'L')
        tex.image = Image.merge('RGBA', (novo, novo, novo, novo)); tex.save()
        if previa: novo.save(os.path.join(previa, 'atlas_%d.png' % o.path_id))
    return feitos

if __name__ == '__main__':
    ent, sai = sys.argv[1], sys.argv[2]
    prev = sys.argv[sys.argv.index('--previa') + 1] if '--previa' in sys.argv else None
    env = UnityPy.load(ent)
    f = processa(env, prev)
    print('novos:', ''.join(sorted(set(f))))
    os.makedirs(os.path.dirname(os.path.abspath(sai)), exist_ok=True)
    open(sai, 'wb').write(list(env.files.values())[0].save(packer='original'))
