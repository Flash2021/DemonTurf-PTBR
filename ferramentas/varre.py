# Varre todos os arquivos procurando MonoBehaviours/TextAssets com texto; resume por script
import UnityPy, sys, os, collections, json
root=sys.argv[1]; out=sys.argv[2]
files=[]
for dp,dn,fn in os.walk(root):
    for f in fn:
        if f.endswith(('.bundle','.assets')) or f.startswith('level') and not f.endswith('.resS'):
            files.append(os.path.join(dp,f))
stats=collections.Counter(); samples={}
ta=[]
def strs(t,acc,path=''):
    if isinstance(t,dict):
        for k,v in t.items(): strs(v,acc,path+'.'+k)
    elif isinstance(t,list):
        for v in t: strs(v,acc,path+'[]')
    elif isinstance(t,str) and len(t)>3 and ' ' in t and 'PersistentCalls' not in path and 'AssemblyTypeName' not in path: acc.append((path,t))
for f in files:
    try: env=UnityPy.load(f)
    except Exception as e: print('ERR',f,e); continue
    for o in env.objects:
        tn=o.type.name
        if tn=='TextAsset':
            d=o.read(); ta.append((os.path.basename(f),d.m_Name,len(d.m_Script)))
        elif tn=='MonoBehaviour':
            try: t=o.read_typetree()
            except Exception: continue
            try:
                sc=o.read().m_Script.read().m_ClassName
            except Exception: sc='?'
            acc=[]; strs(t,acc)
            if acc:
                stats[sc]+=len(acc)
                samples.setdefault(sc,(os.path.basename(f),[(p,s[:80]) for p,s in acc[:5]]))
with open(out,'w',encoding='utf-8') as fo:
    for sc,n in stats.most_common():
        fo.write(f'{n}\t{sc}\t{samples[sc]}\n')
    fo.write('\nTEXTASSETS\n')
    for x in ta: fo.write(str(x)+'\n')
print('ok',len(files))
