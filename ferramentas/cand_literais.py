import re,struct,sys
def literais(p):
    d=open(p,'rb').read(); slo,slc,sdo,sdc=struct.unpack_from('<iiii',d,8)
    r=[]
    for i in range(slc//8):
        ln,off=struct.unpack_from('<II',d,slo+i*8); r.append((i,d[sdo+off:sdo+off+ln].decode('utf-8','replace')))
    return r
ruim=re.compile(r'(?i)controller|unity|shader|exception|invalid|cannot|failed|argument|assembly|json|serializ|addressable|cinemachine|tmpro|textmesh|playfab|parameter|could not|must |index|buffer|thread|stream|socket|delegate|not found|already|does not|is not|graph|node|guid|null|version|bytes|array|collection|value|enumerat|android|ios\b|mac\b|windows|linux|xbox|ps[345]|switch|joystick|gamepad|mfi|remote|http|\.dll|\.cs|::|=>|ssl|cert|cipher|key is|hash|encod|decod|utf|ascii|unicode|regex|matrix|vector|quaternion|mesh|texture|material|render|culture|calendar|timezone|xml|attribute|entity|schema|namespace|dictionary|socket|dns|tcp|udp|proxy|cookie|header|mime|uri|url|directory|registry|process|appdomain|marshal|unsafe|pointer|memory|alloc|debug|assert|profil|trace|warning|error')
if __name__=='__main__':
    out=[]
    for i,s in literais(sys.argv[1]):
        if not re.search(r'[A-Za-z]{2}',s) or ruim.search(s): continue
        if re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*',s) and not s.isupper(): continue
        if re.fullmatch(r'[a-z0-9_\-./ :]+',s): continue
        if re.search(r'[A-Za-z0-9]_[A-Za-z0-9]',s) and ' ' not in s: continue
        out.append((i,s))
    esc=lambda s:s.replace('\\','\\\\').replace('\n','\\n').replace('\r','\\r').replace('\t','\\t')
    open(sys.argv[2],'w',encoding='utf-8',newline='\n').write(''.join(f'{i}\t{esc(s)}\n' for i,s in out))
    print(len(out))
