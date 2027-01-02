import sys,collections
from pathlib import Path
def vl(b,p):
    v=0
    while True:
        c=b[p];p+=1;v=v<<7|c&127
        if c<128:return v,p
allp=collections.Counter(); tot=0
for f in sorted(Path('.').glob('*.mid')):
    b=f.read_bytes(); fmt=int.from_bytes(b[8:10]);n=int.from_bytes(b[10:12]);div=int.from_bytes(b[12:14]);p=14
    ev=[];tempo=[];txt=[];sx=[];prog=collections.defaultdict(list);notes=collections.Counter();cc=collections.Counter();bend=0;bank=0;drum=collections.Counter()
    for tr in range(n):
        L=int.from_bytes(b[p+4:p+8]);q=p+8;e=q+L;t=0;rs=0
        while q<e:
            d,q=vl(b,q);t+=d;s=b[q]
            if s&0x80:q+=1
            else:s=rs
            if s==0xff:
                k=b[q];l,q=vl(b,q+1);v=b[q:q+l];q+=l
                if k==0x51:tempo.append((t,int.from_bytes(v)))
                elif k in(1,2,3,4,5,6,7) and v.strip():txt.append((k,v.decode('latin1').strip()[:60]))
            elif s in(0xf0,0xf7):l,q=vl(b,q);sx.append(b[q:q+l].hex());q+=l
            else:
                rs=s;c=s&15;h=s>>4;a=b[q];x=b[q+1] if h not in(12,13) else 0;q+=1 if h in(12,13) else 2
                if h==9 and x:notes[c+1]+=1;ev.append((t,1));drum.update([a] if c==9 else [])
                if h==9 and not x or h==8:ev.append((t,-1))
                if h==12:prog[c+1].append(a+1)
                if h==11:cc[a]+=1
                if h==14:bend+=1
        ev.append((t,0));p=e
    end=max(t for t,_ in ev);tempo=sorted(tempo) or [(0,500000)];sec=0;lt=0;us=500000
    for t,u in tempo+[(end,0)]:sec+=(t-lt)*us/div/1e6;lt=t;us=u
    pol=m=0
    for t,x in sorted(ev,key=lambda z:(z[0],z[1])):pol+=x;m=max(m,pol)
    tot+=sec;
    for c in notes: 
        if c!=10:allp.update(set(prog[c]) or {'none'})
    print(f"{f.stem:12} fmt{fmt} {sec:6.1f}s poly{m:3} ch{dict(notes)} prog{ {c:prog[c] for c in notes} } cc{dict(cc)} bend{bend} sysex{sx[:3]} drums{sorted(drum)} {txt[:6]}")
print('total',tot);print(allp.most_common())
