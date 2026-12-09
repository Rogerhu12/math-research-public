"""Compress the old positive disk chart by similarity, keeping a true open identity collar before applying the arclength clock."""
import numpy as np
from numpy.polynomial import Chebyshev

INNER=1-2.**-28

def base_chart(r,u,base,q0,regions):
    xy=np.stack((np.cos(u),np.sin(u)),axis=1);tt=np.column_stack((-xy[:,1],xy[:,0]))
    point=r[:,None]*xy;D=np.stack((xy,tt),axis=1);q=point.copy();t=1-r*r
    labels=[z for z in base.labels if z[0]!=1]
    if len(q0)!=len(labels)+3*len(regions):raise ArithmeticError("incorrect original finite registration parameters")
    for (ax,m,band,norm),am in zip(labels,q0):
        if not am:continue
        z=2*r*r-1;c=Chebyshev.basis(band);v=c(z);vp=c.deriv()(z)
        rm=r**m;f=t**3*rm*v
        fp=-6*r*t*t*rm*v+t**3*(m*r**(m-1)*v+4*r*rm*vp)
        a,b=(np.cos(m*u),-m*np.sin(m*u)) if ax==0 else (np.sin(m*u),m*np.cos(m*u))
        idx=0 if ax==0 else 1;am=am/norm
        q[:,idx]+=am*f*a;D[:,0,idx]+=am*fp*a;D[:,1,idx]+=am*f*b/r
    for j,(p,C,h) in enumerate(regions):
        z0=p/np.linalg.norm(p);z1=np.array([-z0[1],z0[0]])
        mats=np.stack((np.outer(z0,z0),np.outer(z1,z1),(np.outer(z0,z1)+np.outer(z1,z0))/2))
        M0=np.einsum("i,ijk->jk",q0[len(labels)+3*j:len(labels)+3*j+3],mats)
        for a,b in ((1,1),(-1,1),(1,-1),(-1,-1)):
            sign=np.array([a,b]);Y=point-sign*p
            y=Y@(sign[:,None]*C*sign[None,:]);g=1-np.einsum("ni,ni->n",y,Y)
            take=g>0
            if not np.any(take):continue
            M=sign[:,None]*M0*sign[None,:]*.25;V=Y[take]@M.T
            b5=g[take]**5;db=-10*g[take]**4
            q[take]+=b5[:,None]*V
            for k,dv in enumerate((xy,tt)):
                val=np.einsum("ij,ij->i",y[take],dv[take])
                D[take,k]+=b5[:,None]*(dv[take]@M.T)+(db*val)[:,None]*V
    return q,D

def evaluate(r,u,w,reg,q0,q1,q,shear,inner=INNER):
    ur=np.column_stack((np.cos(u),np.sin(u)));ut=np.column_stack((-ur[:,1],ur[:,0]))
    result=r[:,None]*ur;D=np.stack((ur,ut),axis=1)
    take=np.flatnonzero(r<inner)
    for k in range(0,len(take),550):
        ii=take[k:k+550];x,t=base_chart(r[ii]/inner,u[ii],w.base,q0,reg)
        y,d1=shear.maps(x,q1);z,d2=shear.maps(y,q)
        result[ii]=inner*z;D[ii]=t@d1@d2
    return result,D
