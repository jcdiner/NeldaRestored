import io,contextlib; from cues import *
no=[];rd=[];wr=[];paths=collections.Counter();multi=[]
for n,L in enumerate(g.levels()):
    B={b.ident:b.data for b in t.level_blocks(L.data)[1]}; k=[o.name for o in t.object_definitions(B[2]) if o.type_name=='extension-20']
    nm=L.data[8:40].split(b'\0')[0].decode()
    if not k: no.append((n+1,nm)); continue
    if len(k)>1: multi.append((n+1,nm,len(k)))
    s=B[4]; base=6; z,=struct.unpack_from('<I',s,base); b=s[base+4:base+4+z]; r=w=0
    names={}
    for o,q0 in t.event_groups(b):
        q=o+14
        for i in range(b[o+2]+b[o+3]):
            zz,tx=ev.ace(b,q,i<b[o+2],names); q+=zz
            r+=':t32.e' in tx; w+=tx.startswith('t32.a') and 'a54' not in tx.split()[0]
            for m in re.findall(r"'([^']*\.ini)'",tx,re.I): paths[m]+=1
    if r: rd.append(n+1)
    if w: wr.append(n+1)
print('no ini',no);print('multiple',multi);print('reads',rd);print('other ini actions',wr);print(paths)
