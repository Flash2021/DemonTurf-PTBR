import glob,re,collections
en=dict(l.split('\t',1) for l in open('traducao/falas_ids.tsv',encoding='utf-8',newline='').read().split('\n') if l)
pt={}
for f in sorted(glob.glob('traducao/pt/falas_*.tsv')):
    for l in open(f,encoding='utf-8',newline='').read().split('\n'):
        if not l.strip(): continue
        k,v=l.split('\t',1)
        if k in pt: print('DUP',k)
        pt[k]=v
falta=[k for k in en if k not in pt]; print('faltando',len(falta),falta[:20])
tag=lambda s:collections.Counter(re.findall(r'<[^>]*>',s))
for k in en:
    if k in pt and tag(en[k])!=tag(pt[k]): print('TAG',k,en[k][:80],'|',pt[k][:80])
# pt-pt / tu
for k,v in pt.items():
    if re.search(r'\b(tu|teu|tua|contigo|vós)\b|-(me|te|se|lhe)\b',v,re.I): print('REV',k,v)
