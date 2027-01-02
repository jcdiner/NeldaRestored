from cues import *
kinds=collections.defaultdict(lambda:collections.defaultdict(int)); zones=collections.Counter(); act=collections.Counter(); mouse=collections.Counter()
for n,L in enumerate(g.levels()):
    B={b.ident:b.data for b in t.level_blocks(L.data)[1]}; od=t.object_definitions(B[2])
    P=B[3]; c,=struct.unpack_from('<H',P,0); rec=P[2+4*c:]; plc=collections.Counter(struct.unpack_from('<H',rec,k*32)[0] for k in range(len(rec)//32))
    for i,o in enumerate(od):
        if o.type_name in('extension-21','extension-22','extension-23','extension-25') : kinds[o.type_name][n+1]+=1
    names={i:o.name for i,o in enumerate(od)}; e=B[4]; base=6; s,=struct.unpack_from('<I',e,base); b=e[base+4:base+4+s]
    for o,z in t.event_groups(b):
        nc,na=b[o+2],b[o+3]; q=o+14
        for i in range(nc+na):
            zz,=struct.unpack_from('<H',b,q); x=b[q:q+zz]; ty,nu=i8(x[2]),i8(x[3])
            if i<nc and ty==-6: mouse[nu]+=1; zones[n+1]+=nu==-6
            if i>=nc and ty in(2,7) and nu in(1,2,3): act[nu]+=1
            if i>=nc and ty in(-3,-1): act[(ty,nu)]+=1
            q+=zz
for k,v in kinds.items(): print(k,sum(v.values()),'in',len(v),'frames',dict(v))
print('zone clicks',sum(zones.values()),'in',len(zones),'frames'); print('mouse/kb conds',mouse); print('actions',act)
print('frame sizes',{struct.unpack_from('<HH',L.data,4) for L in g.levels()})
