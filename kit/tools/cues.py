import sys,struct,json,re,collections; sys.path.insert(0,'/home/claude/work')
import ev; from pathlib import Path
import klikback.core.tgf.format as t
from ev import i8
g=t.read(Path('/home/claude/deliver/NELDA_UNLOCKED_A.cca')); ev.g=g
tracks=[p.stem for p in sorted(Path('/home/claude/out/assets/music').glob('*.mid'))]
rows=[];acts=collections.Counter();conds=collections.Counter()
for n,L in enumerate(g.levels()):
    B={b.ident:b.data for b in t.level_blocks(L.data)[1]}; e=B[4]; od=t.object_definitions(B[2]); names={i:o.name for i,o in enumerate(od)}
    base=6 if e[:4]==b'Fra\0' else 0; s,=struct.unpack_from('<I',e,base); b=e[base+4:base+4+s]
    for k,(o,z) in enumerate(t.event_groups(b)):
        nc,na,fl=b[o+2],b[o+3],struct.unpack_from('<H',b,o+4)[0]; q=o+14; C=[]
        for i in range(nc+na):
            zz,tx=ev.ace(b,q,i<nc,names); x=b[q:q+zz]
            if i<nc:
                C.append(tx)
                if i8(x[2])==-2: conds[(i8(x[3]),n,k+1,tx)]+=1
            elif i8(x[2])==-2:
                a=x[3]; acts[a]+=1
                if a not in(0,):
                    h=None;P=[];p=12
                    for _ in range(x[10]):
                        ps,code=struct.unpack_from('<HH',x,p); P.append((code,x[p+4:p+ps])); 
                        if code==7:h=struct.unpack_from('<H',x,p+4)[0]
                        p+=ps
                    rows.append(dict(f=n+1,name=L.data[8:40].split(b'\0')[0].decode(),line=k+1,act=a,track=tracks[h] if h is not None else None,loop=tx.split('] ')[-1] if a in(4,5) else None,pos=i-nc+1,na=na,fl=fl,conds=C,raw=tx))
            q+=zz
if __name__=='__main__':
    print(acts); print('sound conditions'); [print(c) for c in conds]
    for r in rows: print(r['f'],r['name'],'| line',r['line'],hex(r['fl']),'a%d'%r['act'],r['track'],r['loop'],'|',' && '.join(c.strip() for c in r['conds'])[:170])
