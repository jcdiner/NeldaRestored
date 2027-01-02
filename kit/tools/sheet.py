from PIL import Image; from pathlib import Path; import wave
fs=sorted(Path('assets/images').glob('*.png')); ims=[(Image.open(f).convert('RGBA')) for f in fs]
big=[i for i in ims if i.width>=24 and i.height>=24]
W=1500; s=Image.new('RGB',(W,4000),(205,215,225)); x=y=rh=0
for i in sorted(big,key=lambda i:-i.height)[::3]:
    i.thumbnail((190,150))
    if x+i.width>W: x=0;y+=rh+4;rh=0
    s.paste(i,(x,y),i); x+=i.width+4; rh=max(rh,i.height)
s.crop((0,0,W,min(4000,y+rh))).save('/home/claude/work/sheet.png'); print(len(big),y+rh)
bad=0
for f in Path('assets/music').glob('*.mid'):
    b=f.read_bytes();n=int.from_bytes(b[10:12]);p=14
    for _ in range(n):
        if b[p:p+4]!=b'MTrk':bad+=1;break
        p+=8+int.from_bytes(b[p+4:p+8])
    if p>len(b):bad+=1
for f in Path('assets/sounds').glob('*.wav'):
    w=wave.open(str(f)); print(f.stem,w.getnchannels(),w.getframerate(),round(w.getnframes()/w.getframerate(),2),end=' | ')
print('\nbad midi',bad)
