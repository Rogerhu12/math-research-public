"""Freeze certified position and normal balls at each material-radius slab and polar cell center."""
import sys,math,json
from pathlib import Path
import numpy as np
from flint import arb
import original as b
S=10000000
def integer(x):
    k=int(round(float(x.mid())*S))
    assert abs(x-k/arb(S))<1/arb(S)
    return k
def high(x):
    k=math.ceil(float(x.upper())*S)+1
    assert arb(k)/S>=x
    return k
def main(slab,out):
    steps=b.grid(b.rat('1.25'));N=len(steps);nphi=384;ids=np.arange(slab,nphi,8)
    assert N==2322
    val=np.empty((len(ids),N,6),np.int32);err=np.empty((len(ids),N,2),np.int32)
    pr=np.array([high(right) for left,right,v in steps],np.int32)
    for t,idx in enumerate(ids):
        th=(arb(int(idx))+arb(1)/2)*b.pi/(2*nphi)
        si=(2*th).sin();co=(2*th).cos()
        q=(b.zero,b.zero,b.zero,b.one);X=[b.zero,b.zero,b.zero];rot=b.zero;dx=b.zero
        for j,(left,right,ds) in enumerate(steps):
            dp=right-left;A,J,K,V=ds
            am,jm,km,vm=[v.mid() for v in ds]
            gx=am*si;gy=km*co-jm;ed=abs(A-am)+abs(J-jm)+abs(K-km);ang=b.norm(gx,gy)
            et,N0=b.frame(q);v=dp*V.upper()
            val[t,j]=[integer(k) for k in [*X,*N0]]
            err[t,j]=[high(dx+v+arb(2)/S),high(rot+b.B*v+arb(2)/S)]
            z1=dp*gx/4;z2=dp*gy/4;rr=z1*z1+z2*z2
            inc=(2*z1/(1+rr),2*z2/(1+rr),b.zero,(1-rr)/(1+rr))
            dx+=dp*(abs(V-vm)+V.upper()*(rot+dp*(ang+ed))).upper()
            rot+=(dp*ed+(dp*ang)**3/48).upper();X=[x+dp*vm*y for x,y in zip(X,et)]
            q=b.qmul(q,inc)
    out.mkdir(exist_ok=True,parents=True)
    # Strict angular error is charged separately at query time. The first shorter cut was reached
    # by 2301 old blocks; the common grid ends its corresponding last block weakly later.
    if slab==0:
        short=b.grid(b.rat(b.cases[0][0]))
        assert len(short)==2301 and steps[len(short)-1][1].lower()>=short[-1][1].lower()
    np.savez_compressed(out/'source.npz',scaled_local_xyz_n=val,scaled_radius_errors=err,price_radius=pr,
                        polar_index=ids,angular_quadrant_count=nphi,support_scale=S,cut_count=np.array([2301,2322]))
    print('FROZEN_DIRECTED_POSITIVE_EXIT_SOURCE',slab,N,len(ids),err.max(axis=(0,1)),flush=True)
if __name__=='__main__':main(int(sys.argv[1]),Path(sys.argv[2]))
