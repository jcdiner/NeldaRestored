from cues import *
VK={0x20:'Space',0x0d:'Enter',0x1b:'Esc',0x25:'Left',0x26:'Up',0x27:'Right',0x28:'Down',0x10:'Shift',0x11:'Ctrl',9:'Tab',8:'Backspace',0x2e:'Del'}
vk=lambda v:VK.get(v,chr(v) if 48<=v<=90 else f'F{v-0x6f}' if 0x70<=v<=0x7b else hex(v))
keys=collections.defaultdict(set);cnt=collections.Counter();pl=collections.Counter();plx=collections.defaultdict(list);mouse=collections.defaultdict(set);acts=collections.defaultdict(collections.Counter)
for n,L in enumerate(g.levels()):
    B={b.ident:b.data for b in t.level_blocks(L.data)[1]}; s=B[4]; z,=struct.unpack_from('<I',s,6); b=s[10:10+z]; names={i:o.name for i,o in enumerate(t.object_definitions(B[2]))}
    for k,(o,_) in enumerate(t.event_groups(b)):
        q=o+14; ks=[];ds=[]
        for i in range(b[o+2]+b[o+3]):
            zz,tx=ev.ace(b,q,i<b[o+2],names); x=b[q:q+zz]; q+=zz; ty,nu=i8(x[2]),i8(x[3])
            if i<b[o+2] and ty==-6:
                m=re.search(r'P14:(..)(..)',tx)
                if m: v=vk(int(m.group(1),16)); keys[(nu,v)].add(n+1); cnt[(nu,v)]+=1; ks.append((nu,v))
                else: mouse[nu].add(n+1)
            elif i<b[o+2] and ty==-7: pl[(nu,x[4] if 0 else struct.unpack_from('<H',x,4)[0])]+=1; plx[nu].append((n+1,k+1,tx[:90]))
            elif i>=b[o+2]: ds.append(tx.split('|')[0].strip()[:40])
        for a in ks: acts[a].update(ds)
for a in sorted(cnt,key=lambda a:-cnt[a]): print(a,cnt[a],'frames',sorted(keys[a]) if len(keys[a])<14 else f'{len(keys[a])} frames',acts[a].most_common(4))
print('mouse',{k:len(v) for k,v in mouse.items()}); print('player',pl); [print(k,v[:3]) for k,v in plx.items()]
mv=collections.Counter()
for n in (6,9,12,15,18,21,24,27,30,33,37):
    B={b.ident:b.data for b in t.level_blocks(g.levels()[n].data)[1]}
    for o in t.object_definitions(B[2]):
        if o.type_name=='active' and re.search('nelda',o.name,re.I): mv[(n+1,o.name)]+=1; 
print(mv)
print([S for S in re.findall(r'(?:[\x20-\x7e]){4,}',g.segment(9).data.decode('utf-16le','ignore'))])
