#!/usr/bin/env python3
"""Unpack a Click & Create stand-alone installer (setup.bin index + .dat archive)."""
import struct,sys,zlib,os
idx,dat,out=open(sys.argv[1],'rb').read(),open(sys.argv[2],'rb').read(),sys.argv[3]
n,=struct.unpack_from('<H',idx,0x158); p=0x15a
for _ in range(n):
    ln,=struct.unpack_from('<H',idx,p)
    e=idx[p:p+ln]; p+=ln
    name=e[6:e.index(b'\0',6)].decode('latin1')
    off,size=struct.unpack_from('<II',e,ln-10) if False else (0,0)
    # offset,size are the last 8 bytes that chain correctly
    for q in range(ln-8,5,-1):
        o,s=struct.unpack_from('<II',e,q)
        if 2<=o and 0<s and o+s<=len(dat) and (o==2 or o==prev): off,size=o,s;break
    prev=off+size
    blk=dat[off:off+size]; usz,=struct.unpack_from('<I',blk)
    print(name,'off',hex(off),'packed',size,'unpacked',usz,blk[:12].hex())
    try:
        d=zlib.decompressobj(-15); r=d.decompress(blk[4:])+d.flush()
        print('   inflate ->',len(r),'eof',d.eof,'unused',len(d.unused_data),r[:16])
        assert len(r)==usz and d.eof
        open(os.path.join(out,os.path.basename(name)),'wb').write(r)
    except Exception as x: print('   FAIL',x)
