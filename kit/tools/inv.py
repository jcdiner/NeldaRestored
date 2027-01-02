import sys,struct,collections; sys.path.insert(0,'/home/claude/tools/KlikBack/src')
from pathlib import Path
import klikback.core.tgf.format as t
for fn in ('/home/claude/game/NELDNOCK.cca','/home/claude/out/NELDNOCK.decompiled.cca'):
    g=t.read(Path(fn)); print(fn,g.signature,hex(g.version),g.name,'|',g.author,'| win',struct.unpack_from('<HH',g.raw,0xf8))
    c=collections.Counter(s.ident for s in g.segments); print([(hex(k),v) for k,v in c.items()])
    for s in g.segments:
        if s.name!='level' and c[s.ident]==1:
            try: print(' ',hex(s.ident),s.name,len(s.data),'bank items',len(t.walk_bank(s.data)))
            except Exception as e: print(' ',hex(s.ident),s.name,len(s.data),'-',str(e)[:60])
    types=collections.Counter(); ev=0
    for i,l in enumerate(g.levels()):
        st,bl=t.level_blocks(l.data); no=ne=0
        for b in bl:
            if i==0 and 'dec' not in fn: print('   blk',hex(b.ident),b.name,len(b.data))
            try:
                od=t.object_definitions(b.data)
                if b.ident==2: no=len(od); types.update(o.type_name for o in od)
            except Exception as e: pass
        E=[b for b in bl if b.ident&0xfff==4]
        print(i,struct.unpack_from('<HH',l.data,4),repr(l.data[8:40].split(b'\0')[0]),'objs',no,end='; ')
    print(); print(types)
