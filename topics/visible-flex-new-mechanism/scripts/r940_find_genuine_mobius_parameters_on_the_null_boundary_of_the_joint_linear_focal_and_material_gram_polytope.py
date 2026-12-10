"""Finite true signed-chord and tensor constraints for spatial Möbius images of one physical torus."""
import numpy as np
from scipy.optimize import linprog,minimize_scalar,brentq

def value(y):
    return y[4]-y[1:4]@y[1:4]/y[0]

def gradient(y):
    v=y[1:4]/y[0]
    return np.r_[v@v,-2*v,1.]

def lift(origin,b,scale):
    theta=np.r_[1.,b,b@b]/scale
    return np.r_[theta[0]-2*origin@theta[1:4]+theta[4]*(origin@origin),theta[1:4]-theta[4]*origin,theta[4]]

def decode(origin,theta):
    beta=theta[1:4]+theta[4]*origin
    a=theta[0]+2*theta[1:4]@origin+theta[4]*(origin@origin)
    if a<=0:raise ArithmeticError('this world representation places its pole at the chosen old origin')
    return beta/a,1/a

def rows(st,eps,geometry,base_b,radius=.06):
    origin=st.mx[0].copy();x=st.mx-origin;z=st.x-origin
    M=np.column_stack((np.ones(len(x)),-2*x,np.sum(x*x,axis=1)))
    X=np.column_stack((np.ones(len(z)),-2*z,np.sum(z*z,axis=1)))
    nu=np.column_stack((np.zeros(len(z)),-2*st.N,2*np.sum(z*st.N,axis=1)))
    # Positive w means the extremizers over raw q do not change when b does.
    A=[M,-M];rhs=[np.sqrt(st.eigs[:,0]/(1-eps)),-np.sqrt(st.eigs[:,1]/(1+eps))]
    for j,sign in enumerate(st.sign):
        A.append(sign*st.r*(st.curv[:,j,None]*X+nu));rhs.append(np.full(len(z),geometry))
    linear=np.r_[1.,2*origin,origin@origin]
    for d in range(3):
        b=np.zeros(5);b[1+d]=1;b[4]=origin[d]
        A.extend([(b-(base_b[d]+radius)*linear)[None],(-b+(base_b[d]-radius)*linear)[None]])
        rhs.extend([[0.],[0.]])
    A.append(-linear[None]);rhs.append([-.12])
    return np.vstack(A),np.concatenate(rhs),origin

def root_feasible(A,rhs,seed,margin=3e-8):
    # The linear constraints are always checked over the complete supplied bank.
    # Failing to find the smaller determinant is not an infeasibility certificate.
    bounds=[(max(1e-5,.36*seed[0]),2.2*seed[0])]+[(-3.,3.)]*3+[(0.,3.)]
    hot=set(np.argsort(-(A@seed-rhs))[:65].tolist());hot.update(range(len(A)-7,len(A)))
    def extremum(c):
        for it in range(30):
            ids=np.array(sorted(hot))
            res=linprog(c,A_ub=A[ids],b_ub=rhs[ids],bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1e-9})
            if not res.success:return None
            err=A@res.x-rhs
            if err.max()<margin:return res.x
            q=np.flatnonzero(err>margin/2)
            for i in q[np.argsort(-err[q])[:30]]:hot.add(int(i))
        return None
    z=extremum(np.zeros(5))
    if z is None:return None,dict(reason='no finite feasible point found',exchange=len(hot))
    low=z.copy();high=z.copy()
    for cycle in range(9):
        if value(low)<=0<=value(high):break
        if value(high)<0:
            q=extremum(-gradient(high))
            if q is None:break
            f=lambda t:-value((1-t)*high+t*q)
            r=minimize_scalar(f,bounds=(0.,1.),method='bounded',options={'xatol':1e-13})
            candidates=[high,q,(1-r.x)*high+r.x*q]
            high=max(candidates,key=value)
        if value(low)>0:
            q=extremum(gradient(low))
            if q is None:break
            if value(q)<value(low)-1e-10:low=q
            else:
                c=np.zeros(5);c[1+cycle%3]=1 if cycle//3%2 else -1
                v=extremum(c)
                if v is not None:
                    q=extremum(gradient(v))
                    low=min([x for x in (low,q,v) if x is not None],key=value)
    lo=value(low);hi=value(high);meta=dict(low=lo,high=hi,exchange=len(hot),finite_rows=len(rhs))
    if lo>0 or hi<0:return None,meta
    if lo==0:u=low
    elif hi==0:u=high
    else:
        t=brentq(lambda t:value((1-t)*low+t*high),0,1,xtol=1e-14)
        u=(1-t)*low+t*high
    v=float(np.max(A@u-rhs));meta.update(null_residual=float(abs(value(u))),constraint_residual=v)
    if v>2*margin or abs(value(u))>2e-11:raise ArithmeticError('finite conformal reconstruction')
    return u,meta

def candidate(st,b,eps,geom,radius=.06):
    w=1-2*st.ax@b+(b@b)*st.ax2;s=np.sqrt(st.area/(st.ad/w**2).mean())
    A,rhs,p=rows(st,eps,geom,b,radius);seed=lift(p,b,s)
    y,info=root_feasible(A,rhs,seed)
    if y is None:return None,info
    bp,raws=decode(p,y);wp=1-2*st.ax@bp+(bp@bp)*st.ax2
    if wp.min()<=0:raise ArithmeticError('surface pole in sampled grid')
    actual=np.sqrt(st.area/(st.ad/wp**2).mean());yy=lift(p,bp,actual)
    info['normalized_inequality_excess']=float((A@yy-rhs).max())
    info['requested_scale']=float(raws);info['normalized_scale']=float(actual)
    info['b']=bp.tolist()
    return bp,info
