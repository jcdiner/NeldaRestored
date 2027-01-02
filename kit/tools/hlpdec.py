import sys; sys.path.insert(0,'/home/claude/work')
from hlp import *
def lz(b):
    o=bytearray(); p=0
    while p<len(b):
        f=b[p]; p+=1
        for k in range(8):
            if p>=len(b): break
            if f>>k&1:
                if p+2>len(b): p=len(b); break
                v=U16(b,p); p+=2; n=(v>>12)+3; q=len(o)-(v&0xfff)-1
                for _ in range(n): o.append(o[q] if q>=0 else 32); q+=1
            else: o.append(b[p]); p+=1
    return bytes(o)
def rle(b):
    o=bytearray(); p=0
    while p<len(b):
        c=b[p]; p+=1
        if c&0x80: o+=b[p:p+(c&0x7f)]; p+=c&0x7f
        elif p<len(b): o+=b[p:p+1]*c; p+=1
    return bytes(o)
class R:
    def __init__(s,b): s.b=b; s.p=0
    def u8(s): s.p+=1; return s.b[s.p-1]
    def u16(s): s.p+=2; return U16(s.b,s.p-2)
    def i16(s): s.p+=2; return I16(s.b,s.p-2)
    def u32(s): s.p+=4; return U32(s.b,s.p-4)
    def cw(s): return s.u16()>>1 if s.b[s.p]&1 else s.u8()>>1
    def ci(s): return (s.u16()>>1)-0x4000 if s.b[s.p]&1 else (s.u8()>>1)-0x40
    def cl(s): return (s.u32()>>1)-0x40000000 if s.b[s.p]&1 else (s.u16()>>1)-0x4000
    def cd(s): return s.u32()>>1 if s.b[s.p]&1 else s.u16()>>1
