import struct,sys
U16=lambda b,o:struct.unpack_from('<H',b,o)[0]; I16=lambda b,o:struct.unpack_from('<h',b,o)[0]; U32=lambda b,o:struct.unpack_from('<I',b,o)[0]; I32=lambda b,o:struct.unpack_from('<i',b,o)[0]
class Hlp:
    def __init__(s,path):
        s.d=d=open(path,'rb').read(); assert U32(d,0)==0x00035F3F
        s.files={}; bt=s.raw(U32(d,4)); 
        for page in s.leaves(bt):
            n=I16(page,2); p=8
            for _ in range(n):
                e=page.index(b'\0',p); nm=page[p:e].decode('latin1'); s.files[nm]=U32(page,e+1); p=e+5
    def raw(s,off):
        res,used,fl=struct.unpack_from('<IIB',s.d,off); return s.d[off+9:off+9+used]
    def file(s,n): return s.raw(s.files[n])
    def leaves(s,bt):
        magic,fl,ps=struct.unpack_from('<HHH',bt,0); mbz,splits,root,neg,total,levels,entries=struct.unpack_from('<hhhhhhI',bt,22)
        pg=lambda k:bt[38+k*ps:38+(k+1)*ps]; k=root
        for _ in range(levels-1): k=I16(pg(k),4)
        while k!=-1:
            P=pg(k); yield P; k=I16(P,6)
if __name__=='__main__':
    h=Hlp(sys.argv[1])
    for n,o in h.files.items(): print(f'{n!r:28} {len(h.file(n)):7} {h.file(n)[:24].hex()}')
    s=h.file('|SYSTEM'); print(struct.unpack_from('<HHHIH',s)); p=12
    while p+4<=len(s) and U16(s,2)>=16:
        t,l=U16(s,p),U16(s,p+2); print(t,l,s[p+4:p+4+l][:200]); p+=4+l
