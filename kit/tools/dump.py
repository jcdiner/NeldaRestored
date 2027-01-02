import sys,struct,re; sys.path.insert(0,'/home/claude/tools/KlikBack/src')
from pathlib import Path
import klikback.core.tgf.format as t
g=t.read(Path('/home/claude/game/NELDNOCK.cca'))
def S(b): return [s.decode('latin1') for s in re.findall(rb'[\x20-\x7e]{3,}',b)]
def frame(n,objs=True):
    L=g.levels()[n]; B={b.ident:b.data for b in t.level_blocks(L.data)[1]}
    od=t.object_definitions(B[2]); print('=== FRAME',n,L.data[8:40].split(b'\0')[0])
    if objs:
        for i,o in enumerate(od):
            h=B[2][o.offset:o.offset+0x44]
            txt=[S(b.data)[:6] for b in o.blocks if b.ident==0] if o.type_name!='active' else ''
            print(i,o.type_name,repr(o.name),'flags',hex(o.flags),'hdr',h[0x20:].hex(),txt)
    return B,od
if __name__=='__main__':
    for n in map(int,sys.argv[1:]): frame(n)
