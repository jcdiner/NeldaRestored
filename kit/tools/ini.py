import io,contextlib,re,sys; sys.path.insert(0,'/home/claude/work')
import ev; from dump import *
tot={}; 
for n in range(50):
    s=io.StringIO()
    with contextlib.redirect_stdout(s): ev.events(n)
    x=s.getvalue(); a=re.findall(r"t32\.a54 .*?P45\[cmp\d+\] (.*)",x); r=len(re.findall(r':t32\.e4[89]',x)); w=len(re.findall(r't32\.a5[03]',x)); err=x.count('ERR')
    k=[o.name for o in t.object_definitions({b.ident:b.data for b in t.level_blocks(g.levels()[n].data)[1]}[2]) if o.type_name=='extension-20']
    print(n,g.levels()[n].data[8:40].split(b'\0')[0].decode(),'| ini objs',len(k),'setfile',len(a),set(a),'reads',r,'writes',w,'ERR' if err else '')
    if re.search(r'new lesson',x,re.I): print('   mentions new lesson')
