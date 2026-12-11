"""One continuous physical gain across exact signed spectral windows of all registered time stations."""
import numpy as np
from signed_planar_gain_windows import feasible,spectrum


def intersect(a,b):
    out=sorted((max(x,u),min(y,v)) for x,y in a for u,v in b if max(x,u)<=min(y,v))
    result=[]
    for x,y in out:
        if result and x<=result[-1][1]:result[-1]=(result[-1][0],max(y,result[-1][1]))
        else:result.append((x,y))
    return result


def closest(components,x):
    return min((max(a,min(b,x)) for a,b in components),key=lambda q:abs(q-x))


def path(P,ac,times,eps,start,end,lip):
    ranges=[]
    for j in range(len(times)):
        w=feasible(P[j,np.fromiter(sorted(ac[j]),int)],eps)
        if j==0:w=intersect(w,[(start,start)])
        if j==len(times)-1:w=intersect(w,[(end,end)])
        if j and w:
            h=lip*(times[j]-times[j-1]);w=intersect(w,[(x-h,y+h) for x,y in ranges[-1]])
        if not w:return None
        ranges.append(w)
    out=np.empty(len(times));out[-1]=end
    for j in range(len(times)-2,-1,-1):
        h=lip*(times[j+1]-times[j])
        # A tiny enclosure here is only a floating roundoff tolerance; every resulting field is re-priced in full.
        w=intersect(ranges[j],[(out[j+1]-h-2e-13,out[j+1]+h+2e-13)])
        if not w:return None
        out[j]=closest(w,out[j+1])
    return out


def evaluate(P,p,ac=None,count=2):
    e=np.zeros(2);violations=[]
    for j,v in enumerate(p):
        cost=spectrum(P[j],v);e=np.maximum(e,cost.max(0))
        idx=np.unique(np.argpartition(cost,-count,axis=0)[-count:].ravel())
        violations.append((j,idx))
    return e,violations


def solve(P,times,baseline,start,end,lip,max_exchange=18):
    n=len(times);ref=np.full(n,baseline);b,rows=evaluate(P,ref)
    ac=[set(map(int,ii)) for j,ii in rows]
    record=[];small=float('inf');proposal=None;lower=0.
    for k in range(max_exchange):
        hi=1.-1.e-10
        if path(P,ac,times,hi,start,end,lip) is None:break
        lo=0 if k==0 else lower-2.e-8
        for _ in range(22):
            mid=(lo+hi)/2;z=path(P,ac,times,mid,start,end,lip)
            if z is None:lo=mid
            else:hi=mid
        lower=lo
        # Each material and time row is evaluated after the path was selected.
        z=path(P,ac,times,hi+4e-8,start,end,lip)
        if z is None:break
        e,rows=evaluate(P,z);worst=max(e)
        if worst<small:small=worst;proposal=z.copy()
        before=sum(map(len,ac))
        for j,idx in rows:
            if np.max(spectrum(P[j,idx],z[j]))>lower+3e-7:ac[j].update(map(int,idx))
        record.append([before,lower,worst])
        if worst-lower<5e-7 or sum(map(len,ac))==before:break
    return proposal,record
