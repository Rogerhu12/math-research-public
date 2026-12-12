"""Test both rigid-motion components directly on the actual Hu cap and its fixed antipodal waist."""
import numpy as np
from scipy.optimize import minimize


def coefficients(x,y,sign):
    x=x.copy();x[:,2]*=sign
    d=x-y;s=x+y
    A=np.einsum('pi,pi->p',d,d)
    B=2*np.cross(s,d)
    H=np.einsum('pi,pj->pij',d,d)-np.einsum('pi,pj->pij',s,s)
    H+=np.einsum('pi,pi->p',s,s)[:,None,None]*np.eye(3)
    return A,B,H


def at(p,abc):
    a,b,h=abc
    hp=np.einsum('pij,j->pi',h,p)
    den=1+p@p;q=(a+b@p+hp@p)/den
    dq=(b+2*hp-2*q[:,None]*p)/den
    return q,dq


def select_bank(abc,reach):
    n=len(abc[0]);active=set(range(n-64,n))
    directions=np.vstack((np.eye(3),-np.eye(3),np.array([[a,b,c] for a in (-1,1) for b in (-1,1) for c in (-1,1)])/np.sqrt(3.)))
    for p in np.vstack((np.zeros((1,3)),.6*reach*directions,reach*directions)):
        q,_=at(p,abc);active.update(np.argpartition(q,-6)[-6:].tolist())
    return sorted(active)


def sub(abc,ids):
    return tuple(x[ids] for x in abc)


def solve_pose(abc,ids,radius):
    p=np.zeros(3);best=np.inf;winner=None
    for step in range(12):
        bank=sub(abc,ids)
        def fun(x):return x[3]-at(x[:3],bank)[0]
        def jac(x):return np.c_[-at(x[:3],bank)[1],np.ones(len(ids))]
        ep=max(at(p,bank)[0])+1e-8
        opt=minimize(lambda x:x[3],np.r_[p,ep],jac=lambda x:np.array([0.,0.,0.,1.]),
                     bounds=[(-radius,radius)]*3+[(0.,None)],
                     constraints=[dict(type='ineq',fun=fun,jac=jac)],method='SLSQP',
                     options=dict(ftol=2e-12,maxiter=140))
        p=opt.x[:3]
        q,_=at(p,abc);high=float(q.max())
        if high<best:best=high;winner=p.copy()
        new=sorted(set(ids).union(np.argpartition(q,-9)[-9:].tolist()))
        if new==ids or high<=opt.x[3]+2e-10:break
        ids=new
    return winner,float(np.sqrt(best)),ids


def decision(abc,ids,threshold,aradius,budget=32000):
    # 32 certified equatorial azimuths suffice. The nearest one to a perpendicular
    # of the rotation axis loses at most cos(pi/32), also for the improper branch.
    a=aradius*np.cos(np.pi/32)
    r=threshold/np.sqrt(4*a*a-threshold**2)
    A,B,H=sub(abc,ids);level=threshold**2
    A=A-level;H=H-level*np.eye(3)
    lam=np.maximum(0.,-np.linalg.eigvalsh(H)[:,0])
    stack=[(np.zeros(3),np.full(3,r))];removed=0;seen=0;margin=np.inf;small=False
    while stack and seen<budget:
        c,h=stack.pop();seen+=1
        if np.maximum(0.,abs(c)-h)@np.maximum(0.,abs(c)-h)>r*r+2e-14:continue
        hc=np.einsum('pij,j->pi',H,c);center=A+B@c+hc@c
        lower=center-np.abs(B+2*hc)@h-lam*(h@h)
        m=float(np.max(lower))
        if m>1e-11:
            removed+=1;margin=min(margin,m);continue
        if np.max(center)<=0. and c@c<=r*r:
            full,_=at(c,abc)
            if float(max(full))<level-1e-11:
                return dict(result='pose meets sampled marks',pose=c.tolist(),maximum=float(np.sqrt(max(full))),visited=seen)
        if h.max()<1.5e-7:
            small=True;break
        # Split the longest remaining axis. Bounding affine-quadratic signs on each
        # retained box tests a single common pose for all actual material points.
        k=int(np.argmax(h));hh=h.copy();hh[k]*=.5;e=np.zeros(3);e[k]=hh[k]
        stack.extend(((c+e,hh),(c-e,hh)))
    outcome='all boxes excluded on supplied coordinates' if not stack and not small else 'undecided'
    return dict(result=outcome,visited=seen,excluded=removed,remaining=len(stack)+int(small),smallest_positive_margin=None if not np.isfinite(margin) else margin)


def evaluate(x,y,sign,threshold=.810777,aradius=1.35):
    abc=coefficients(x,y,sign)
    radius=threshold/np.sqrt(4*(aradius*np.cos(np.pi/32))**2-threshold**2)
    ids=select_bank(abc,radius)
    p,upper,ids=solve_pose(abc,ids,1.2*radius)
    data=dict(sign=sign,threshold=threshold,grid_pose=p.tolist(),grid_upper=upper,active=ids)
    check=np.array([.13,-.08,.055]);r2=check@check
    X=x.copy();X[:,2]*=sign
    rx=X+2*(np.cross(check,X)+np.cross(check,np.cross(check,X)))/(1+r2)
    q=at(check,abc)[0]
    err=np.max(abs(q-np.sum((rx-y)**2,axis=1)))
    if err>2e-12:raise ArithmeticError(('Rodrigues signed mark gate',err))
    data['direct_rotation_error']=float(err)
    if upper<threshold-1e-10:
        data['decision']=dict(result='pose meets sampled marks',pose=p.tolist(),maximum=upper)
    else:data['decision']=decision(abc,ids,threshold,aradius)
    data['near_optimum']=decision(abc,ids,min(threshold,upper)-.002,aradius,12000)
    return data