class Doc(Hlp):
    def __init__(s,path):
        super().__init__(path); sy=s.file('|SYSTEM'); s.minor=U16(sy,2); s.flags=U16(sy,10); s.title='';s.macros=[]; s.contents=0; s.copyright=''
        assert s.minor==21 and s.flags in(0,4), f'unsupported variant {s.minor}/{s.flags}'
        p=12
        while p+4<=len(sy):
            t,l=U16(sy,p),U16(sy,p+2); v=sy[p+4:p+4+l]; p+=4+l
            if t==1: s.title=v.split(b'\0')[0].decode('cp1252')
            if t==2: s.copyright=v.split(b'\0')[0].decode('cp1252')
            if t==3: s.contents=U32(v,0)
            if t==4: s.macros.append(v.split(b'\0')[0].decode('cp1252'))
        ph=s.file('|Phrases'); n=U16(ph,0); off=[U16(ph,8+2*i) for i in range(n+1)]; dat=lz(ph[8+2*(n+1):]); assert len(dat)==U32(ph,4)
        s.ph=[dat[off[i]-off[0]:off[i+1]-off[0]] for i in range(n)]
        f=s.file('|FONT'); nf,nd,fo,do=struct.unpack_from('<4H',f); L=(do-fo)//nf; assert fo==8
        s.faces=[f[fo+i*L:fo+i*L+L].split(b'\0')[0].decode('cp1252') for i in range(nf)]; s.fonts=[]
        for i in range(nd):
            a,hp,fam,fi=struct.unpack_from('<BBBH',f,do+i*11); fg=tuple(f[do+i*11+5:do+i*11+8]); s.fonts.append(dict(attr=a,pt=hp/2,fam=fam,face=s.faces[fi],fg=fg))
        s.ctx={}
        for P in s.leaves(s.file('|CONTEXT')):
            for i in range(I16(P,2)): s.ctx[U32(P,8+8*i)]=U32(P,12+8*i)
        s.kw=[]; kd=s.file('|KWDATA') if '|KWDATA' in s.files else b''
        if kd:
            for P in s.leaves(s.file('|KWBTREE')):
                p=8
                for i in range(I16(P,2)):
                    e=P.index(b'\0',p); c,o=U16(P,e+1),U32(P,e+3); s.kw.append((P[p:e].decode('cp1252'),[U32(kd,o+4*j) for j in range(c)])); p=e+7
        s.read()
    def phrases(s,b):
        o=bytearray(); p=0
        while p<len(b):
            c=b[p]; p+=1
            if 0<c<16:
                v=256*(c-1)+b[p]; p+=1; o+=s.ph[v>>1]; 
                if v&1: o+=b' '
            else: o.append(c)
        return bytes(o)
    def read(s):
        T=s.file('|TOPIC'); B=[T[i:i+4096] for i in range(0,len(T),4096)]
        s.blk=[(lz(b[12:]) if s.flags==4 else b[12:]) for b in B]; first=[U32(b,4) for b in B]
        def rd(pos,n):
            o=b''; bl,of=pos>>14,(pos&0x3fff)-12
            while len(o)<n:
                c=s.blk[bl][of:of+n-len(o)]
                o+=c; bl+=1; of=0
                if bl>=len(s.blk) and len(o)<n: raise ValueError('short')
            return o
        pos=12; s.topics=[]; toff=0; cur=None; curblk=-1; s.stat={'links':0,'mismatch':0}
        while pos not in (0xffffffff,) and pos>>14<len(s.blk):
            h=rd(pos,21); bs,d2,pv,nx,d1,ty=struct.unpack('<iiIIiB',h)
            if bs<=21 and nx==0xffffffff and d1<=21: break
            whole=rd(pos,bs); L1=whole[21:d1]; raw=whole[d1:]; L2=s.phrases(raw) if d2>len(raw) else raw
            if len(L2)!=d2: s.stat['mismatch']+=1
            s.stat['links']+=1
            if pos>>14!=curblk: curblk=pos>>14; toff=curblk*0x8000
            if ty==2:
                tb,bk,fw,num,ns,sc,nt=struct.unpack_from('<iIIIIII',L1); parts=L2.split(b'\0')
                cur=dict(off=toff,bk=bk,fw=fw,num=num,ns=ns,sc=sc,title=parts[0].decode('cp1252'),macros=[x.decode('cp1252') for x in parts[1:] if x],recs=[]); s.topics.append(cur)
            elif ty in(0x20,0x23):
                r=R(L1); r.cl(); n=r.cw(); cur['recs'].append(dict(pos=pos,off=toff,len=n,ty=ty,items=s.record(r,L2,ty))); toff+=n
            elif ty==1: raise ValueError('hc30')
            else: print('unknown record',ty)
            if nx==0xffffffff or nx==0: break
            pos=nx
    def record(s,r,L2,ty):
        strs=L2; q=0; out=[]
        def text():
            nonlocal q
            e=strs.find(b'\0',q); e=len(strs) if e<0 else e; t=strs[q:e]; q=e+1; return t.decode('cp1252')
        cols=1
        if ty==0x23:
            cols=r.u8(); tt=r.u8(); mw=r.i16() if tt in(0,2) else None; w=[(r.i16(),r.i16()) for _ in range(cols)]; out.append(('table',cols,tt,mw,w))
        while True:
            if ty==0x23:
                c=r.i16()
                if c==-1: break
                r.p+=3; out.append(('cell',c))
            r.p+=4; f=r.u16(); P={}
            if f&1: r.cl()
            for bit,n in((2,'sb'),(4,'sa'),(8,'ls'),(0x10,'li'),(0x20,'ri'),(0x40,'fi')):
                if f&bit: P[n]=r.ci()
            if f&0x100: P['border']=r.u8(); P['bw']=r.u16()
            if f&0x200:
                P['tabs']=[]
                for _ in range(r.ci()):
                    x=r.cw(); P['tabs'].append((x&0x3fff, r.cw() if x&0x4000 else 0))
            P['al']='right' if f&0x400 else 'center' if f&0x800 else 'left'
            if f&0x1000: P['nowrap']=1
            out.append(('para',P))
            while True:
                t=text()
                if t: out.append(('t',t))
                c=r.u8()
                if c==0xff: break
                elif c==0x80: out.append(('font',r.u16()))
                elif c==0x81: out.append(('br',))
                elif c==0x82: out.append(('par',))
                elif c==0x83: out.append(('tab',))
                elif c in(0x86,0x87,0x88):
                    k=r.u8(); l=r.cl(); hs=r.cw() if k==0x22 else 0; e=r.p+l
                    if k in(3,0x22): emb=r.u16(); out.append(('pic',{0x86:'char',0x87:'left',0x88:'right'}[c],emb,r.u16() if emb==0 else r.b[r.p:e]))
                    else: out.append(('win',r.b[r.p:e]))
                    r.p=e
                elif c==0x89: out.append(('end',))
                elif c==0x8b: out.append(('t','\xa0'))
                elif c==0x8c: out.append(('t','\u2011'))
                elif c in(0xc8,0xcc): l=r.u16(); out.append(('macro',r.b[r.p:r.p+l].split(b'\0')[0].decode('cp1252'),c==0xcc)); r.p+=l
                elif c in(0xe0,0xe1): out.append(('link','popup' if c==0xe0 else 'jump','off',r.u32(),0))
                elif c in(0xe2,0xe3,0xe6,0xe7): out.append(('link','jump' if c&1 else 'popup','hash',r.u32(),c>=0xe6))
                elif c in(0xea,0xeb,0xee,0xef):
                    l=r.u16(); out.append(('ext',c,r.b[r.p:r.p+l])); r.p+=l
                elif c==0x20: r.u32()
                elif c==0x21: r.u16()
                else: raise ValueError(f'cmd {c:#x} at {r.p}')
            if ty!=0x23: break
        if r.p<len(r.b)-3: out.append(('LEFT',len(r.b)-r.p))
        s.stat['unread']=s.stat.get('unread',0)+(len(strs)-q>1)
        return out
    def bitmap(s,n):
        b=s.file(f'|bm{n}'); pics=[]
        for i in range(U16(b,2)):
            o=U32(b,4+4*i); r=R(b[o:]); ty=r.u8(); pk=r.u8()
            if ty not in(5,6): pics.append((ty,None)); continue
            xd=r.cd(); yd=r.cd(); pl=r.cw(); bc=r.cw(); w=r.cd(); h=r.cd(); cu=r.cd(); ci=r.cd(); cs=r.cd(); hs=r.cd(); co=r.u32(); ho=r.u32()
            np=(cu or 1<<bc) if ty==6 and bc<=8 else 0; pal=[tuple(r.b[r.p+4*k:r.p+4*k+3][::-1]) for k in range(np)]
            d=r.b[co:co+cs]; d=rle(lz(d)) if pk==3 else lz(d) if pk==2 else rle(d) if pk==1 else d
            pics.append((ty,dict(w=w,h=h,bc=bc,pl=pl,pal=pal,data=d,dpi=xd,hot=r.b[ho:ho+hs] if hs else b'')))
        return pics
if __name__=='__main__':
    d=Doc(sys.argv[1]); print(d.title,'|',d.copyright,d.macros,hex(d.contents)); print(d.stat,'topics',len(d.topics),'ctx',len(d.ctx),'kw',len(d.kw)); print(d.faces); 
    for i,f in enumerate(d.fonts): print(i,f)
    for t in d.topics: print(hex(t['off']),t['title'],'| bk',hex(t['bk']),'fw',hex(t['fw']),'ns',hex(t['ns']),t['macros'],len(t['recs']))
    bad=set(i[3] for t in d.topics for r in t['recs'] for i in r['items'] if i[0]=='link' and i[2]=='hash' and i[3] not in d.ctx); print('unresolved links',bad)
    from collections import Counter
    print(Counter(i[0] for t in d.topics for r in t['recs'] for i in r['items']))
    for n in range(sum(k.startswith('|bm') for k in d.files)):
        print(n,[(ty,(p['w'],p['h'],p['bc'],len(p['data']),((p['w']*p['bc']+31)//32*4)*p['h'],p['hot'][:8]) if p else 'metafile') for ty,p in d.bitmap(n)],end=' ')
