# Mede textos TMP traduzidos vs caixa. Uso: confere_caixas.py <dt|ns|tw>
import sys, os, re, UnityPy, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
j = sys.argv[1]
FONTES = {}
def carrega_fontes(env):
    for o in env.objects:
        if o.type.name != 'MonoBehaviour': continue
        try: t = o.read_typetree()
        except Exception: continue
        if 'm_CharacterTable' not in t: continue
        fi = t['m_FaceInfo']; gl = {g['m_Index']: g['m_Metrics']['m_HorizontalAdvance'] for g in t['m_GlyphTable']}
        adv = {c['m_Unicode']: gl.get(c['m_GlyphIndex'], 0) for c in t['m_CharacterTable']}
        FONTES[o.path_id] = dict(nome=t['m_Name'], ps=fi['m_PointSize'], sc=fi.get('m_Scale', 1.0), lh=fi['m_LineHeight'], adv=adv)
# fontes: varrer saida do jogo (fontes com acento) + backup p/ as demais
base_s = os.path.join(RAIZ, 'saida', j); base_b = os.path.join(RAIZ, 'backup', j)
arqs = []
for dp, dn, fn in os.walk(base_s):
    for f in fn: arqs.append(os.path.relpath(os.path.join(dp, f), base_s))
for rel in arqs:
    if rel.endswith(('.resource', '.ress', '.dat')) or 'globalgamemanagers' in rel: continue
    try: carrega_fontes(UnityPy.load(os.path.join(base_s, rel)))
    except Exception: pass
padrao = max(FONTES.values(), key=lambda f: len(f['adv'])) if FONTES else None
def largura(txt, f, fs, cs, maius):
    s = fs / f['ps'] * f['sc']; w = 0
    for ch in txt:
        if maius: ch = ch.upper()
        a = f['adv'].get(ord(ch))
        if a is None: a = f['adv'].get(32, f['ps'] * 0.5)
        w += a * s + cs * 0.01 * fs
    return w
def limpa(t): return re.sub(r'<[^>]*>', '', t)
def linhas(txt, f, fs, cs, maius, W, wrap):
    n = 0; maior = 0
    for par in limpa(txt).replace('\\n', '\n').split('\n'):
        if not wrap or W <= 0:
            n += 1; maior = max(maior, largura(par, f, fs, cs, maius)); continue
        atual = ''
        for p in par.split(' '):
            cand = (atual + ' ' + p) if atual else p
            if largura(cand, f, fs, cs, maius) <= W or not atual: atual = cand
            else: n += 1; maior = max(maior, largura(atual, f, fs, cs, maius)); atual = p
        n += 1; maior = max(maior, largura(atual, f, fs, cs, maius))
    return n, maior
def comps(caminho):
    env = UnityPy.load(caminho); rts = {}; out = {}; porid = {}
    for o in env.objects:
        if o.type.name == 'RectTransform':
            try: d = o.read_typetree(); rts[d['m_GameObject']['m_PathID']] = d; porid[o.path_id] = d
            except Exception: pass
    def larg(d, eixo, prof=0):
        a0 = d['m_AnchorMin'][eixo]; a1 = d['m_AnchorMax'][eixo]; sd = d['m_SizeDelta'][eixo]
        if a0 == a1: return sd
        pai = porid.get(d['m_Father']['m_PathID'])
        if pai is None or prof > 30: return None
        pw = larg(pai, eixo, prof + 1)
        return None if pw is None else pw * (a1 - a0) + sd
    for d in porid.values():
        w = larg(d, 'x'); h = larg(d, 'y')
        d['_W'] = w; d['_H'] = h
    for o in env.objects:
        if o.type.name != 'MonoBehaviour': continue
        try: d = o.read_typetree()
        except Exception: continue
        if 'm_text' in d and 'm_fontSize' in d: out[o.path_id] = (d, rts.get(d['m_GameObject']['m_PathID']))
    return out
