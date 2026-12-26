# Gera traducao/falas_en.txt (roteiro para leitura, com ids) e traducao/falas_ids.tsv (id -> texto EN)
import json, re, collections
t=json.load(open('extraido/story_tw.json',encoding='utf-8'))
fo={f['id']:(f['name'],f['folderId']) for f in t['folders']}
def path(fid):
    s=[]
    while fid in fo and fid!=0: s.append(fo[fid][0]); fid=fo[fid][1]
    return '/'.join(reversed(s))
LINHA=re.compile(r'^([^:<]{1,30}):\s?(.*)$')
ids={}; ordem=[]; out=[]; falantes=collections.Counter()
SKIPP={'_Sample Dialogue','_Command Key'}
for p in t['passages']:
    if p['name'] in SKIPP or path(p['folderId'])=='Names' or path(p['folderId']).startswith('Other/Cutscene'): continue
    out.append(f"\n## [{path(p['folderId'])}] {p['name']}")
    for l in p['text'].split('\n'):
        s=l.strip()
        if not s or s.startswith('<<') or s.startswith('//'): continue
        m=LINHA.match(s)
        fal,txt=(m.group(1),m.group(2)) if m else ('',s)
        falantes[fal]+=1
        if txt not in ids:
            ids[txt]='L%04d'%(len(ids)+1); ordem.append(txt); out.append(f"{ids[txt]} {fal}: {txt}")
        else: out.append(f"(={ids[txt]}) {fal}: {txt}")
open('traducao/falas_en.txt','w',encoding='utf-8').write('\n'.join(out))
open('traducao/falas_ids.tsv','w',encoding='utf-8').write('\n'.join(f"{ids[x]}\t{x}" for x in ordem))
print(len(ids), sum(len(x) for x in ordem)); print(falantes.most_common())
