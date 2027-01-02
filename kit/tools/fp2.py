import numpy as np, scipy.signal as ss
y=np.load('st.npy').astype(np.float32)/32768; sr=44100; m=y.mean(1)
for nm,a,b in(('nelda6',250,300),('eyeball',2425,2470),('hid2',311,317),('polka',22,50),('credits',3005,3060)):
    f,tt,Z=ss.stft(m[a*sr:b*sr],sr,nperseg=8192); L=np.log(np.abs(Z)+1e-7); i=np.where((f>7600)&(f<10800))[0]
    r=[]
    for c in (10000,10500,11025,11500,12000):
        j=np.round((2*c-f[i])/(sr/8192)).astype(int); X=L[i]-L[i].mean(1,keepdims=True)-0; Y=L[j]-L[j].mean(1,keepdims=True); X=L[i].mean(1);Y=L[j].mean(1); X=X-ss.medfilt(X,31);Y=Y-ss.medfilt(Y,31); r.append((c,round(float(np.corrcoef(X,Y)[0,1]),2)))
    print(nm,'mirror correlation',r)
# hid2: chroma-aligned comparison incl. control
N=2048;H=220
def pr(t0,d):
    s=m[int(t0*sr):int((t0+d)*sr)]; f,_,Z=ss.stft(s,sr,nperseg=N,noverlap=N-H); A=np.abs(Z)[(f>150)&(f<8000)]; L=np.log1p(2000*A); L=ss.convolve(L,np.ones((1,5))/5,'same'); return L-L.mean(1,keepdims=True)
def cmpr(a,b,d=5.0,w=3.0):
    R=pr(a,d); big=pr(b-w,d+2*w); n=R.shape[1]; best=(-1,0)
    for k in range(big.shape[1]-n):
        q=big[:,k:k+n]; q=q-q.mean(1,keepdims=True); c=float((R*q).sum()/np.linalg.norm(R)/np.linalg.norm(q)); best=max(best,(round(c,3),round(k*H/sr-w,2)))
    return best
print('control 35:31 vs 35:38',cmpr(2131.5,2138.6)); print('control 35:38 vs 35:45',cmpr(2138.6,2145.7)); print('5:11 vs 35:31',cmpr(311.5,2131.5)); print('5:11 vs 35:38',cmpr(311.5,2138.6)); print('5:11 vs 35:45',cmpr(311.5,2145.7)); print('5:11 vs unrelated 37:00',cmpr(311.5,2220))
def avg(t0,d=5): f,P=ss.welch(m[int(t0*sr):int((t0+d)*sr)],sr,nperseg=4096); return f,10*np.log10(P+1e-13)
for t0 in(311.5,2131.5,2138.6): f,S=avg(t0); print(t0,[int(S[(f>=k*500)&(f<k*500+500)].max()) for k in range(0,16)])
