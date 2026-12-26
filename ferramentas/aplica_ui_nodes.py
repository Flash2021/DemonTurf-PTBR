import json,os,sys
from TypeTreeGeneratorAPI import TypeTreeGenerator
from UnityPy.helpers.TypeTreeNode import TypeTreeNode
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from config import pasta_jogo
G=pasta_jogo() + "/Demon Turf_Data/Demon Turf/"
gen=TypeTreeGenerator("2019.4.26f1")
gen.load_il2cpp(open(G+'GameAssembly.dll','rb').read(),open(G+'Demon Turf_Data/il2cpp_data/Metadata/global-metadata.dat','rb').read())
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
def ler(o):
    try: return o.read_typetree()
    except Exception:
        try:
            ms=o.read(check_read=False).m_Script.read()
            nd=nodes(ms.m_AssemblyName.replace('.dll',''),(ms.m_Namespace+'.' if ms.m_Namespace else '')+ms.m_ClassName)
            return o.read_typetree(nd) if nd else None
        except Exception: return None
