# Extrai textos de um jogo: python extrai2.py <pasta_Data> <GameAssembly.dll|-> <saida.tsv> [--raso]
import UnityPy, sys, os, re, json
from TypeTreeGeneratorAPI import TypeTreeGenerator
from UnityPy.helpers.TypeTreeNode import TypeTreeNode
root,ga,out=sys.argv[1:4]; raso='--raso' in sys.argv
gen=None
if ga!='-':
    gen=TypeTreeGenerator("2019.4.26f1")
    gen.load_il2cpp(open(ga,'rb').read(), open(os.path.join(root,'il2cpp_data/Metadata/global-metadata.dat'),'rb').read())
cache={}
def nodes(asm,full):
    k=(asm,full)
    if k in cache: return cache[k]
    try: js=json.loads(gen.get_nodes_as_json(asm,full))
    except Exception: cache[k]=None; return None
    rootn=None; st=[]
    for n in js:
        nd=TypeTreeNode(m_Level=n['m_Level'],m_Type=n['m_Type'],m_Name=n['m_Name'],m_ByteSize=0,m_Version=0,m_MetaFlag=n['m_MetaFlag'])
        while st and st[-1].m_Level>=nd.m_Level: st.pop()
        if st: st[-1].m_Children.append(nd)
        else: rootn=nd
        st.append(nd)
    cache[k]=rootn; return rootn
SKIP=('AssemblyTypeName','m_MethodName','m_Name','assemblyQualifiedName','m_folderPath','uniqueId','QuickNotes','m_DisplayName','iconPath','tagNames','_keys','_keyValues','idEvents','m_From','m_To','FamilyName','fontInfo','CreationSettings','m_StyleName','animationName','m_AnimationTriggers','m_ExcludedProperties','targetLayer','allowedTags','textureKey','parameterName','targetProperty','targetTag','videoPath','m_AssetGUID','dataString','m_SubObject','SunTagName','additiveLayerTag','m_PolyMesh','m_OpeningDefinition','m_ClosingDefinition','m_fontFamily')
def walk(t,acc,path=''):
    if isinstance(t,dict):
        for k,v in t.items(): walk(v,acc,path+'.'+k)
    elif isinstance(t,list):
        for i,v in enumerate(t): walk(v,acc,path+'[%d]'%i)
    elif isinstance(t,str) and re.search(r'[A-Za-z]{2}',t) and not any(s in path for s in SKIP):
        acc.append((path,t))
rows=[]
for dp,dn,fn in os.walk(root):
    if raso: dn[:]=[]
    for f in sorted(fn):
        if 'customscenes_' in f: continue
        if not (f.endswith(('.bundle','.assets')) or (f.startswith('level') and '.' not in f)): continue
        full=os.path.join(dp,f); rel=os.path.relpath(full,root)
        try: env=UnityPy.load(full)
        except Exception as e: print('ERR',rel,e); continue
        for o in env.objects:
            if o.type.name=='TextAsset':
                d=o.read(); s=d.m_Script
                if isinstance(s,bytes):
                    try: s=s.decode('utf-8')
                    except: continue
                if 'GraphData' in d.m_Name: continue
                rows.append((rel,o.path_id,'TextAsset',d.m_Name,s)); continue
            if o.type.name!='MonoBehaviour': continue
            sc='?'; asm=None; full_=None
            try:
                ms=o.read(check_read=False).m_Script.read(); sc=ms.m_ClassName
                asm=ms.m_AssemblyName.replace('.dll',''); full_=(ms.m_Namespace+'.' if ms.m_Namespace else '')+sc
            except Exception: pass
            t=None
            try: t=o.read_typetree()
            except Exception:
                if gen and asm:
                    nd=nodes(asm,full_)
                    if nd:
                        try: t=o.read_typetree(nd)
                        except Exception: t=None
            if t is None: continue
            acc=[]; walk(t,acc)
            for p,s in acc: rows.append((rel,o.path_id,sc,p,s))
esc=lambda s:s.replace('\\','\\\\').replace('\n','\\n').replace('\t','\\t').replace('\r','\\r')
with open(out,'w',encoding='utf-8') as fo:
    for r in rows: fo.write('\t'.join([r[0],str(r[1]),r[2],r[3],esc(r[4])])+'\n')
print(len(rows))
