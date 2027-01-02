import struct,sys
from pathlib import Path
out=Path('/home/claude/deliver/icon')
def run(f):
    d=Path(f).read_bytes(); ne,=struct.unpack_from('<I',d,0x3c)
    if d[ne:ne+2]!=b'NE': print(f,'not NE',d[ne:ne+2]); return
    rt=ne+struct.unpack_from('<H',d,ne+0x24)[0]; sh,=struct.unpack_from('<H',d,rt); p=rt+2; R={}
    while True:
        ty,n=struct.unpack_from('<HH',d,p)
        if ty==0: break
        p+=8
        for _ in range(n):
            o,l,fl,i=struct.unpack_from('<4H',d,p); p+=12
            nm=i&0x7fff if i&0x8000 else d[rt+i+1:rt+i+1+d[rt+i]].decode('latin1')
            R.setdefault(ty&0x7fff if ty&0x8000 else ty,{})[nm]=d[o<<sh:(o<<sh)+(l<<sh)]
    print(Path(f).name,{k:list(v) for k,v in R.items()})
    for nm,g in R.get(14,{}).items():
        n,=struct.unpack_from('<H',g,4); hdr=b'';body=b'';off=6+16*n
        for k in range(n):
            w,h,c,r,pl,bc,sz,i=struct.unpack_from('<BBBBHHIH',g,6+14*k); im=R[3][i][:sz]; print('  group',nm,w,h,'colors',c,'bpp',struct.unpack_from('<H',im,14)[0],'bytes',sz)
            hdr+=struct.pack('<BBBBHHII',w,h,c,r,pl,bc,len(im),off); body+=im; off+=len(im)
        (out/f'{Path(f).stem}_{nm}.ico').write_bytes(struct.pack('<HHH',0,1,n)+hdr+body)
for f in sys.argv[1:]: run(f)
