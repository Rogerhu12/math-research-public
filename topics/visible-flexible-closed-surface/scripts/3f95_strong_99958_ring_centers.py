"""Determine how much of each actual ring strain can be removed by changing its constant metric."""
import numpy as np


def ring_limits(a,b,c,determinant,d):
    aa=np.exp(-d[:,None])*a
    cc=np.exp(d[:,None])*c
    plus=(aa+cc)/2+np.hypot((aa-cc)/2,b)
    U=plus.max(axis=1)
    L=(determinant/plus).min(axis=1)
    return U,L


def measure(D,q):
    # The legacy canonical full circle is a tensor product; the other observer
    # grids have separate hotspot roles and do not define new degrees of freedom.
    T=np.unique(D.t[:D.bounds[1]])
    n=int(D.bounds[1])//len(T)
    if n*len(T)!=D.bounds[1] or not np.all(D.t[:D.bounds[1]].reshape(len(T),n)==T[:,None]):
        raise ArithmeticError("The complete canonical rings are not a tensor grid")
    Q=q[:D.bounds[1]].reshape(len(T),n,3)
    output=[]
    for i in range(0,len(T),24):
        R=Q[i:i+24]
        a=1.+R[:,:,0]
        b=R[:,:,1]
        c=1.+R[:,:,2]
        det=a*c-b*b
        if np.any(a<=0) or np.any(det<=0):
            raise ArithmeticError("The observed actual metric is not positive")
        d0=np.zeros(len(R))
        U0,L0=ring_limits(a,b,c,det,d0)
        K=U0/L0
        ratio=np.log(a/c)
        left=.5*(ratio.max(axis=1)-np.log(K))-4e-14
        right=.5*(ratio.min(axis=1)+np.log(K))+4e-14
        if np.any(left>right):
            raise ArithmeticError("Could not bracket the optimal anisotropy")
        for _ in range(33):
            d1=(2*left+right)/3
            d2=(left+2*right)/3
            u1,l1=ring_limits(a,b,c,det,d1)
            u2,l2=ring_limits(a,b,c,det,d2)
            increasing=u1*l2<=u2*l1
            left=np.where(increasing,left,d1)
            right=np.where(increasing,d2,right)
        d=(left+right)/2
        U,L=ring_limits(a,b,c,det,d)
        A=(U+L)/2
        eps=(U-L)/(U+L)
        old=np.max(abs((R[:,:,0]+R[:,:,2])/2)+np.hypot((R[:,:,0]-R[:,:,2])/2,b),axis=1)
        for j in range(len(R)):
            output.append(dict(t=float(T[i+j]),actual_old=float(old[j]),free_ring=float(eps[j]),
                               relative_e=float(A[j]*np.exp(d[j])),relative_g=float(A[j]*np.exp(-d[j])),
                               anisotropy_bracket=float(right[j]-left[j])))
    current=max(v["actual_old"] for v in output)
    best=max(v["free_ring"] for v in output)
    return dict(actual_rings=len(T),actual_angles=n,current_target_peak=current,
                optimized_ring_peak=best,largest_center_change=max(max(abs(v["relative_e"]-1),abs(v["relative_g"]-1)) for v in output),
                strongest_old=sorted(output,key=lambda x:-x["actual_old"])[:5],
                strongest_new=sorted(output,key=lambda x:-x["free_ring"])[:5],
                claim="sampled independent ringwise optimum over variable diagonal targets; the actual solver keeps the original g")
