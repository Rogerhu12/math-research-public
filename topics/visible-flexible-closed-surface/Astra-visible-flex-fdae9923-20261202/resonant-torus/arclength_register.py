import numpy as np
from finite_field_curvature import curvature
from finite_twojet import splines

def zero_mean_primitive(arr):
    n=arr.shape[1]
    f=np.fft.rfft(arr,axis=1)
    f[:,0]=0
    f[:,1:]/=1j*np.arange(1,f.shape[1])
    if n%2==0:f[:,-1]=0
    v=np.fft.irfft(f,n=n,axis=1)
    return v-v[:,0,None]

def audit(sp,q,ny,nu):
    am0,am1,am2=0,0,0
    where=None
    for y in np.array_split(np.r_[0.,(np.arange(ny)+.419)/ny,1.],max(1,ny//18)):
        x,n,v,w,wu_y=curvature(sp,y,2*np.pi*np.arange(nu)/nu,q,geometry=2)
        dot=lambda a,b:(a*b).sum(axis=2)
        E=dot(v,v);F=dot(v,w);G=dot(w,w)
        speed=np.sqrt(G); av=speed.mean(axis=1)[:,None]; sy=dot(w,wu_y)/speed
        Uu=speed/av
        Uy=zero_mean_primitive(sy/av-speed*sy.mean(axis=1)[:,None]/av**2)
        t=Uy/Uu
        E1=E-2*F*t+G*t*t;F1=(F-G*t)/Uu
        Emean=(E1*Uu).mean(axis=1)[:,None]
        e=E1/Emean-1;f=F1/np.sqrt(Emean*av**2)
        err=abs(e)/2+np.hypot(e/2,f)
        ip=np.unravel_index(np.argmax(err),err.shape)
        if err[ip]>am0:am0=err[ip];where=(y[ip[0]],2*np.pi*ip[1]/nu)
        am1=max(am1,abs(e).max());am2=max(am2,abs(f).max())
    return am0,am1,am2,where
if __name__=='__main__':
    s=splines(256)
    for ny,nu in [(257,192),(521,384)]:
        print(ny,nu,audit(s,.00045,ny,nu),flush=True)
