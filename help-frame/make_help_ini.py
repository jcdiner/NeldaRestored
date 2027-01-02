#!/usr/bin/env python3
"""Turn Neldnock.html into the text file read by the in-game help frame.
usage: make_help_ini.py Neldnock.html out.ini font.ttf [topic numbers...]
Every word comes from the HTML help. The script stops if any character is lost."""
import json,re,sys
from bs4 import BeautifulSoup
from PIL import ImageFont
SRC,OUT,FONT=sys.argv[1:4]; ONLY=[int(x) for x in sys.argv[4:]]
WIDTH=500; SHOWN=13                       # pixels per row in 14 pt Arial, rows on screen
font=ImageFont.truetype(FONT,19)          # 14 pt at 96 dpi = 18.7 px
s=open(SRC,encoding='utf8').read()
T=json.loads(re.search(r'(?s)<script id="d" type="application/json">(.*?)</script>',s).group(1))['T']
BOLD={m[1] for m in re.finditer(r'\.(f\d+)\{font:(?:italic )?bold',s)}
squash=lambda x:re.sub(r'\s+','',x)
fits=lambda x:font.getlength(x)<=WIDTH

def runs(p):
    """[(text, target or None)] for one paragraph"""
    out=[]
    for sp in p.find_all(['span','br']):
        c=sp.get('class') or []
        if sp.name=='br': x='\n'
        elif 'tab' in c: x=' '
        elif 'pic' in c: continue
        else: x=sp.get_text().replace('\xa0',' ')
        a=sp.find_parent('a'); k=(int(a['data-t']),int(a['data-r'])) if a and a.has_attr('data-t') else None
        if out and out[-1][1]==k: out[-1][0]+=x
        else: out.append([x,k])
    return [r for r in out if r[0]]

def wrap(x,indent=''):
    rows=[]
    for line in x.split('\n'):
        cur=''
        for w in re.findall(r'\S+\s*',line):
            if cur and not fits(indent+(cur+w).rstrip()): rows.append(indent+cur.rstrip()); cur=''
            cur+=w
        if cur.strip(): rows.append(indent+cur.rstrip())
    return rows

def layout(rs):
    """rows [(text,target)] for one paragraph. A link always has rows of its own."""
    whole=''.join(r[0] for r in rs).strip()
    if not whole: return []
    links={r[1] for r in rs if r[1]}
    if len(links)<2 and '\n' not in whole and fits(whole): return [(whole,links.pop() if links else None)]
    rs=[list(r) for r in rs if r[0]]
    for a,b in zip(rs,rs[1:]):            # punctuation after a link stays on the link's row
        if a[1] and not b[1]:
            m=re.match(r'[^\w\s"(]+',b[0])
            if m: a[0]+=m[0]; b[0]=b[0][m.end():]
    rows=[]
    for x,k in rs: rows+=[(r,k) for r in wrap(x.strip(' '))]
    return rows

def topic(i):
    t=T[i]; ns=BeautifulSoup(t['n'],'html.parser'); body=BeautifulSoup(t['b'],'html.parser')
    title=' '.join(' '.join(p.get_text() for p in ns.find_all('p')).replace('\xa0',' ').split(' ')).strip()
    rows=[]; mark={}; first=True; src=squash(title)
    for div in body.find_all('div',id=True,recursive=False):
        mark[int(div['id'].split('r')[1])]=len(rows)
        tr=div.find('tr')
        ps=div.find_all('p'); cells=[td.find_all('p') for td in tr.find_all('td')] if tr else []
        if tr and max(map(len,cells))<2:  # a real table row: put its cells on one line
            paras=[[x for c in cells for p in c for x in (runs(p)+[['   ',None]])]]
        else: tr=None; paras=[runs(p) for p in ps]
        for n,rs in enumerate(paras):
            src+=squash(''.join(r[0] for r in rs)); 
            r=layout(rs)
            if not r: continue
            if first and not title and not tr and not rs[0][1]:
                fs=[x for x in ps[n].find_all('span') if x.get_text().strip()]
                if fs and all(set(x.get('class',[]))&BOLD for x in fs):
                    title=' '.join(x for x,_ in r); first=False; continue
            first=False
            bullet=r[0][0].startswith('•')
            if rows and rows[-1][0].startswith('•') and not bullet: rows.append(('',None))
            rows+=r
            if r[-1][1] or not (bullet or tr): rows.append(('',r[-1][1]))   # blank row also takes the tap
    got=squash(title)+squash(''.join(x for x,_ in rows))
    if got!=src: sys.exit(f'WORDING CHANGED in topic {i} {t["t"]!r}\n{src}\n{got}')
    while rows and rows[-1]==('',None): rows.pop()
    return (title or t['t'].strip()),rows,mark

ids=ONLY or range(len(T)); topics={i:topic(i) for i in ids}; marks={i:topic(i)[2] for i in range(len(T))}
sizes={i:len(topic(i)[1]) for i in range(len(T))}
with open(OUT,'w',encoding='utf-8',newline='\r\n') as f:
    f.write('\n')                         # Android needs an empty first line
    for i,(title,rows,_) in topics.items():
        f.write(f'[t{i:03d}]\nn={len(rows)}\nt=|{title}\n')
        for n,(x,k) in enumerate(rows):
            if x: f.write(f'r{n}=|{x}\n')
            if k:
                top=min(marks[k[0]].get(k[1],0),max(0,sizes[k[0]]-SHOWN)) if k[1] else 0
                f.write(f'k{n}=t{k[0]:03d}{top:03d}\n')
        f.write('\n')
print(len(topics),'topics,',sum(len(r) for _,r,_ in topics.values()),'rows, longest topic',max(len(r) for _,r,_ in topics.values()),'; wording check passed')
