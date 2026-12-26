import UnityPy,sys,os
B=sys.argv[1]
for f in ['fontscore_assets_all.bundle','fontsspecialized_assets_chevyray-magicbooksdf-flat.bundle','fontssprites_assets_all.bundle']:
    p=os.path.join(B,'StreamingAssets/aa/StandaloneWindows64',f)
    if not os.path.exists(p): continue
    env=UnityPy.load(p); print('==',f)
    for o in env.objects:
        if o.type.name in('Texture2D','Font','Material'):
            d=o.read(); print(' ',o.type.name,o.path_id,d.m_Name,getattr(d,'m_Width',''),getattr(d,'m_Height',''),getattr(d,'m_TextureFormat',''))
        elif o.type.name=='MonoBehaviour':
            try:
                t=o.read_typetree()
                if 'm_glyphTable' in t or 'm_CharacterTable' in t:
                    print('  FONT',o.path_id,t['m_Name'],len(t.get('m_CharacterTable',[])),'atlas',[a['m_PathID'] for a in t.get('m_AtlasTextures',[])],'pad',t.get('m_AtlasPadding'),t.get('m_AtlasWidth'),t.get('m_AtlasHeight'),'mode',t.get('m_AtlasRenderMode'),'fb',[x for x in t.get('m_FallbackFontAssetTable',[])])
            except Exception as e: pass
