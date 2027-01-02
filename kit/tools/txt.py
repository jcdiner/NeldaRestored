import sys; sys.path.insert(0,'/home/claude/work')
from dump import *
fb=g.segment(11).data; F={}
for i,o,s in t.walk_bank(fb):
    r=fb[o:o+s]; m=[(x.start(),x.group()) for x in re.finditer(rb'[A-Za-z][\x20-\x7e]{2,}',r)]; F[i]=(m,r)
print('font rec size',len(F[0][1]) if 0 in F else None); k=sorted(F); print(k[:90])
for i in k[:4]: print(i,F[i][1].hex(),F[i][0])
import collections
print(collections.Counter(str([q[1].decode() for q in v[0]][:1]) for v in F.values()))
for n in (0,):
    B={b.ident:b.data for b in t.level_blocks(g.levels()[n].data)[1]}
    for i,o in enumerate(t.object_definitions(B[2])):
        if o.type_name=='text':
            d=[b.data for b in o.blocks if b.ident==0][0]; p=d.find(b'TEXT'); print(i,o.name,d[p:].hex())
print('-----')
for h in (83,71,43): print(h,F[h][0],'h',struct.unpack_from('<i',F[h][1],8),F[h][1][:34].hex())
