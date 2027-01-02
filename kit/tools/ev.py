import sys; sys.path.insert(0,'/home/claude/work')
from dump import *
i8=lambda b:struct.unpack('b',bytes([b]))[0]
def expr(p,off,names):
    o=[]
    while off+4<=len(p):
        ty,nu=i8(p[off]),i8(p[off+1]); 
        if ty==0 and nu==0: break
        z,=struct.unpack_from('<H',p,off+2); d=p[off+4:off+z]
        if ty==-1 and nu==0: o.append(str(struct.unpack_from('<i',d)[0]))
        elif ty==-1 and nu==3: o.append(repr(d.split(b'\0')[0].decode('latin1')))
        elif ty==0 : o.append({2:'+',4:'-',6:'*',8:'/'}.get(nu,f'op{nu}'))
        elif ty>=2: 
            oi=struct.unpack_from('<H',d)[0] if len(d)>=2 else -1
            o.append(f'<{names.get(oi,oi)}:t{ty}.e{nu} {d[4:].hex()}>')
        else: o.append(f'<t{ty}.e{nu} {d.hex()}>')
        if z<4: break
        off+=z
    return ' '.join(o)
def ace(b,off,cond,names):
    z,=struct.unpack_from('<H',b,off); x=b[off:off+z]; ty,nu=i8(x[2]),i8(x[3]); obj,ol=struct.unpack_from('<HH',x,4); fl,f2,np,dt=x[8:12]
    q=14 if cond else 12; ps=[]
    for _ in range(np):
        ps_,=struct.unpack_from('<H',x,q)
        if ps_<4: break
        code,=struct.unpack_from('<H',x,q+2); d=x[q+4:q+ps_]
        if code in(22,23,45,15,27,46,52,62): ps.append(f'P{code}[cmp{struct.unpack_from("<H",d)[0]}] '+expr(d,2,names))
        elif code in (6,7,): ps.append(f'P{code} {S(d)}')
        else: ps.append(f'P{code}:{d.hex()}')
        q+=ps_
    nm=names.get(obj,obj) if ty>=2 else ''
    return z,f"{'NOT ' if cond and f2&1 else ''}t{ty}.{'c' if cond else 'a'}{nu} {nm} | "+' ; '.join(ps)
def events(n):
    L=g.levels()[n]; B={b.ident:b.data for b in t.level_blocks(L.data)[1]}; e=B[4]; od=t.object_definitions(B[2])
    names={}
    for i,o in enumerate(od): names[i]=o.name+(f'#{i}')
    s,=struct.unpack_from('<I',e,0); b=e[4:4+s]
    print('=== EVENTS',n,L.data[8:40].split(b'\0')[0])
    for k,(o,z) in enumerate(t.event_groups(b)):
        nc,na,fl=b[o+2],b[o+3],struct.unpack_from('<H',b,o+4)[0]; q=o+14
        print(f'[{k+1}] flags {fl:04x}')
        try:
            for i in range(nc): zz,sx=ace(b,q,True,names); print('   IF ',sx); q+=zz
            for i in range(na): zz,sx=ace(b,q,False,names); print('   DO ',sx); q+=zz
        except Exception as ex: print('   ERR',ex,b[q:o+z][:60].hex())
if __name__=='__main__':
    for n in map(int,sys.argv[1:]): events(n)
