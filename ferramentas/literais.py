# Lista os literais de string do global-metadata.dat (il2cpp v24)
import struct,sys
d=open(sys.argv[1],'rb').read()
sanity,ver=struct.unpack_from('<Ii',d,0)
# header: stringLiteralOffset,Count, stringLiteralDataOffset,Count
slo,slc,sdo,sdc=struct.unpack_from('<iiii',d,8)
out=[]
for i in range(slc//8):
    ln,off=struct.unpack_from('<II',d,slo+i*8)
    s=d[sdo+off:sdo+off+ln].decode('utf-8','replace')
    out.append((i,s))
print('versao',ver,'literais',len(out),file=sys.stderr)
for i,s in out: print(i,s.replace('\n','\\n'),sep='\t')
