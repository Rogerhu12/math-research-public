"""Exact quadratic-in-step tangent Grams on a fixed trial registration.
The finite matrix bank is evaluated in double precision. The scalar interval
lower estimate follows directly from Weyl's inequality and the quadratic.
"""
import heapq
import numpy as np

def eigen(A):
    c=(A[...,0,0]+A[...,1,1])*.5
    radius=np.hypot((A[...,0,0]-A[...,1,1])*.5,A[...,0,1])
    return c-radius,c+radius

def maximum_log(l,u):
    if np.any(l<=0):return np.inf
    return float(max(np.log(u.max()),-np.log(l.min())))

def minimum_on_sampled_ray(M0,M1,M2,tolerance=1.5e-5,max_eval=60):
    """Return a true trial scale plus the unresolved sampled envelope gap."""
    z=M0.reshape(-1,2,2);d=M1.reshape(-1,2,2);q=M2.reshape(-1,2,2)
    nq=np.linalg.norm(q,axis=(1,2));best=np.inf;at=1.;count=0
    def value(m):
        nonlocal best,at,count
        count+=1
        lo,hi=eigen(z+m*(d+m*q))
        f=maximum_log(lo,hi)
        if f<best:best,at=f,float(m)
        return lo,hi
    for m in (0.,1.):value(m)
    heap=[]
    def add(a,b):
        m=(a+b)/2;r=(b-a)/2
        lo,hi=value(m)
        width=r*(np.linalg.norm(d+2*m*q,axis=(1,2))+r*nq)
        # The max over these pointwise lower bounds is a lower bound for
        # the best max-spectrum anywhere in this entire coefficient interval.
        vmax=max(float((hi-width).max()),np.finfo(float).tiny)
        vmin=max(float((lo+width).min()),np.finfo(float).tiny)
        lb=max(0.,np.log(vmax),-np.log(vmin))
        heapq.heappush(heap,(float(lb),float(a),float(b)))
    add(0.,1.)
    while best-heap[0][0]>tolerance and count+2<=max_eval:
        _,a,b=heapq.heappop(heap);m=(a+b)/2
        add(a,m);add(m,b)
    return at,best,dict(evaluations=count,numeric_envelope_gap=float(max(0.,best-heap[0][0])),
                        surviving_intervals=len(heap),target_tolerance=tolerance)

def assemble(layout,move,common,shape,coefficient,direction,material,ambient):
    H=np.eye(2)+material.symmetric(layout.bs.field(common)[0])
    norm=np.linalg.inv(np.linalg.cholesky(H))@layout.inverse
    zero=[];one=[];two=[]
    for h in layout.hs:
        v,D=layout.bs.field(material.at(move,h));Z=shape.scene.six(h,layout.x+v)
        _,grad,*_=ambient.phys(Z[:,0],shape.centers(float(h)),shape.widths)
        T=(np.eye(2)+D)@Z[:,1:3]
        dphi=np.einsum('pid,pbd->pib',T,grad)
        U=norm@(T+dphi@material.at(coefficient,h))
        V=norm@(dphi@material.at(direction,h))
        a=U@V.swapaxes(1,2)
        zero.append(U@U.swapaxes(1,2));one.append(a+a.swapaxes(1,2));two.append(V@V.swapaxes(1,2))
    return tuple(np.asarray(v) for v in (zero,one,two))
