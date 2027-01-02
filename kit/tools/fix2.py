import collections,statistics as st
from pathlib import Path
A=Path('/home/claude/out/assets/music')
def vl(b,p):
    v=0
    while True:
        c=b[p];p+=1;v=v<<7|c&127
        if c<128:return v,p
def enc(n):
    o=[n&127];n>>=7
    while n:o.append(n&127|128);n>>=7
    return bytes(o[::-1])
def load(f):
    b=f.read_bytes();n=int.from_bytes(b[10:12]);div=int.from_bytes(b[12:14]);p=14;T=[]
    for _ in range(n):
        L=int.from_bytes(b[p+4:p+8]);q=p+8;e=q+L;t=0;rs=0;ev=[]
        while q<e:
            d,q=vl(b,q);t+=d;s=b[q]
            if s&128:q+=1
            else:s=rs
            if s==255:
                k=b[q];l,r=vl(b,q+1);ev.append((t,bytes([255,k])+enc(l)+b[r:r+l]));q=r+l
            elif s in(240,247):l,r=vl(b,q);ev.append((t,bytes([s])+enc(l)+b[r:r+l]));q=r+l
            else:
                rs=s;m=1 if s>>4 in(12,13) else 2;ev.append((t,bytes([s])+b[q:q+m]));q+=m
        T.append(ev);p=e
    return b[:14],div,T
for nm in('22_tube2','23_tube1','26_nelda6'):
    h,div,T=load(A/f'{nm}.mid');print(nm,'div',div)
    for i,ev in enumerate(T):
        on=[(t,m[1],m[2]) for t,m in ev if m[0]>>4==9 and m[2]]
        if not on: print(' trk',i,'no notes',[(t,m.hex()) for t,m in ev][:6]);continue
        ts=sorted({t for t,_,_ in on});g=collections.Counter(b-a for a,b in zip(ts,ts[1:]));v=[x[2] for x in on]
        print(' trk',i,'ch',{m[0]&15 for t,m in ev if m[0]<240},'n',len(on),'vel',min(v),round(st.mean(v)),max(v),'start',ts[0],'end',ts[-1],'gaps',g.most_common(5),'cc',[(m[1],m[2]) for t,m in ev if m[0]>>4==11],'first',[x[1] for x in on[:12]])
h,div,T=load(A/'22_tube2.mid')
out=[]
for ev in T:
    ons=sorted({t for t,m in ev if m[0]>>4==9 and m[2]}); nxt={a:b for a,b in zip(ons,ons[1:])}
    same=collections.defaultdict(list)
    for t,m in ev:
        if m[0]>>4==9 and m[2]: same[m[1]].append(t)
    new=[]
    for t,m in ev:
        k=m[0]>>4
        if k==8 or k==9 and not m[2]: continue
        if m==b'\xff\x2f\x00': continue
        new.append((t,1,m))
        if k==9:
            ln=min(nxt.get(t,t+div*2)-t,div*2); ln=max(int(ln*.9),div//16)
            rp=[x for x in same[m[1]] if x>t]
            if rp: ln=min(ln,max(1,rp[0]-t))
            new.append((t+ln,0,bytes([0x80|m[0]&15,m[1],64])))
    new.sort(key=lambda x:(x[0],x[1])); new.append(((new[-1][0] if new else 0),2,b'\xff\x2f\x00'))
    r=b'';p=0
    for t,_,m in new:r+=enc(t-p)+m;p=t
    out.append(b'MTrk'+len(r).to_bytes(4)+r)
Path('/home/claude/deliver/22_tube2_repaired.mid').write_bytes(h+b''.join(out))
h,div,T=load(Path('/home/claude/deliver/22_tube2_repaired.mid')); z=n=0; pend=0
for ev in T:
    on={}
    for t,m in ev:
        k=m[0]>>4
        if k==9 and m[2]: n+=1; pend+=(m[0],m[1]) in on; on[(m[0],m[1])]=t
        elif k==8: s=on.pop((m[0]|16,m[1]),None); z+=s==t
    pend+=len(on)
print('repaired notes',n,'zero',z,'stuck/overlap',pend)
dup=0
for ev in load(A/'22_tube2.mid')[2]:
    c=collections.Counter((t,m) for t,m in ev if m[0]>>4==9 and m[2]); dup+=sum(v-1 for v in c.values())
left=0
for ev in T:
    c=collections.Counter()
    for t,m in ev:
        if m[0]>>4==9:c[m[1]]+=1
        elif m[0]>>4==8:c[m[1]]-=1
    left+=sum(abs(v) for v in c.values())
print('same-instant duplicate notes in original',dup,'| notes never released in repaired',left)
