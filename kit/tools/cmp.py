from hlpdec import *
a=Doc('/home/claude/game/NELDNOCK.HLP'); b=Doc('help/full.hlp')
tx=lambda t:''.join(i[1] if i[0]=='t' else ' ' for r in t['recs'] for i in r['items'])
A={t['title']:tx(t) for t in a.topics}; Bm={t['title']:tx(t) for t in b.topics}
print('only full:',[x for x in Bm if x not in A]); print('only short:',[x for x in A if x not in Bm])
print('longer in full:',[(k,len(A[k]),len(Bm[k])) for k in A if k in Bm and A[k]!=Bm[k]])
print('chars',sum(map(len,A.values())),sum(map(len,Bm.values())))
def show(t):
    for r in t['recs']: print('  R',r['ty'],hex(r['pos']),[(i if i[0]!='link' else (i[1],hex(i[3]),i[4])) for i in r['items']][:26])
for k in (0,1,3): print(b.topics[k]['title'],hex(b.topics[k]['ns']),hex(b.topics[k]['sc'])); show(b.topics[k])
from collections import Counter
print(Counter(i[1] for t in b.topics for r in t['recs'] for i in r['items'] if i[0] in('macro','ext','win')))
print(Counter(tuple(i[1:4]) for t in b.topics for r in t['recs'] for i in r['items'] if i[0]=='table'))
print(Counter(k for t in b.topics for r in t['recs'] for i in r['items'] if i[0]=='para' for k in i[1]))
print({hex(p['border']) for t in b.topics for r in t['recs'] for i in r['items'] if i[0]=='para' for p in [i[1]] if 'border' in p})
