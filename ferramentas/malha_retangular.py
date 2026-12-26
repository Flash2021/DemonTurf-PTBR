# Troca a malha "tight" de sprites por um retângulo cheio (4 vértices), para o desenho novo não ser cortado.
# Uso: malha_retangular.py <j> <bundle> <nome do sprite>...   (lê a SAIDA, que já deve ter as texturas)
import UnityPy, os, sys, struct
sys.path.insert(0, os.path.dirname(__file__))
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
j, b, nomes = sys.argv[1], sys.argv[2], set(sys.argv[3:])
sai = os.path.join(RAIZ, 'saida', j, 'StreamingAssets', 'aa', 'StandaloneWindows64', b)
env = UnityPy.load(sai); feitos = 0
for o in env.objects:
    if o.type.name != 'Sprite': continue
    t = o.read_typetree()
    if t['m_Name'] not in nomes: continue
    rd = t['m_RD']; vd = rd['m_VertexData']; old = bytes(vd['m_DataSize']); n = vd['m_VertexCount']
    pos = [struct.unpack_from('<3f', old, i * 12) for i in range(n)]
    ib = bytes(rd['m_IndexBuffer']); a_, b_, c_ = struct.unpack_from('<3H', ib, 0)
    def area(p, q, r): return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    sinal = area(pos[a_], pos[b_], pos[c_]) > 0
    tr = rd['textureRect']; R = t['m_Rect']; pv = t['m_Pivot']; ppu = t['m_PixelsToUnits']
    x0 = (tr['x'] - pv['x'] * R['width']) / ppu; x1 = (tr['x'] + tr['width'] - pv['x'] * R['width']) / ppu
    y0 = (tr['y'] - pv['y'] * R['height']) / ppu; y1 = (tr['y'] + tr['height'] - pv['y'] * R['height']) / ppu
    # confere: a malha antiga cabe no retângulo novo
    assert all(x0 - 1e-3 <= p[0] <= x1 + 1e-3 and y0 - 1e-3 <= p[1] <= y1 + 1e-3 for p in pos)
    P = [(x0, y0, 0.0), (x1, y0, 0.0), (x0, y1, 0.0), (x1, y1, 0.0)]
    tris = [(0, 1, 2), (2, 1, 3)]
    tris = [t_ if (area(P[t_[0]], P[t_[1]], P[t_[2]]) > 0) == sinal else (t_[0], t_[2], t_[1]) for t_ in tris]
    data = b''.join(struct.pack('<3f', *p) for p in P); data += b'\0' * ((16 - len(data) % 16) % 16)
    data += b''.join(struct.pack('<2f', 0.0, 0.0) for _ in P)
    vd['m_VertexCount'] = 4; vd['m_DataSize'] = list(data) if isinstance(vd['m_DataSize'], list) else data
    rd['m_IndexBuffer'] = list(struct.pack('<6H', *[i for t_ in tris for i in t_]))
    sm = rd['m_SubMeshes'][0]; sm['indexCount'] = 6; sm['vertexCount'] = 4; sm['firstByte'] = 0
    rd['m_SubMeshes'] = [sm]
    o.save_typetree(t); feitos += 1; print('  malha retangular:', t['m_Name'], f'({n} -> 4 vértices)')
assert feitos == len(nomes), (feitos, nomes)
open(sai, 'wb').write(env.file.save(packer='original')); print(b, 'ok')
