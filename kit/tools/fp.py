import numpy as np, scipy.signal as ss
y=np.load('st.npy').astype(np.float32)/32768; sr=44100; m=y.mean(1)
def spec(a,b):
    s=m[int(a*sr):int(b*sr)]; f,P=ss.welch(s,sr,nperseg=8192); return f,10*np.log10(P+1e-14)
for nm,a,b in(('hid2 frame6',311,318),('hid2 frame30',2131,2159),('nelda6',250,300),('multi',340,370),('eyeball',2425,2470),('m33',712,740),('snack2 credits',3005,3060),('polka',22,50),('tube1',1460,1500)):
    f,S=spec(a,b); sd=y[int(a*sr):int(b*sr)]; side=(sd[:,0]-sd[:,1]).std()/(sd.sum(1).std()+1e-9)
    print(f'{nm:16}','side/mid %.3f'%side,[(k,int(S[(f>=k*1000)&(f<k*1000+1000)].mean())) for k in(1,3,5,7,9,10,11,12,13,14,15,16)])
# hid2 : first ~7s each, envelope + harmonic profile, aligned
def seg(t0,d=7.0): 
    s=m[int(t0*sr):int((t0+d)*sr)]; f,tt,Z=ss.stft(s,sr,nperseg=4096,noverlap=4096-441); return f,tt,np.abs(Z)
f,tt,a=seg(311.0); best=None
def prof(Z): L=np.log1p(3000*Z[:int(10000/ (sr/4096))]); return L-L.mean(1,keepdims=True)
ref=prof(a)
for lab,t0 in(('35:31',2131.0),('35:38',2138.1),('35:45',2145.3)):
    bestc=(-1,0)
    for d in np.arange(-1.5,1.5,.02):
        _,_,z=seg(t0+d); q=prof(z); c=float((ref*q).sum()/np.linalg.norm(ref)/np.linalg.norm(q)); bestc=max(bestc,(c,d))
    print('hid2 5:11 vs',lab,'similarity %.3f at %+.2fs'%bestc)
# note harmonic analysis on m33 / hid2: use single isolated notes
def note(t0,midi,d=.25):
    s=m[int(t0*sr):int((t0+d)*sr)]*np.hanning(int((t0+d)*sr)-int(t0*sr)); A=np.abs(np.fft.rfft(s,65536)); fr=np.fft.rfftfreq(65536,1/sr); f0=440*2**((midi-69)/12)
    h=[A[(fr>k*f0*.985)&(fr<k*f0*1.015)].max() for k in range(1,13)]; h=20*np.log10(np.array(h)/max(h)+1e-6); return h.round().astype(int).tolist()
import re
from pathlib import Path
s=open('fix2.py').read().split("for nm in('22_tube2'")[0]; exec(s)
h,div,T=load(A/'03_hid2.mid'); tp=[int.from_bytes(q[3:6]) for ev in T for t,q in ev if q[:2]==b'\xff\x51']; print('tempo',tp)
on=[(t,q[1]) for t,q in T[1] if q[0]>>4==9 and q[2]]; off=[(t,q[1]) for t,q in T[1] if q[0]>>4==8 or q[0]>>4==9 and not q[2]]
spt=tp[0]/div/1e6; print('len',on[-1][0]*spt,'dur of first notes',[(p,round((min(t2 for t2,p2 in off if p2==p and t2>=t)-t)*spt,2)) for t,p in on[:8]])
env=np.sqrt(ss.convolve(m[int(310*sr):int(320*sr)]**2,np.ones(882)/882,'same'))[::2205]; print('env 310-320s',(20*np.log10(env+1e-6)).round().astype(int).tolist())
