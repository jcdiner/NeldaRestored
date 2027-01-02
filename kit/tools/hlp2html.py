#!/usr/bin/env python3
"""WinHelp 3.1 (.hlp) -> one self-contained HTML file.  usage: hlp2html.py in.hlp out.html "Title" """
import sys,json,html,base64,io,bisect
from hlpdec import Doc,U16,U32
from PIL import Image
src,dst,title=sys.argv[1:4]; d=Doc(src); esc=lambda s:html.escape(s,quote=True)
tops=[t for t in d.topics if t['recs']]; idx={id(t):i for i,t in enumerate(tops)}; offs=[t['off'] for t in tops]
fix={i for i,t in enumerate(tops)}
def target(off):
    i=max(0,bisect.bisect_right(offs,off)-1); t=tops[i]; k=max([j for j,r in enumerate(t['recs']) if r['off']<=off] or [0]); return i,k
unres=[]
def link(kind,h,how,plain=1):
    o=h if how=='off' else d.ctx.get(h)
    if o is None: unres.append(h); return 'class="dead"'
    i,k=target(o); return f'class="lk{"" if plain else " hs"}" href="#t{i}" data-k="{kind}" data-t="{i}" data-r="{k}"'
def png(n):
    ty,p=d.bitmap(n)[0]; st=(p['w']*p['bc']+31)//32*4; assert p['bc'] in(1,4,8) and len(p['data'])>=st*p['h']
    im=Image.new('P',(p['w'],p['h'])); im.putpalette([c for q in p['pal'] for c in q]); px=im.load()
    for y in range(p['h']):
        row=p['data'][(p['h']-1-y)*st:][:st]
        for x in range(p['w']): px[x,y]=row[x] if p['bc']==8 else (row[x>>1]>>(0 if x&1 else 4))&15 if p['bc']==4 else (row[x>>3]>>(7-x%8))&1
    b=io.BytesIO(); im.save(b,'PNG'); hot=[]; H=p['hot']
    if H and H[0]==1:
        for k in range(U16(H,1)):
            q=7+15*k; hot.append((H[q],[U16(H,q+3+2*j) for j in range(4)],U32(H,q+11)))
    return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),p['w'],p['h'],hot
nb=sum(k.startswith('|bm') and k[3:].isdigit() for k in d.files); pics=[png(n) for n in range(nb)]
def picture(pos,n):
    _,w,h,hot=pics[n]; o=f'<span class="pic {pos}" style="width:{w}px;height:{h}px"><i class="b b{n}"></i>'
    for c,(x,y,W,H),hs in hot: o+=f'<a {link("jump" if c&1 else "popup",hs,"hash")} style="left:{x}px;top:{y}px;width:{W}px;height:{H}px" aria-label="hotspot"></a>'
    return o+'</span>'
pt=lambda v:f'{v/2:g}pt'
def render(rec,state):
    out=[]; items=rec['items']; P={}; open_=False; inl=None; tab=[]
    def pstyle():
        s=f'margin:{pt(max(P.get("sb",0),0))} {pt(P.get("ri",0))} {pt(max(P.get("sa",0),0))} {pt(P.get("li",0))};text-indent:{pt(P.get("fi",0))}'
        if P['al']!='left': s+=f';text-align:{P["al"]}'
        if P.get('nowrap'): s+=';white-space:nowrap'
        a=''
        if P.get('tabs'): a=' data-tabs="'+' '.join(f'{x/2:g}' for x,_ in P['tabs'])+'"'
        return f'<p style="{s}"{a} data-li="{P.get("li",0)/2:g}">'
    buf=''; paras=[]
    def flush(force=True):
        nonlocal buf
        if buf or force: paras.append(pstyle()+(buf or '')+(f'<span class="f{state["f"]}" style="text-decoration:none">&nbsp;</span>' if not strip(buf) else '')+'</p>'); buf=''
    strip=lambda s:s.replace(' ','') 
    cells={}; col=None; tbl=None
    for i in items:
        k=i[0]
        if k=='table': tbl=i
        elif k=='cell':
            if buf: flush()
            if col is not None: cells.setdefault(col,[]).extend(paras); paras.clear()
            col=i[1]
        elif k=='para':
            if buf: flush()
            P=i[1]
        elif k=='font': state['f']=i[1]
        elif k=='t':
            s=i[1]
            if d.fonts[state['f']]['face']=='Symbol': s=s.replace('\xb7','\u2022')
            buf+=f'<span class="f{state["f"]}">{esc(s)}</span>'
        elif k=='tab': buf+='<span class="tab"></span>'
        elif k=='br': buf+='<br>'
        elif k=='par':
            if inl: buf+='</a>'
            flush()
            if inl: buf='<a '+inl+'>'
        elif k=='pic': buf+=picture(i[1],i[3] if i[2]==0 else 0)
        elif k=='link': inl=link(i[1],i[3],i[2],i[4]); buf+='<a '+inl+'>'
        elif k=='end': buf+='</a>'; inl=None
        else: raise ValueError(k)
    if strip(buf): flush()
    if tbl:
        cells.setdefault(col,[]).extend(paras); w=tbl[4]
        return '<table><tr>'+''.join(f'<td style="width:{pt(w[c][0])};padding-right:{pt(max(w[c][1],0))}">{"".join(cells.get(c,[]))}</td>' for c in range(tbl[1]))+'</tr></table>'
    return ''.join(paras)
