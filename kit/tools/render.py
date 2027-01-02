import sys; sys.path.insert(0,'/home/claude/work')
from dump import *
from PIL import Image, ImageDraw, ImageFont
def image(h): 
    p=Path(f'/home/claude/out/assets/images/img_{h:04d}.png'); return Image.open(p).convert('RGBA') if p.exists() else None
bank=g.segment(10).data; hs={i:struct.unpack_from('<hh',bank,o+16) for i,o,s in t.walk_bank(bank)}
def render(n):
    L=g.levels()[n]; B={b.ident:b.data for b in t.level_blocks(L.data)[1]}; od=t.object_definitions(B[2]); P=B[3]
    c,=struct.unpack_from('<H',P,0); ptr=struct.unpack_from(f'<{c}I',P,2); rec=2+4*c
    W=Image.new('RGBA',(633,435),(255,255,255,255)); D=ImageDraw.Draw(W); D.fontmode='1'
    base=P[rec:]
    print('count',c,'used',sum(p!=0xffffffff for p in ptr),'len',len(base),[hex(p) for p in ptr[:8]])
    seen=[]
    for k in range(len(base)//32):
        r=base[k*32:k*32+32]; seen.append(struct.unpack('<HhhH',r[:8]))
        o,x,y,ty=seen[-1]; ob=od[o] if o<len(od) else None
        d=next((b.data for b in ob.blocks if b.ident==0),b'') if ob else b''
        print(k,o,x,y,ty,ob and (ob.type_name,ob.name),r[8:].hex(), d[:24].hex())
if __name__=='__main__': render(int(sys.argv[1]))