res = []; NEC = {}
for rel in arqs:
    if not rel.endswith(('.bundle', '.assets')) and not re.match(r'.*level\d+$', rel): continue
    bk = os.path.join(base_b, rel)
    if not os.path.exists(bk): continue
    try: S = comps(os.path.join(base_s, rel)); B = comps(bk)
    except Exception as e: print('ERRO', rel, e); continue
    for pid, (d, rt) in S.items():
        if pid not in B or B[pid][0]['m_text'] == d['m_text'] or rt is None: continue
        if rt['_W'] is None or rt['_H'] is None: continue
        f = FONTES.get(d['m_fontAsset']['m_PathID'], padrao)
        mg = d.get('m_margin', {'x': 0, 'z': 0, 'y': 0, 'w': 0})
        W = rt['_W'] - mg['x'] - mg['z']; H = rt['_H'] - mg['y'] - mg['w']
        maius = bool(d.get('m_fontStyle', 0) & 16); cs = d.get('m_characterSpacing', 0); wrap = bool(d['m_enableWordWrapping'])
        fs = d['m_fontSize']; auto = d['m_enableAutoSizing']
        def cabe(txt, fs):
            n, m = linhas(txt, f, fs, cs, maius, W, wrap)
            alt = n * f['lh'] * fs / f['ps'] * f['sc']
            return n, m, alt
        ne, me, ae = cabe(B[pid][0]['m_text'], fs if not auto else d['m_fontSizeMax'])
        def cabe_en_auto(txt):
            n, m, a = cabe(txt, d['m_fontSizeMin'])
            return m <= W + 0.5 and a <= H + 0.5
        if auto:
            t = d['m_fontSizeMax']
            while t > 1:
                n, m, a = cabe(d['m_text'], t)
                if m <= W + 0.5 and a <= max(H, ae) + 0.5: break
                t -= 0.5
            NEC[(rel, pid)] = ('tmpauto', d['m_fontSizeMin'], t)
            if t < d['m_fontSizeMin'] - 0.01 and cabe_en_auto(B[pid][0]['m_text']): res.append((rel, pid, 'AUTO<min', round(t,1), d['m_fontSizeMin'], B[pid][0]['m_text'], d['m_text'], round(W)))
        else:
            n, m, a = cabe(d['m_text'], fs)
            ovf = d.get('m_overflowMode', 0)
            lim_l = max(ne, int(H / (ae / max(ne,1)) + 0.15)); lh_e = ae / max(ne, 1)
            def ok_t(t):
                n_, m_, a_ = cabe(d['m_text'], t)
                return m_ <= W + 0.5 and a_ <= lim_l * lh_e * t / fs + 0.5
            t = fs
            while t > 1 and not ok_t(t): t -= 0.5
            NEC[(rel, pid)] = ('tmp', fs, t)
            if m > W + 0.5 and W > 0 and me <= W + 0.5: res.append((rel, pid, 'LARGO', round(m), round(W), B[pid][0]['m_text'], d['m_text'], ovf))
            elif n > max(ne, int(H / (ae / max(ne,1)) + 0.15)): res.append((rel, pid, 'LINHAS', n, ne, B[pid][0]['m_text'], d['m_text'], round(W), ovf))
vistos = set()
for r in res:
    k = (r[2], r[5], r[6])
    if k in vistos: continue
    vistos.add(k); print(' | '.join(str(x).replace('\n','⏎') for x in r[2:]), '|', os.path.basename(r[0]))
print('total', len(res), 'únicos', len(vistos))

# ---------- Text legado (m_Text + m_FontData) ----------
from PIL import ImageFont
import io
TTF = {}
def carrega_ttf(env):
    for o in env.objects:
        if o.type.name != 'Font': continue
        try: d = o.read_typetree()
        except Exception: continue
        dados = bytes(d.get('m_FontData') or b'')
        if dados: TTF[o.path_id] = (d['m_Name'], dados, d.get('m_LineSpacing', 0), d.get('m_FontSize', 16))
for rel in arqs + []:
    pass
import glob
for p in glob.glob(os.path.join(base_b, '**', '*'), recursive=True):
    if os.path.isfile(p) and not p.endswith(('.resource', '.ress')):
        try: carrega_ttf(UnityPy.load(p))
        except Exception: pass
print('fontes TTF', [v[0] for v in TTF.values()])
cache = {}
def fnt(pid, size):
    k = (pid, size)
    if k not in cache: cache[k] = ImageFont.truetype(io.BytesIO(TTF[pid][1]), max(1, int(round(size))))
    return cache[k]
def comps_leg(caminho):
    env = UnityPy.load(caminho); porid = {}; rts = {}; out = {}
    for o in env.objects:
        if o.type.name == 'RectTransform':
            try: d = o.read_typetree(); rts[d['m_GameObject']['m_PathID']] = d; porid[o.path_id] = d
            except Exception: pass
    def larg(d, eixo, prof=0):
        a0 = d['m_AnchorMin'][eixo]; a1 = d['m_AnchorMax'][eixo]; sd = d['m_SizeDelta'][eixo]
        if a0 == a1: return sd
        pai = porid.get(d['m_Father']['m_PathID'])
        if pai is None or prof > 30: return None
        pw = larg(pai, eixo, prof + 1)
        return None if pw is None else pw * (a1 - a0) + sd
    for o in env.objects:
        if o.type.name != 'MonoBehaviour': continue
        try: d = o.read_typetree()
        except Exception: continue
        if 'm_Text' in d and 'm_FontData' in d:
            rt = rts.get(d['m_GameObject']['m_PathID'])
            out[o.path_id] = (d, None if rt is None else (larg(rt, 'x'), larg(rt, 'y')))
    return out