T=[]
for i,t in enumerate(tops):
    st={'f':0}; ns='';body=''
    for k,r in enumerate(t['recs']):
        h=f'<div id="t{i}r{k}">{render(r,st)}</div>'
        if t['ns']!=0xffffffff and t['ns']<=r['pos']<t['sc']: ns+=h
        else: body+=h
    g=lambda o: idx[id(tops[offs.index(o)])] if o in offs else -1
    T.append(dict(t=t['title'] or '(untitled)',n=ns,b=body,p=g(t['bk']),x=g(t['fw'])))
# contents tree: browse order, grouped under the topics the Contents page links to
chain=[];i=target(d.contents)[0];home=i
while i!=-1 and i not in chain: chain.append(i); i=T[i]['x']
top={target(d.ctx[x[3]] if x[2]=='hash' else x[3])[0] for r in tops[home]['recs'] for x in r['items'] if x[0]=='link'}
jumps=lambda i:[target(d.ctx[x[3]] if x[2]=='hash' else x[3])[0] for r in tops[i]['recs'] for x in r['items'] if x[0]=='link' and (x[1]=='jump' or i==home)]
parent={home:None}; queue=[home]
while queue:
    i=queue.pop(0)
    for j in jumps(i):
        if j in chain and j not in parent: parent[j]=i; queue.append(j)
for n,i in enumerate(chain):
    if i not in parent: parent[i]=parent[chain[n-1]] if parent[chain[n-1]] is not None else home
kids=lambda i:[j for j in chain if parent[j]==i]
node=lambda i:[i,[node(j) for j in kids(i)]]
tree=[[home,[]]]+[node(j) for j in kids(home)]
kw=[[w,sorted({target(o)[0] for o in os})] for w,os in d.kw]
def fcss(n,f):
    a=f['attr']; fam={'MS Sans Serif':'Arial','Helv':'Arial','Symbol':'Arial'}.get(f['face'],f['face'])
    s=f'font:{"italic " if a&2 else ""}{"bold " if a&1 else ""}{f["pt"]:g}pt "{fam}",{"monospace" if "Courier" in fam else "Arial,sans-serif"}'
    if a&0x14: s+=';text-decoration:underline'+(' double' if a&0x10 else '')
    if a&8: s+=';text-decoration:line-through'
    if f['fg']!=(1,1,0): s+=';color:rgb(%d,%d,%d)'%f['fg']
    return f'.f{n}{{{s}}}'
css='\n'.join(fcss(n,f) for n,f in enumerate(d.fonts))+'\n'+'\n'.join(f'.b{n}{{width:{w}px;height:{h}px;background:url({u})}}' for n,(u,w,h,_) in enumerate(pics))
page=open('/home/claude/work/shell.html').read()
page=page.replace('/*CSS*/',css).replace('__TITLE__',esc(title)).replace('__COPY__',esc(d.copyright)).replace('__DATA__',json.dumps(dict(T=T,tree=tree,kw=kw,home=home),ensure_ascii=False).replace('</','<\\/'))
open(dst,'w',encoding='utf-8').write(page)
print('topics',len(T),'browse chain',len(chain),'tree groups',len(tree),'keywords',len(kw),'pictures',nb,'unresolved',unres,'bytes',len(page))
def pr(n,l=0):
    print('  '*l+'-',T[n[0]]['t']); [pr(c,l+1) for c in n[1]]
for n in tree: pr(n)
