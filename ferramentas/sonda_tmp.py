import sys, UnityPy
env = UnityPy.load(sys.argv[1]); alvo = sys.argv[2:]
por = {}
for f in env.files.values():
    pass
objs = {o.path_id: o for o in env.objects}
rt_de = {}
for o in env.objects:
    if o.type.name == 'RectTransform':
        d = o.read_typetree(); rt_de[d['m_GameObject']['m_PathID']] = d
for o in env.objects:
    if o.type.name != 'MonoBehaviour': continue
    try: d = o.read_typetree()
    except Exception: continue
    t = d.get('m_text')
    if t is None or not any(a in t for a in alvo): continue
    gid = d['m_GameObject']['m_PathID']; rt = rt_de.get(gid)
    nome = objs[gid].read_typetree()['m_Name'] if gid in objs else '?'
    print(repr(t), nome, 'fs', d['m_fontSize'], 'auto', d['m_enableAutoSizing'], d.get('m_fontSizeMin'), d.get('m_fontSizeMax'),
          'wrap', d['m_enableWordWrapping'], 'ovf', d.get('m_overflowMode'),
          'size', (round(rt['m_SizeDelta']['x']), round(rt['m_SizeDelta']['y'])) if rt else None,
          'anc', (rt['m_AnchorMin'], rt['m_AnchorMax']) if rt else None)
