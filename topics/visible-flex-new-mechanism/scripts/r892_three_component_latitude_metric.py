"""Whole-latitude three-component fitting, full material error and signed clock cones."""
import numpy as np
from scipy.optimize import linprog

def gram(six):
    a=six[:,1];b=six[:,2]
    return np.stack((np.sum(a*a,axis=-1),np.sum(a*b,axis=-1),
                     np.sum(b*b,axis=-1)),axis=-1)

def average(section,weights):
    weights=np.asarray(weights,dtype=float)
    if weights.ndim!=1 or len(weights)!=section.shape[1] or np.any(weights<=0):
        raise ValueError("positive angular donor weights")
    weights=weights/weights.sum()
    m=np.einsum("j,ijg->ig",weights,section)
    if not np.isfinite(m).all() or np.any(m[:,0]<=0) or np.any(m[:,0]*m[:,2]<=m[:,1]**2):
        raise ValueError("singular mean tensor of the inherited immersion")
    return m

def relative(G,M):
    """Three independent entries of C^{-1} G C^{-T}-I with CC^T=M."""
    a,b,c=M.T
    p=c-b*b/a
    if np.any(a<=0) or np.any(p<=0):raise ValueError("nonpositive material tensor")
    t=(b/a)[:,None]
    A,B,D=np.moveaxis(G,-1,0)
    return np.stack((A/a[:,None]-1,(B-t*A)/np.sqrt(a*p)[:,None],
                     (D-2*t*B+t*t*A)/p[:,None]-1),axis=-1)

def score(G,M):
    R=relative(G,M)
    A,B,C=np.moveaxis(R,-1,0)
    spec=abs((A+C)/2)+np.hypot((A-C)/2,B)
    peak=tuple(np.unravel_index(np.argmax(spec),spec.shape))
    return dict(rows=R,eta=float(spec[peak]),rms=float(np.sqrt(np.mean(R**2))),
                peak=[int(i) for i in peak],peak_three=R[peak],mean_tensor=M)

def recover_metric(G,q,weight):
    """Linearized moving or frozen target. q and weight are separate Gram variations."""
    R=relative(G,q)
    dG,dM=weight
    C=np.linalg.cholesky(matrix(q));E=np.linalg.inv(C)
    J=E@matrix(dM)@E.transpose(0,2,1)
    K=np.tril(J);K[:,0,0]*=.5;K[:,1,1]*=.5
    L=matrix(R)+np.eye(2)
    Z=E[:,None]@matrix(dG)@E.transpose(0,2,1)[:,None]-K[:,None]@L-L@K.transpose(0,2,1)[:,None]
    return entries(Z)

def matrix(g):
    a,b,c=np.moveaxis(np.asarray(g),-1,0)
    return np.stack((np.stack((a,b),axis=-1),np.stack((b,c),axis=-1)),axis=-2)

def entries(g):
    return np.stack((g[...,0,0],g[...,0,1],g[...,1,1]),axis=-1)

def finite_optimum(g,maxiter=40,tolerance=1e-11):
    """Actual finite-angle SDP by separating eigenvector cuts. Raw floating gaps are retained."""
    G=matrix(g)
    lam=np.linalg.eigvalsh(G)
    if np.min(lam)<=0:raise ValueError("singular physical gradient")
    # Normalize by the full-ring mean to handle disparate radial and circular units.
    C=np.linalg.cholesky(G.mean(axis=0));E=np.linalg.inv(C)
    V=E@G@E.T;c=entries(V)
    A=[];b=[]
    def cut(idx,v,upper):
        x,y=v
        direction=np.array([x*x,2*x*y,y*y])
        val=c[idx]@direction
        if upper:
            A.append(np.r_[direction,-val]);b.append(0.)
        else:
            A.append(np.r_[-direction,0.]);b.append(-val)
    for i in range(len(g)):
        for v in [(1.,0.),(0.,1.),(1.,1.),(1.,-1.)]:
            cut(i,v,False);cut(i,v,True)
    for it in range(maxiter):
        result=linprog([0.,0.,0.,1.],A_ub=A,b_ub=b,bounds=[(None,None)]*3+[(1.,None)],
                       method="highs",options={"dual_feasibility_tolerance":1e-9,
                                               "primal_feasibility_tolerance":1e-9})
        if not result.success:raise ArithmeticError(result.message)
        K=result.x[-1];X=matrix(result.x[:3])
        d0,e0=np.linalg.eigh(X-V);d1,e1=np.linalg.eigh(K*V-X)
        worst=min(d0[:,0].min(),d1[:,0].min())
        if worst>=-tolerance:break
        for i in np.flatnonzero(d0[:,0]<-tolerance):cut(i,e0[i,:,0],False)
        for i in np.flatnonzero(d1[:,0]<-tolerance):cut(i,e1[i,:,0],True)
    # Shift the lower constraint then inflate the upper using the actual normalized min eigenvalue.
    shift=max(0.,-float(d0[:,0].min()))
    kk=K+(shift+max(0.,-float(d1[:,0].min())))/np.linalg.eigvalsh(V).min()
    feasible=C@(X+shift*np.eye(2))@C.T
    M=entries((1.+kk)/(2.*kk)*feasible)
    exact_read=score(g[None,:,:],M[None,:])
    return dict(matrix=M,lp_kappa=float(K),adjusted_kappa=float(kk),
                finite_eta=exact_read["eta"],iterations=it+1,cuts=len(A),
                min_primal=float(worst),roundoff_certified=False)

def frozen_clock_band(g,d,w,eta):
    """Pointwise in (u,s) for the given twist speed, including equality cases."""
    if not 0<eta<1 or d<=0:raise ValueError("invalid relative band")
    a,b,c=np.moveaxis(np.asarray(g),-1,0)
    p=a-b*b/c;h=1+eta;l=1-eta
    if np.any(c<=0) or np.any(p<=0):raise ValueError("singular immersion")
    L=h*d-c;U=c-l*d;offset=w-b/c
    if np.any(L<0) or np.any(U<0) or np.any(((L==0)|(U==0))&(offset!=0)):
        return dict(feasible=False)
    lower=p/h+np.divide(d*c*offset**2,L,out=np.zeros_like(p),where=L>0)
    upper=p/l-np.divide(d*c*offset**2,U,out=np.zeros_like(p),where=U>0)
    lo=float(lower.max());hi=float(upper.min())
    return dict(feasible=hi>=lo,minimum_speed_squared=lo,maximum_speed_squared=hi,
                lower_angle=int(np.argmax(lower)),upper_angle=int(np.argmin(upper)))
