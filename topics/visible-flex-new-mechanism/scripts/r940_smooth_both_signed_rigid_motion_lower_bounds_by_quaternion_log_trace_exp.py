"""Branch-independent lower and derivative for each signed weighted rigid-motion fit."""
import numpy as np


def rotation(q):
    w,x,y,z=q
    return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
                     [2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],
                     [2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])


def signed_lower(X,Y,idx,weights,sign,tau,loads=False):
    wt=np.asarray(weights,dtype=float)
    if (wt<0).any() or tau<=0 or sign not in (1,-1):raise ValueError('weights, scale, or sign')
    wt=wt/wt.sum();x=X[idx];y=Y[idx];x=x-wt@x;y=y-wt@y
    M=x.T@(wt[:,None]*y);D=np.diag([float(sign),1.,1.]);I=np.eye(4)
    def f(q):return float(np.sum((rotation(q)@D)*M))
    K=np.diag([f(a) for a in I])
    for i in range(4):
        for j in range(i):K[i,j]=K[j,i]=f((I[i]+I[j])/np.sqrt(2))-(K[i,i]+K[j,j])/2
    eig,V=np.linalg.eigh(K);t=np.exp((eig-eig[-1])/tau);z=t.sum()
    upper=eig[-1]+tau*np.log(z)
    C=wt@((x*x+y*y).sum(axis=1));d2=C-2*upper
    if d2<=0:raise ArithmeticError('smoothed witness has no positive lower bound')
    val=np.sqrt(d2)
    report=dict(quaternion_top_gap=float(eig[-1]-eig[-2]),smoothed_square_cost=float(2*(upper-eig[-1])),
                singular_values=np.linalg.svd(M,compute_uv=False).tolist(),top_weight=float(t[-1]/z))
    if not loads:return val,None,None,report
    R=sum(a*(rotation(v)@D) for a,v in zip(t/z,V.T))
    gx=np.zeros_like(X);gy=np.zeros_like(Y)
    np.add.at(gx,idx,wt[:,None]*(x-y@R.T)/val)
    np.add.at(gy,idx,wt[:,None]*(y-x@R)/val)
    return val,gx,gy,report
