"""Compress every sampled temporal Gram at a material site to its Loewner extremes and fit a physically embedded equal-area comparison surface."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import eigh

OFF=((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))
E=np.zeros((6,3,3))
for k,(i,j) in enumerate(OFF):E[k,i,j]=E[k,j,i]=1.
PDEN=2**36

def flatten(G):
    return G[...,0,0],G[...,0,1],G[...,1,1]

def eigs(G,H):
    a,b,c=flatten(G);x,y,z=flatten(H);det=x*z-y*y
    prod=(a*c-b*b)/det;tr=(z*a+x*c-2*y*b)/det
    hi=.5*(tr+np.sqrt(np.maximum(0.,tr*tr-4*prod)))
    return prod/hi,hi

def extrema(G,H):
    l,u=eigs(G,H);return [1-l.min(),u.max()-1]

def target(T,Aref,M):
    Q=T@M@T.swapaxes(-1,-2)
    ta=Aref@M@Aref.swapaxes(-1,-2)
    den=np.sqrt(np.linalg.det(ta)).mean()
    a0=np.linalg.norm(np.cross(Aref[:,0],Aref[:,1]),axis=1).mean()
    return (a0/den)*Q,a0/den

def target_variations(T,A,M):
    H,scale=target(T,A,M);G=A@M@A.swapaxes(-1,-2);d=np.sqrt(np.linalg.det(G))
    inv=np.linalg.inv(G);loads=[]
    for B in E:
        g=A@B@A.swapaxes(-1,-2)
        ds=.5*np.average(np.sum(inv*g,axis=(1,2)),weights=d)
        loads.append(scale*(T@B@T.swapaxes(-1,-2))-ds*H)
    return H,np.stack(loads)

def frame_cut(G,H,dH,side,ncut):
    l,u=eigs(G,H);ratio=l if side<0 else u
    values=side*(ratio-1)
    # Restrict to the most active time for every site, then retain distinct
    # sites. All time/material sites enter the nonlinear acceptance price.
    t=np.argmax(values,axis=0);x=np.arange(len(t));r=values[t,x];idx=np.argsort(-r)[:ncut]
    rhs=[];rows=[]
    for j in idx:
        g=G[t[j],j];vals,V=eigh(g,H[j]);ii=0 if side<0 else 1
        v=V[:,ii]
        rows.append(-side*vals[ii]*np.einsum('i,aij,j->a',v,dH[:,j],v))
        rhs.append(-r[j])
    return np.stack(rows),np.array(rhs)

def exact_spd_ticks(M):
    v=np.rint(M*PDEN).astype(np.int64);v=(v+v.T)//2
    a,b,c,d,e,f=(int(v[i,j]) for i,j in OFF)
    if a<=0 or a*b<=d*d or a*b*c+2*d*e*f-a*f*f-b*e*e-c*d*d<=0:raise ArithmeticError('comparison P is not positive')
    return v

def fit(T,A,G,initial=None,nit=12):
    M=np.eye(3) if initial is None else initial.copy();trace=[]
    for it in range(nit):
        H,dH=target_variations(T,A,M)
        before=max(extrema(G,H))
        rows=[];rhs=[]
        for sign in (-1,1):
            X,y=frame_cut(G,H,dH,sign,110);rows.append(X);rhs.extend(y)
        W=np.vstack(rows);Aub=np.column_stack((W,-np.ones(len(W))))
        trust=.035 if it<4 else .018
        # Trace freedom has zero material effect after true area normalization.
        sol=linprog([0,0,0,0,0,0,1],A_ub=Aub,b_ub=rhs,A_eq=[[1,1,1,0,0,0,0]],b_eq=[0],
                    bounds=[(-trust,trust)]*6+[(0,None)],method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        d=np.tensordot(sol.x[:6],E,axes=1);accepted=None
        for gain in (1.,.5,.25,.125,.0625,.03125):
            trial=M+gain*d
            if np.linalg.eigvalsh(trial)[0]<.55:continue
            trial=exact_spd_ticks(trial)/PDEN;H1,scale=target(T,A,trial)
            val=max(extrema(G,H1))
            if val<before-1e-7:accepted=(gain,val,scale);M=trial;break
        trace.append([float(before),accepted])
        if accepted is None:break
    return M,trace
