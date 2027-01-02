import sys; sys.path.insert(0,'/home/claude/work')
from render import *
im=Image.new('RGBA',(1100,700),(190,200,210,255)); D=ImageDraw.Draw(im)
B={b.ident:b.data for b in t.level_blocks(g.levels()[0].data)[1]}; x=y=10; rh=0
for o in t.object_definitions(B[2]):
    if o.type_name not in('active','backdrop','quick-backdrop'): continue
    # locate picture handle(s) from animation structure or data
    d=next((b.data for b in o.blocks if b.ident==0),b''); hh=[]
    if o.type_name=='active' and d[0x2a:0x2e]==b'SPRI':
        a=0x2e+struct.unpack_from('<H',d,0x2e)[0]
        for s in range(16):
            p,=struct.unpack_from('<h',d,a+4+2*s)
            if p<=0: continue
            for q in range(32):
                z,=struct.unpack_from('<h',d,a+p+2*q)
                if z<=0: continue
                e=a+p+z; n,=struct.unpack_from('<H',d,e+6); hh+=struct.unpack_from(f'<{n}H',d,e+8)
    print(o.type_name,o.name,sorted(set(hh)), d[:40].hex() if not hh else '')
    for h in sorted(set(hh))[:12]:
        i=image(h)
        if not i: continue
        if x+i.width>1090: x=10;y+=rh+18;rh=0
        im.paste(i,(x,y+12),i); D.text((x,y),str(h),fill=(0,0,0)); x+=max(i.width,24)+6; rh=max(rh,i.height)
im.save('mock.png')
