import UnityPy,os,sys
root=sys.argv[1]
for dp,dn,fn in os.walk(root):
    for f in fn:
        if 'customscenes_' in f or not (f.endswith(('.bundle','.assets')) or (f.startswith('level') and '.' not in f)): continue
        try: env=UnityPy.load(os.path.join(dp,f))
        except Exception: continue
        for o in env.objects:
            if o.type.name=='MonoBehaviour':
                try: t=o.read_typetree()
                except Exception: continue
                if 'm_GlyphTable' in t or 'm_glyphInfoList' in t:
                    ch=[c['m_Unicode'] for c in t.get('m_CharacterTable',[])]
                    print(f,o.path_id,t['m_Name'],len(ch),'acentos:',sum(1 for c in ch if c in map(ord,'áãçéêíóõú')), 'fallback:',len(t.get('m_FallbackFontAssetTable',[])), t.get('m_AtlasPopulationMode'))
