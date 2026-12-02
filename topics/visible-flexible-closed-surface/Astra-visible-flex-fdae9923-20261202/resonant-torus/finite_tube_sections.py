"""Meridian rectangle and sign test along every fixed physical longitude."""
import sys
import numpy as np
from finite_tube_interval import audit

def section(sign,r,z,sr,sz,eta):
    hcells=r.a.shape[0]
    # The central strips of the two cylinders continue these end-ring
    # sections vertically down to the reflection plane z=0.
    def extend(a,left,right):
        return np.r_[left,a,right]
    rlow=extend(r.a.min(1),r.a[0].min(),r.a[-1].min())
    rhigh=extend(r.b.max(1),r.b[0].max(),r.b[-1].max())
    zlow=extend(z.a.min(1),0,0)
    zhigh=extend(z.b.max(1),z.b[0].max(),z.b[-1].max())
    slopes=[extend(sr.a.min(1)>0,False,False),
            extend(sr.b.max(1)<0,False,False),
            extend(sz.a.min(1)>0,True,False),
            extend(sz.b.max(1)<0,False,True)]
    n=hcells+2
    # If the same projected coordinate is strictly monotone in each
    # intervening cell then distinct parameters cannot coincide. Otherwise
    # prove disjointness of the two bounding projected rectangles.
    end=np.full(n,-1)
    for slope in slopes:
        lim=n-1
        for i in range(n-1,-1,-1):
            if not slope[i]:lim=i-1
            end[i]=max(end[i],lim)
    failed=[]
    for i in range(n):
        idx=np.arange(max(i,end[i]+1),n)
        overlap=((rlow[i]<=rhigh[idx])&(rlow[idx]<=rhigh[i])&
                 (zlow[i]<=zhigh[idx])&(zlow[idx]<=zhigh[i]))
        if overlap.any():failed.append((i,idx[overlap][0],idx[overlap][-1]))
    print(sign,'paired rectangle failures',len(failed),failed[:5],failed[-5:],flush=True)
    assert not failed
if __name__=='__main__':
    audit(int(sys.argv[1]),int(sys.argv[2]),section)
