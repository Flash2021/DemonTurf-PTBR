# Renderiza texto com uma fonte TMP de um bundle (limiar 128 do SDF), para conferência visual
import UnityPy, sys, numpy as np
from PIL import Image
bundle, saida = sys.argv[1], sys.argv[2]
frases = ["AÇÃO! ÁGUA, É ÊXITO: ÍMÃ, ÓTIMO, ÔNIBUS, PÕE, ÚLTIMO, À NOITE, CÂMERA", "ação! água, é êxito: ímã, ótimo, ônibus, põe, último, à noite, câmera",
          "Você não pode pular. Ei, Beebzinha! Já pegou a bateria? “Não”, disse ela.", "Coração, informação, pão, mãe, avô, avó, saúde, você, três"]
env = UnityPy.load(bundle)
imgs = []
for o in env.objects:
    if o.type.name != 'MonoBehaviour': continue
    try: t = o.read_typetree()
    except Exception: continue
    if 'm_CharacterTable' not in t or 'ChevyRay' not in t['m_Name']: continue
    A = np.array([x for x in env.objects if x.assets_file == o.assets_file and x.path_id == t['m_AtlasTextures'][0]['m_PathID']][0].read().image)[:, :, 3]
    H = A.shape[0]
    gl = {g['m_Index']: g for g in t['m_GlyphTable']}; ch = {c['m_Unicode']: c for c in t['m_CharacterTable']}
    linhas = []
    for f in frases:
        can = np.zeros((70, 1800), np.uint8); pen = 4.0; base = 52
        for c in f:
            if ord(c) not in ch: pen += 20; can[base-30:base, int(pen)-15:int(pen)-5] = 128; continue
            g = gl[ch[ord(c)]['m_GlyphIndex']]; r = g['m_GlyphRect']; m = g['m_Metrics']
            if r['m_Width']:
                reg = A[H-(r['m_Y']+r['m_Height']):H-r['m_Y'], r['m_X']:r['m_X']+r['m_Width']] >= 128
                x0 = int(round(pen + m['m_HorizontalBearingX'])); y0 = int(round(base - m['m_HorizontalBearingY']))
                can[y0:y0+reg.shape[0], x0:x0+reg.shape[1]][reg] = 255
            pen += m['m_HorizontalAdvance']
        linhas.append(can)
    img = np.vstack(linhas); imgs.append(img)
    print(t['m_Name'])
Image.fromarray(np.vstack(imgs)).save(saida)
