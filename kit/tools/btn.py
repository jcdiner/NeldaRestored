import sys,struct; sys.path.insert(0,'/home/claude/work')
from cues import *
from PIL import Image,ImageDraw
import zipfile
sz=collections.defaultdict(list)
for n,L in enumerate(g.levels()):
    B={b.ident:b.data for b in t.level_blocks(L.data)[1]}; od=t.object_definitions(B[2]); P=B[3]; c,=struct.unpack_from('<H',P,0); rec=P[2+4*c:]; pos={}
    for k in range(len(rec)//32):
        o,x,y=struct.unpack_from('<Hhh',rec,k*32); pos.setdefault(o,(x,y))
    for i,o in enumerate(od):
        if o.type_name=='extension-21':
            d=[b.data for b in o.blocks if b.ident==0][0]; p=d.find(b'0ntB'); 
            w=None
            for q in range(p,p+40,2):
                a,b_=struct.unpack_from('<HH',d,q)
                if 15<=a<=400 and 12<=b_<=80: w=(a,b_);break
            lab=re.findall(rb'[\x20-\x7e]{2,}',d[p+4:p+140]); sz[w].append((n+1,o.name,pos.get(i),lab[0].decode() if lab else ''))
        if n==0 and o.type_name=='text': 
            d=[b.data for b in o.blocks if b.ident==0][0]; p=d.find(b'TEXT'); print(o.name,d[p:p+70].hex(' '))
for k,v in sorted(sz.items()): print(k,len(v),v[:6])
def btn(w,h,down):
    im=Image.new('RGB',(w,h),(192,192,192)); D=ImageDraw.Draw(im); W,G,K=(255,255,255),(128,128,128),(0,0,0)
    def edge(o,tl,br):
        D.line([(o,h-1-o),(o,o),(w-1-o,o)],fill=tl); D.line([(o,h-1-o),(w-1-o,h-1-o),(w-1-o,o)],fill=br)
    if down: edge(0,K,W); edge(1,G,(223,223,223))
    else: edge(0,W,K); edge(1,(223,223,223),G)
    return im
O=Path('/home/claude/deliver/buttons')
for k in sz:
    if k: 
        for nm,dn in(('normal',0),('pressed',1)): btn(*k,dn).save(O/f'button_{k[0]}x{k[1]}_{nm}.png')
