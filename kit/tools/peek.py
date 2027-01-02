from hlpdec import *
b=Doc('help/full.hlp')
def tx(t):
    o=''
    for r in t['recs']:
        for i in r['items']: o+= i[1] if i[0]=='t' else '\n' if i[0]=='par' else ' | ' if i[0]=='cell' else '\t' if i[0]=='tab' else ''
    return o
T={t['title']:t for t in b.topics}
for n in('All About NeldNock.ini','Saving a Game','Can I save a lesson and go back to it after closing the game?','Known Bugs'): print('#####',n); print(tx(T[n]))
from collections import Counter
cur=0; C=Counter(); 
for t in b.topics:
    for r in t['recs']:
        for i in r['items']:
            if i[0]=='font': cur=i[1]
            if i[0]=='t' and b.fonts[cur]['face'] in('Symbol','Wingdings'): C[(b.fonts[cur]['face'],i[1])]+=1
print(C); print(Counter((i[1],i[2],i[3] if i[2]==0 else 'emb') for t in b.topics for r in t['recs'] for i in r['items'] if i[0]=='pic'))
for n in(10,11,27): print(n,b.bitmap(n)[0][1]['hot'])
print([ (i[1],i[4]) for t in b.topics for r in t['recs'] for i in r['items'] if i[0]=='link' and not i[4]][:5])
