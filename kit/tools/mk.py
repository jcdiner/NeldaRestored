from cues import *
short={i:p.split('_',1)[1] for i,p in enumerate(tracks)}; short.update({4:'correct_a',17:'correct_b',19:'correct_c'})
ix={p:i for i,p in enumerate(tracks)}
K={0x41:'A',0x42:'B',0x43:'C',0x54:'T',0x46:'F'}
def trig(r):
    c=' && '.join(r['conds'])
    if 't-3.c-1 ' in c: return 'Start of frame'
    m=re.search(r't33\.c-50 (.+?) \|',c)
    if m: return f'Button "{m.group(1)}" clicked'
    m=re.search(r'P14:(..)',c)
    if m: return f'Key {K[int(m.group(1),16)]} pressed'
    if 't-6.c-6' in c: return 'Quiz answer clicked'
    if 'Level Score' in c or 't-7.c-2' in c: return 'Lesson failed'
    raise SystemExit(c)
M=[r for r in rows if r['act'] in(2,5)]; S=[r for r in rows if r['act']==4]
out=[]
for r in M:
    i=ix[r['track']]; L=1 if r['act']==2 else int(r['loop']); fus=L if L<10 else 0
    out.append(dict(frame=r['f'],name=r['name'],line=r['line'],trigger=trig(r),track=short[i],orig='Play music' if r['act']==2 else f'Play and loop music, {L} time'+('s' if L!=1 else ''),plays={0:'Loops',1:'Once',5:'5 times'}[fus],loops=fus,cue=f'{fus}{short[i]}'))
print(len(out),collections.Counter(o['plays'] for o in out),collections.Counter(o['trigger'].split('"')[0] for o in out))
sf={o['frame'] for o in out if o['trigger']=='Start of frame'}; print('frames without start cue',[n for n in range(1,51) if n not in sf])
print(collections.Counter(o['track'] for o in out)); print('per track modes',{k:sorted({o['loops'] for o in out if o['track']==k}) for k in {o['track'] for o in out}})
dup=collections.Counter((o['frame'],o['line']) for o in out); print('multi',[k for k,v in dup.items() if v>1])
json.dump(out,open('cues.json','w'))
print('sfx loops',[(r['f'],r['line'],r['loop']) for r in S])
