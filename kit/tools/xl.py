import json,re,subprocess,collections
from openpyxl import Workbook
from openpyxl.styles import PatternFill,Alignment,Font
C=json.load(open('cues.json')); ren={'33':'m33','34':'m34'}
from cues import tracks
info=subprocess.run(['python3','/home/claude/work/mid.py'],cwd='/home/claude/out/assets/music',capture_output=True,text=True).stdout
sec={l.split()[0]:float(re.search(r'fmt\d\s+([\d.]+)s',l).group(1)) for l in info.splitlines() if ' fmt' in l}
wb=Workbook(); w=wb.active; w.title='Cues'; n=len(C); H=4
w['A1']='Changed'; w['B1']=f'=COUNTIF(A{H+1}:A{H+n},TRUE)'; w['A2']='Left'; w['B2']=f'={n}-B1'
for c in('A1','A2'): w[c].font=Font(bold=True)
hd=['Done','Frame','Frame name','Line','Set MusicCue to','Plays','Trigger','Original action']; g=PatternFill('solid',fgColor='F3F3F3')
for j,h in enumerate(hd,1): c=w.cell(H,j,h); c.fill=g
use=collections.defaultdict(list)
for i,r in enumerate(C):
    t=ren.get(r['track'],r['track']); use[t].append(r)
    for j,v in enumerate([False,r['frame'],r['name'],r['line'],f"{r['loops']}{t}",r['plays'],r['trigger'],r['orig']],1): w.cell(H+1+i,j,v)
for k,x in zip('ABCDEFGH',(70,60,210,55,130,75,190,240)): w.column_dimensions[k].width=x/7
w.freeze_panes=f'A{H+1}'
T=wb.create_sheet('Tracks')
for j,h in enumerate(['File to record','Save audio as','Length (seconds)','Cues','Frames'],1): T.cell(1,j,h).fill=g
sp={'04_correct':'correct_a','17_correct':'correct_b','19_correct':'correct_c'}
for i,s in enumerate(tracks):
    nm=sp.get(s,s.split('_',1)[1]); nm=ren.get(nm,nm); U=use.get(nm,[]); fr=sorted({r['frame'] for r in U})
    for j,v in enumerate([s+'.mid',nm,round(sec[s],1),len(U),', '.join(map(str,fr)) if fr else 'Not used in the game'],1): T.cell(i+2,j,v)
for k,x in zip('ABCDE',(150,130,120,60,420)): T.column_dimensions[k].width=x/7
for r in range(2,32): T.cell(r,5).alignment=Alignment(wrap_text=True,vertical='top')
T.freeze_panes='A2'; wb.save('/home/claude/deliver/nelda_music_cues.xlsx')
print(n,sum(T.cell(r,4).value for r in range(2,32)),[ (T.cell(r,2).value,T.cell(r,5).value) for r in range(2,32) if T.cell(r,4).value==0])
