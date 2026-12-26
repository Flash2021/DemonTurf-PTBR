import UnityPy,sys,collections,json
sys.path.insert(0,'ferramentas')
a=UnityPy.load(sys.argv[1]); b=UnityPy.load(sys.argv[2])
from aplica_ui_nodes import ler
c=collections.Counter()
ob={(o.assets_file.name,o.path_id):o for o in b.objects}
for o in a.objects:
    if o.type.name!='MonoBehaviour': continue
    ta=ler(o); tb=ler(ob[(o.assets_file.name,o.path_id)])
    if ta is None: continue
    def w(x,y,p=''):
        if isinstance(x,dict):
            for k in x: w(x[k],y[k],p+'.'+k)
        elif isinstance(x,list):
            for i,(u,v) in enumerate(zip(x,y)): w(u,v,p+'[]')
        elif isinstance(x,str) and x!=y: c[(p.split('.')[-1],x[:40],y[:40])]+=1
        elif not isinstance(x,str) and x!=y and x==x: c[('NAOSTR',p,str(x)[:20],str(y)[:20])]+=1
    w(ta,tb)
for k,v in c.most_common(25): print(v,k)
