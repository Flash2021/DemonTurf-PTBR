import UnityPy, sys, collections
for f in sys.argv[1:]:
    env = UnityPy.load(f)
    c = collections.Counter(o.type.name for o in env.objects)
    print(f.split('/')[-1], dict(c))
    n=0
    for o in env.objects:
        if o.type.name in ('TextAsset','MonoBehaviour') and n<8:
            try:
                d=o.read()
                nm=getattr(d,'m_Name',None) or getattr(d,'name','')
                if o.type.name=='TextAsset':
                    s=d.m_Script; print('  TA',nm,len(s),repr(s[:300]))
                else:
                    t=o.read_typetree(); print('  MB',nm,str(t)[:400])
                n+=1
            except Exception as e: print('  err',e)
