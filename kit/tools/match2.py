import re
src=open('match.py').read().split("if __name__")[0]
src=src[:src.index("sr,x=wf.read")]+"hop=2205;sr=22050;FPS=10.0\nM=np.arange(36,97)\ndef white(A):\n    return A-ss.convolve(A,np.ones((1,41),np.float32)/41,mode='same')\n"+src[src.index("def roll"):]
exec(src)
Pw=np.load('Pw.npy'); T0=8192/2/22050
from collections import defaultdict
print('LOCATE')
for p in sorted(A.glob('*.mid')):
    n=[q for q in roll(p) if q[2]!=9]; best=[]
    if not n: continue
    # several windows through the song, vote for start time
    tot=max(q[1] for q in n); W=min(12,tot); vote=[]
    for s in np.arange(0,max(tot-W,0.1),W):
        R=np.zeros((61,int(W*FPS)+2),np.float32)
        for a,b,c,pi,v in n:
            if 36<=pi<=96 and s<=a<s+W: i=int((a-s)*FPS); R[pi-36,i:min(R.shape[1],max(i+2,int(min(b-s,a-s+1.0)*FPS)))]=1
        if R.sum()<8: continue
        R=white(R);R/=np.linalg.norm(R)+1e-9;L=R.shape[1]
        q=sum(ss.fftconvolve(Pw[k],R[k][::-1],mode='valid') for k in range(61))/(np.sqrt(np.convolve((Pw**2).sum(0),np.ones(L),'valid'))+1e-6)
        z=q/q.std(); pk,_=ss.find_peaks(z,distance=40,height=6)
        for i in pk: vote.append((float(z[i]),round(float(q[i]),2),round(i/FPS+T0-s,1),round(float(s))))
    vote.sort(reverse=True); st=[]
    for v in vote[:60]:
        for g in st:
            if abs(g[0]-v[2])<3: g[1]+=1; g[2]=max(g[2],v[1]); break
        else: st.append([v[2],1,v[1]])
    st.sort(key=lambda g:-g[1]*g[2]); print(p.stem,f'{tot:.0f}s',[(f'{int(a)//60}:{int(a)%60:02d}',c,q) for a,c,q in st[:4]],flush=True)
