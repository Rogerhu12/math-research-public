"""Floating comparison of every spatial Fourier mode of a Taylor slab residual.
Sum the first eight time rows in differentiated Wiener norms. Bound all later
time rows by Wiener products. The angular and time sums have no sampling
cutoff inside the represented polynomial. Roundoff, radials, and the infinite
clock error require further enclosures before using this diagnostic as proof.
"""
import importlib.util
import json
import math
import sys
from pathlib import Path
import numpy as np
from scipy.fft import rfft,irfft,next_fast_len

p=Path(__file__).with_name('2026-12-05-a95a6ced-raw-angle-taylor-residual-diagnostic.py')
sp=importlib.util.spec_from_file_location('negative',p)
core=importlib.util.module_from_spec(sp)
sp.loader.exec_module(core)

def conv(a,b,degree=None,jet=False):
    n=len(a)+len(b)-1 if degree is None else degree
    def mul(x,y):
        if not jet: return x*y
        return np.array([sum(math.comb(j,i)*x[i]*y[j-i] for i in range(j+1)) for j in range(3)])
    return [sum((mul(a[i],b[k-i]) for i in range(max(0,k+1-len(b)),min(k+1,len(a))))) for k in range(n)]

def wa(a,order=2):
    v=abs(a).copy();v[1:]*=2;n=2*np.arange(len(v),dtype=np.longdouble)
    return np.array([np.sum(v*n**j) for j in range(order+1)])

def audit(poly,F,t,h,c):
    d=poly.shape[0]-1;M=poly.shape[-1]-1
    N=next_fast_len(8*M+32,real=True)
    ns=2j*np.arange(M+1,dtype=np.longdouble)
    uh=poly[:,0].astype(np.clongdouble);vh=poly[:,1].astype(np.clongdouble)
    U,V,Ur,Vr=[irfft(x,n=N,norm='forward') for x in (uh,vh,uh*ns,vh*ns)]
    Fh=F.astype(np.clongdouble);f=irfft(Fh,n=N,norm='forward')
    radial=core.gaussian_jets(t,h,c,14).astype(np.longdouble)
    low=lambda a,b:conv(a,b,d)
    u2=low(U,U);v2=low(V,V)
    side_u=np.array(low(radial[2],U))+np.array(low(radial[2],low(U,u2)))+np.array(low(radial[3],low(U,v2)))
    side_v=-np.array(low(radial[2],V))+np.array(low(radial[2],low(V,u2)))+np.array(low(radial[3],low(V,v2)))
    flux_u=np.array(low(radial[0],low(U,Ur)))+np.array(low(radial[1],low(V,Vr)))
    flux_v=np.array(low(radial[0],low(U,Vr)))-np.array(low(radial[0],low(V,Ur)))
    lowj=np.zeros((2,3),dtype=np.longdouble)
    for k in range(d):
        eu=f*((k+1)*U[k+1]/h+side_u[k])-flux_u[k]
        ev=f*((k+1)*V[k+1]/h+side_v[k])-flux_v[k]
        for j,x in enumerate([eu,ev]):lowj[j]+=wa(rfft(x,norm='forward'))
    us=[wa(a,3) for a in uh];vs=[wa(a,3) for a in vh]
    u=[a[:3] for a in us];v=[a[:3] for a in vs]
    ur=[a[1:] for a in us];vr=[a[1:] for a in vs]
    Fjet=wa(Fh);R=abs(radial)
    times=lambda a,b:conv(a,b,jet=True)
    def future(factors,r):
        a=factors[0]
        for b in factors[1:]:a=times(a,b)
        return sum(conv(a,r)[d:],np.zeros(3))
    hu=future([u,ur],R[0])+future([v,vr],R[1])+future([[Fjet],u],R[2])+future([[Fjet],u,u,u],R[2])+future([[Fjet],u,v,v],R[3])
    hv=future([u,vr],R[0])+future([v,ur],R[0])+future([[Fjet],v],R[2])+future([[Fjet],v,u,u],R[2])+future([[Fjet],v,v,v],R[3])
    return lowj.astype(float).tolist(),np.array([hu,hv],float).tolist()

if __name__=='__main__':
    M,J=map(int,sys.argv[1:3]);d=8;c=core.CDEFAULT
    rho,F=core.waist(M);N=next_fast_len(4*(M+8),real=True);f=irfft(F,n=N,norm='forward')
    s=np.stack([np.zeros_like(rho),-rho]).astype(complex)
    step=np.pi/(2*J)
    for i in range(J//2+1):
        p=core.construct(s,f,i*step,step,d,c,M)
        if i in [J//8,J//4,J//2]:
            lo,hi=audit(p,F,i*step,step,c)
            print(json.dumps(dict(modes=M,steps=J,index=i,projected_residual_weighted=lo,later_time_weighted=hi)),flush=True)
        s=p.sum(axis=0)
