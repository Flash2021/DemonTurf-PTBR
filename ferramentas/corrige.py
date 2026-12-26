# uso: corrige.py arquivo.tsv ID "novo texto" [ID "texto"...]
import sys
f=sys.argv[1]; pares=dict(zip(sys.argv[2::2],sys.argv[3::2]))
L=open(f,encoding='utf-8').read().split('\n'); n=0
for i,l in enumerate(L):
    k=l.split('\t')[0]
    if k in pares: L[i]=k+'\t'+pares.pop(k); n+=1
open(f,'w',encoding='utf-8').write('\n'.join(L)); print('trocados',n,'faltando',list(pares))
