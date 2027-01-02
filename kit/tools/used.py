import re,subprocess,collections,struct
from pathlib import Path
names=[p.stem for p in sorted(Path('/home/claude/out/assets/music').glob('*.mid'))]
import sys; sys.path.insert(0,'.'); import ev; from dump import *
use=collections.defaultdict(set); order={}
for n in range(50):
    B={b.ident:b.data for b in t.level_blocks(g.levels()[n].data)[1]}; e=B[4]; s,=struct.unpack_from('<I',e,0); b=e[4:4+s]
    for o,z in t.event_groups(b):
        nc,na=b[o+2],b[o+3]; q=o+14
        for i in range(nc+na):
            zz,=struct.unpack_from('<H',b,q)
            if i>=nc and i8(b[q+2])==-2 if False else (i>=nc and b[q+2]==0xfe and b[q+3] in(2,5)):
                p=q+12; ps,code=struct.unpack_from('<HH',b,p)
                if code==7:
                    h=struct.unpack_from('<H',b,p+4)[0]; nm=b[p+6:p+ps].strip(b'\0').split(b'\0')[-1] if 0 else re.findall(rb'[\x20-\x7e]+',b[p+4:p+ps]); use[h].add((n,str(nm)))
            q+=zz
for h in sorted(use): print(h,names[h] if h<len(names) else '??',sorted(use[h])[:12])
print('unused:',[x for i,x in enumerate(names) if i not in use])
