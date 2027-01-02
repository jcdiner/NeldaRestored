import numpy as np, scipy.signal as ss, scipy.io.wavfile as wf, json
from pathlib import Path
import sys; sys.argv=['x']
exec(open('fix2.py').read().split("for nm in('22_tube2'")[0])
sr,x=wf.read('pt.wav'); x=x.astype(np.float32)/32768
hop=2205; N=8192; FPS=sr/hop
f,tt,S=ss.stft(x,sr,nperseg=N,noverlap=N-hop,boundary=None,padded=False); S=np.abs(S).astype(np.float32)
# semitone bands 36..96
M=np.arange(36,97); fr=440*2**((M-69)/12)
P=np.stack([S[max(1,int(np.floor(q*2**(-.4/12)*N/sr))):int(np.ceil(q*2**(.4/12)*N/sr))+1].max(0) for q in fr]); P=np.log1p(200*P)
def white(A): A=A-ss.convolve(A,np.ones((1,41),np.float32)/41,mode='same'); return A
Pw=white(P); np.save('Pw.npy',Pw); np.save('P.npy',P)
def roll(fn,start=0):
    h,div,T=load(fn); tm=sorted((t,int.from_bytes(m[3:6])) for ev in T for t,m in ev if m[:2]==b'\xff\x51') or [(0,500000)]
    def sec(t):
        s=0;l=0;u=500000
        for a,b in tm:
            if a>=t:break
            s+=(a-l)*u;l=a;u=b
        return (s+(t-l)*u)/div/1e6
    notes=[]
    for ev in T:
        on={}
        for t,m in ev:
            k=m[0]>>4;c=m[0]&15
            if k==9 and m[2]: on[(c,m[1])]=(t,m[2])
            elif k in(8,9):
                o=on.pop((c,m[1]),None)
                if o: notes.append((sec(o[0]),sec(t),c,m[1],o[1]))
    return notes
if __name__=='__main__':
    res=[]
    for p in sorted(A.glob('*.mid')):
        n=roll(p); n=[q for q in n if q[2]!=9]
        if not n: continue
        end=min(max(q[1] for q in n),25); R=np.zeros((61,int(end*FPS)+2),np.float32)
        for a,b,c,pi,v in n:
            if 36<=pi<=96 and a<end: i=int(a*FPS); R[pi-36,i:min(R.shape[1],max(i+2,int(min(b,a+1.5)*FPS)))]=1
        R=white(R); R/=np.linalg.norm(R)+1e-9; L=R.shape[1]
        cc=sum(ss.fftconvolve(Pw[k],R[k][::-1],mode='valid') for k in range(61))
        en=np.sqrt(np.convolve((Pw**2).sum(0),np.ones(L),'valid'))+1e-6; q=cc/en
        pk,_=ss.find_peaks(q,distance=int(max(3,min(end,8))*FPS),height=.22); pk=sorted(pk,key=lambda i:-q[i])[:8]
        print(p.stem,f'len{end:.0f}s','med',round(float(np.median(q)),3),[(f'{int(i/FPS)//60}:{int(i/FPS)%60:02d}',round(float(q[i]),2)) for i in pk],flush=True)
