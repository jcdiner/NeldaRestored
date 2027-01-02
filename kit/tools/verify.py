import sys,struct,collections,re,json; sys.path.insert(0,'/home/claude/tools/KlikBack/src')
from pathlib import Path
import klikback.core.tgf.format as t, klikback.core.tgf.image as im
from PIL import Image
a=t.read(Path('/home/claude/game/NELDNOCK.cca')); b=t.read(Path('/home/claude/out/NELDNOCK.decompiled.cca'))
for i,n in ((5,'palette'),(10,'images'),(11,'fonts'),(12,'music'),(13,'sounds'),(4,'extlist'),(9,'menu')):
    print(n,'identical',a.segment(i).data==b.segment(i).data)
tot=[0,0]; same=0; diffs=[]
for n,(x,y) in enumerate(zip(a.levels(),b.levels())):
    X={k.ident:k.data for k in t.level_blocks(x.data)[1]};Y={k.ident:k.data for k in t.level_blocks(y.data)[1]}
    if X[3]==Y[3]: same+=1
    r=[]
    for j,Z in enumerate((X,Y)):
        e=Z[4]
        # sub-blocks in events: header 'Fra\0' u16, then u32 size + data
        p=6 if e[:4]==b'Fra\0' else 0
        for base in (6,0,2,4):
            if base+4>len(e): continue
            s,=struct.unpack_from('<I',e,base)
            if 0<s<=len(e)-base-4:
                g=t.event_groups(e[base+4:base+4+s])
                if sum(q[1] for q in g)>=s-4: r.append(len(g)); break
        else: r.append(None)
    diffs.append(r)
print('placement identical in',same,'of 50 frames'); print('event groups (orig,recovered):',diffs)
print('sum',[sum(q or 0 for q in c) for c in zip(*diffs)])
d=a.segment(4).data; print('exts',[s.decode() for s in re.findall(rb'[A-Za-z0-9_&\- \.]{4,}',d)])
pal=a.segment(5).data; P=[tuple(pal[4+4*i:7+4*i]) for i in range(256)]
O=Path('/home/claude/out/assets'); bank=a.segment(10).data; ok=0;sizes=[]
items=t.walk_bank(bank); print('item0',items[0])
for it in items:
    i,o,s=it
    try:
        rec=im.parse_record(bank[o:o+s]); rows=im.decode_rows(rec); h=len(rows); w=max(map(len,rows))
        img=Image.new('RGBA',(w,h)); img.putdata([(0,0,0,0) if v is None else P[v]+(255,) for r in rows for v in (r+[None]*(w-len(r)))]); img.save(O/f'images/img_{i:04d}.png'); ok+=1; sizes.append((w*h,i))
    except Exception as e: print('img',i,type(e).__name__,str(e)[:80])
print('images ok',ok,'of',len(items),'largest',sorted(sizes)[-12:])
for seg,kind in ((12,'music'),(13,'sounds')):
    D=a.segment(seg).data; k=0; names=[]
    for i,o,s in t.walk_bank(D):
        r=D[o:o+s]; nm=re.search(rb'[\x20-\x7e]{2,}',r[10:32]); nm=nm.group().decode() if nm else ''; names.append(nm); fn=re.sub(r'[^\w-]+','_',nm)
        if kind=='music':
            q=r.find(b'MThd'); 
            if q<0: print('no MThd',i,r[:40]);continue
            (O/f'music/{i:02d}_{fn}.mid').write_bytes(r[q:])
        else:
            q=32; tag,ch,rate,br,al,bits=struct.unpack_from('<HHIIHH',r,q); pcm=r[q+16:]
            if tag!=1: print('snd',i,r[:52].hex());continue
            pcm=pcm[pcm.find(b'')+0:]
            hdr=b'RIFF'+struct.pack('<I',36+len(pcm))+b'WAVEfmt '+struct.pack('<IHHIIHH',16,1,ch,rate,br,al,bits)+b'data'+struct.pack('<I',len(pcm)); (O/f'sounds/{i:02d}_{fn}.wav').write_bytes(hdr+pcm)
        k+=1
    print(kind,k,names)
