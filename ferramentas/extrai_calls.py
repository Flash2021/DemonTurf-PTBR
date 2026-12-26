# Lista chamadas de UnityEvent com argumento string: metodo, string
import UnityPy, sys, os, re, collections
root=sys.argv[1]; out=sys.argv[2]
res=collections.Counter()
def walk(t):
    if isinstance(t,dict):
        if 'm_MethodName' in t and 'm_Arguments' in t:
            s=t['m_Arguments'].get('m_StringArgument','')
            if t.get('m_Mode')==5 and s: res[(t['m_MethodName'],t.get('m_TargetAssemblyTypeName','').split(',')[0],s)]+=1
        for v in t.values(): walk(v)
    elif isinstance(t,list):
        for v in t: walk(v)
for dp,dn,fn in os.walk(root):
    for f in fn:
        if 'customscenes_' in f or not (f.endswith(('.bundle','.assets')) or (f.startswith('level') and '.' not in f)): continue
        try: env=UnityPy.load(os.path.join(dp,f))
        except Exception: continue
        for o in env.objects:
            if o.type.name!='MonoBehaviour': continue
            try: t=o.read_typetree()
            except Exception: continue
            walk(t)
with open(out,'w',encoding='utf-8') as fo:
    for (m,c,s),n in sorted(res.items()):
        fo.write(f"{m}\t{c}\t{n}\t{s.replace(chr(10),'\\\\n')}\n")
print(len(res))
