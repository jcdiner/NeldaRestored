import struct,sys
from capstone import *
d=open('/home/claude/nelda_src/setup.exe','rb').read()
ne,=struct.unpack_from('<I',d,0x3c)
nseg,=struct.unpack_from('<H',d,ne+0x1c); st,=struct.unpack_from('<H',d,ne+0x22); sh,=struct.unpack_from('<H',d,ne+0x32)
segs=[]
for i in range(nseg):
    s,l,f,a=struct.unpack_from('<4H',d,ne+st+i*8); segs.append((s<<sh,l or 65536,f)); print('seg',i+1,hex(s<<sh),hex(l),hex(f),hex(a),file=sys.stderr)
md=Cs(CS_ARCH_X86,CS_MODE_16); md.skipdata=True
for i,(o,l,f) in enumerate(segs):
    if f&1: open(f'seg{i+1}.bin','wb').write(d[o:o+l]); continue
    with open(f'seg{i+1}.asm','w') as w:
        for x in md.disasm(d[o:o+l],0): w.write(f'{x.address:04x}: {x.bytes.hex():16s} {x.mnemonic} {x.op_str}\n')
import re
for name,pat in [('lenbase w',struct.pack('<8H',3,4,5,6,7,8,9,10)),('lenbase b',bytes([3,4,5,6,7,8,9,10,11,13])),('len0 b',bytes([0,1,2,3,4,5,6,7,8,10,12])),('dist w',struct.pack('<6H',1,2,3,4,5,7)),('dist0',struct.pack('<6H',0,1,2,3,4,6)),('order',bytes([16,17,18,0,8,7])),('order2',bytes([18,17,16])),('orderw',struct.pack('<3H',16,17,18)),('orderw2',struct.pack('<3H',18,17,16)),('masks',struct.pack('<5H',0,1,3,7,15)),('ex',bytes([0,0,0,0,1,1,1,1,2,2,2,2])),('exw',struct.pack('<8H',0,0,0,0,1,1,2,2))]:
    for m in re.finditer(re.escape(pat),d): 
        o=m.start(); print(name,hex(o),[(i+1,hex(o-s)) for i,(s,l,f) in enumerate(segs) if s<=o<s+l])
