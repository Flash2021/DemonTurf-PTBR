import UnityPy,sys,os
root=sys.argv[1]
for dp,dn,fn in os.walk(root):
    for f in fn:
        if 'customscenes_' in f or not f.endswith(('.bundle','.assets')): continue
        p=os.path.join(dp,f)
        if b'm_CharacterTable' not in open(p,'rb').read() and not f.endswith('.bundle'): continue
        try: env=UnityPy.load(p)
        except Exception: continue
        for o in env.objects:
            if o.type.name!='MonoBehaviour': continue
            try: t=o.read_typetree()
            except Exception: continue
            if 'm_CharacterTable' in t:
                u={c['m_Unicode'] for c in t['m_CharacterTable']}
                fb=len(t.get('m_FallbackFontAssetTable',[]))
                print(os.path.relpath(p,root), t['m_Name'], len(u), 'acentos' if 0xE7 in u else 'SEM', 'fallbacks',fb, 'dinamica' if t.get('m_AtlasPopulationMode')==1 else '', flush=True)
