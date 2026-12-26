# Extrai todos os textos candidatos: arquivo, pathid, classe, campo, texto
import UnityPy, sys, os, re
root=sys.argv[1]; out=sys.argv[2]
SKIP=('AssemblyTypeName','m_MethodName','m_StringArgument_NOT','m_Name','assemblyQualifiedName','m_folderPath','uniqueId','QuickNotes','m_DisplayName','iconPath','tagNames','_keys','_keyValues','idEvents','m_From','m_To','FamilyName','fontInfo','CreationSettings','m_StyleName','m_Material','animationName')
def walk(t,acc,path=''):
    if isinstance(t,dict):
        for k,v in t.items(): walk(v,acc,path+'.'+k)
    elif isinstance(t,list):
        for i,v in enumerate(t): walk(v,acc,path+'[%d]'%i)
    elif isinstance(t,str) and re.search(r'[A-Za-z]{2}',t) and not any(s in path for s in SKIP):
        acc.append((path,t))
rows=[]
for dp,dn,fn in os.walk(root):
    for f in sorted(fn):
        if 'customscenes_' in f: continue
        if not (f.endswith(('.bundle','.assets')) or (f.startswith('level') and '.' not in f)): continue
        full=os.path.join(dp,f); rel=os.path.relpath(full,root)
        try: env=UnityPy.load(full)
        except Exception as e: print('ERR',rel,e); continue
        for o in env.objects:
            if o.type.name!='MonoBehaviour': continue
            try: t=o.read_typetree()
            except Exception: continue
            sc='?'
            try: sc=o.read().m_Script.read().m_ClassName
            except Exception: pass
            acc=[]; walk(t,acc)
            for p,s in acc: rows.append((rel,o.path_id,sc,p,s))
with open(out,'w',encoding='utf-8') as fo:
    for r in rows:
        fo.write('\t'.join([r[0],str(r[1]),r[2],r[3],r[4].replace('\\','\\\\').replace('\n','\\n').replace('\t','\\t')])+'\n')
print(len(rows))
