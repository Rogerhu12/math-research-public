"""Actual rotational curvature of a direct radius profile and its linear safeguards."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import c9e73f4a_first_gram as fg


def values(ch,v,c):
    """Physical R, R', R'', A, A' and all coefficient derivatives."""
    B,D,S=[fg.meridian(ch.R,v,j) for j in range(3)]
    w,wd,wdd=fg.cut(v,ch.hard,ch.transition)
    a,ad,add=fg.cut(v,ch.flat,.91)
    lin=ch.rho+ch.L*(1-v);r0=ch.fixed_radius
    lift=a*r0+(1-a)*lin
    d=ad*(r0-lin)-(1-a)*ch.L
    dd=add*(r0-lin)+2*ad*ch.L
    Z=(1-w[:,None])*B;P=(1-w[:,None])*D-wd[:,None]*B
    H=(1-w[:,None])*S-2*wd[:,None]*D-wdd[:,None]*B
    off=ch.nv+ch.nq;u=c[off:off+ch.nr];b=c[-ch.nr:]
    R=w*r0+(1-w)*lift+Z@u
    Rp=wd*(r0-lift)+(1-w)*d+P@u
    Rpp=wdd*(r0-lift)-2*wd*d+(1-w)*dd+H@u
    A=ch.L+Z@b;Ap=P@b
    return R,Rp,Rpp,A,Ap,Z,P,H


def stations(ch,n):
    v=np.unique(np.r_[0.,1.,ch.R.t,ch.hard,ch.transition,.91])
    return np.unique(np.r_[v,*[v[:-1]+(j+.5)*np.diff(v)/n for j in range(n)]])


def curvature(ch,v,c):
    out=np.empty(len(v))
    for j in range(0,len(v),192):
        q=slice(j,j+192);r,p,h,a,b,*_=values(ch,v[q],c)
        out[q]=((b/a)*p-h)/(a*a*r)
    return out


def walls(ch,v,c,limit):
    r,p,h,a,b,Z,P,H=values(ch,v,c)
    e=h-(b/a)*p
    dR=H-(b/a)[:,None]*P
    dA=-(p/a)[:,None]*P+(p*b/a**2)[:,None]*Z
    matrices=[];rhs=[]
    for sign in (1.,-1.):
        matrices.append(sparse.hstack((sparse.csr_matrix(sign*dR-(limit*a*a)[:,None]*Z),
                                       sparse.csr_matrix(sign*dA-(2*limit*a*r)[:,None]*Z)),format='csr'))
        rhs.append(limit*a*a*r-sign*e)
    return sparse.vstack(matrices,format='csr'),np.concatenate(rhs)


def project(ch,c,goal,limit=13.5):
    # For fixed A this is the exact affine rotational curvature constraint,
    # including both physical radius derivatives and the hard flat collar.
    c=c.copy();off=ch.nv+ch.nq;c[off:off+ch.nr]=0.
    v=stations(ch,9);target=goal(v)
    r,_,_,_,_,Z,*_=values(ch,v,c)
    M,h=walls(ch,v,c,limit);M=M[:,:ch.nr]
    if np.any(target<=0):raise ValueError('nonpositive radial donor')
    D=sparse.hstack((sparse.csr_matrix(Z/target[:,None]),-np.ones((len(v),1))),format='csr')
    E=sparse.hstack((-sparse.csr_matrix(Z/target[:,None]),-np.ones((len(v),1))),format='csr')
    C=sparse.hstack((M,sparse.csr_matrix((len(h),1))),format='csr')
    constraints=sparse.vstack((D,E,C),format='csr');bounds=np.r_[1-r/target,r/target-1,h]
    norm=np.maximum(abs(constraints).max(axis=1).toarray().ravel(),1e-8)
    out=linprog(np.r_[np.zeros(ch.nr),1.],A_ub=constraints.multiply((1/norm)[:,None]),b_ub=bounds/norm,
                bounds=[(-20.,20.)]*ch.nr+[(0,None)],method='highs',
                options={'primal_feasibility_tolerance':2e-9,'dual_feasibility_tolerance':2e-9})
    if not out.success:raise ArithmeticError(out.message)
    c[off:off+ch.nr]=out.x[:-1];test=stations(ch,39);curv=curvature(ch,test,c)
    return c,dict(max_radius_ratio=float(out.x[-1]),curvature=[float(curv.min()),float(curv.max())],
                  range_sites=len(test),limit=limit)