def mede(txt, pid, size):
    f = fnt(pid, size); ls = []
    for par in re.sub(r'<[^>]*>', '', txt).split('\n'): ls.append(par)
    return f, ls
def cabe_leg(txt, pid, size, W, wrap, lsp):
    f = fnt(pid, size); n = 0; maior = 0
    for par in re.sub(r'<[^>]*>', '', txt).split('\n'):
        if not wrap:
            n += 1; maior = max(maior, f.getlength(par)); continue
        atual = ''
        for p in par.split(' '):
            c = (atual + ' ' + p) if atual else p
            if f.getlength(c) <= W or not atual: atual = c
            else: n += 1; maior = max(maior, f.getlength(atual)); atual = p
        n += 1; maior = max(maior, f.getlength(atual))
    asc, desc = f.getmetrics()
    return n, maior, n * (asc + desc) * lsp
res2 = []; res2_full = []
for rel in arqs:
    bk = os.path.join(base_b, rel)
    if not os.path.exists(bk) or rel.endswith(('.resource', '.ress')): continue
    try: S = comps_leg(os.path.join(base_s, rel)); B = comps_leg(bk)
    except Exception as e: continue
    for pid, (d, wh) in S.items():
        if pid not in B or B[pid][0]['m_Text'] == d['m_Text'] or wh is None or None in wh: continue
        fd = d['m_FontData']; fp = fd['m_Font']['m_PathID']
        if fp not in TTF: continue
        W, H = wh; wrap = fd['m_HorizontalOverflow'] == 0; vtrunc = fd['m_VerticalOverflow'] == 0
        lsp = fd.get('m_LineSpacing', 1.0)
        en = B[pid][0]['m_Text']; pt = d['m_Text']
        if fd['m_BestFit']:
            def ok(t, s):
                n, m, a = cabe_leg(t, fp, s, W, wrap, lsp); return m <= W + 0.5 and a <= H + 0.5
            s = fd['m_MaxSize']
            while s > fd['m_MinSize'] and not ok(pt, s): s -= 1
            if not ok(pt, s) and ok(en, fd['m_MinSize']): res2_full.append((rel, pid, 'LEG-AUTO', en, pt)) or res2.append(('LEG-AUTO<min', fd['m_MinSize'], en, pt, round(W), os.path.basename(rel)))
        else:
            s = fd['m_FontSize']
            def ok_l(t):
                n_, m_, a_ = cabe_leg(pt, fp, t, W, wrap, lsp); n0, m0, a0 = cabe_leg(en, fp, s, W, wrap, lsp)
                return m_ <= W + 0.5 and n_ <= max(n0, int(H / (a0 / max(n0, 1) * t / s) + 0.15))
            t = s
            while t > 1 and not ok_l(t): t -= 1
            NEC[(rel, pid)] = ('leg', s, t)
            n1, m1, a1 = cabe_leg(en, fp, s, W, wrap, lsp); n2, m2, a2 = cabe_leg(pt, fp, s, W, wrap, lsp)
            if m2 > W + 0.5 and m1 <= W + 0.5: res2_full.append((rel, pid, 'LEG-LARGO', en, pt)) or res2.append(('LEG-LARGO', round(m2), round(W), en, pt, os.path.basename(rel)))
            lh1 = a1 / max(n1, 1); cabem = max(n1, int(H / lh1 + 0.15))
            if m2 <= W + 0.5 and n2 > cabem: res2_full.append((rel, pid, 'LEG-LINHAS', en, pt)) or res2.append(('LEG-LINHAS' + ('-CORTA' if vtrunc else ''), n2, n1, en, pt, round(W), os.path.basename(rel)))
v2 = set()
for r in res2:
    k = (r[0], r[-3] if r[0]!='LEG-LINHAS' else r[3], r[4] if False else r)
    kk = (r[0], str(r[2:5]))
    if kk in v2: continue
    v2.add(kk); print(' | '.join(str(x).replace('\n', '⏎') for x in r))
print('legado total', len(res2), 'únicos', len(v2))

marc = []
for r in res: marc.append([r[0], r[1], r[2]] + list(NEC.get((r[0], r[1]), ('?', 0, 0))) + [r[5], r[6]])
for r in res2_full: marc.append([r[0], r[1], r[2]] + list(NEC.get((r[0], r[1]), ('?', 0, 0))) + [r[3], r[4]])
json.dump(marc, open(os.path.join(RAIZ, 'teste_jogo', f'caixas_{j}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
