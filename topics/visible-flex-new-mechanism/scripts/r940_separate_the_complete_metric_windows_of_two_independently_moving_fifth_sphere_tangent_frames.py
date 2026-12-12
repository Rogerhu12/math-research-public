"""Separate the complete frozen directional support of two independently moving metric frames."""
import numpy as np
from scipy.sparse import csr_matrix, vstack


def quadratic(matrix,v):
    return np.einsum('pi,pij,pj->p',v,matrix,v)


def orientation(x,y):
    angle=.5*np.arctan2(y,x)
    return np.stack((np.cos(angle),np.sin(angle)),axis=1)


def extreme(B,C):
    """Primal maximum and a dual upper bound, also near a repeated active eigenvalue."""
    G=B@B.swapaxes(1,2)
    a,b,d=G[:,0,0],G[:,0,1],G[:,1,1]
    c,e,f=C[:,0,0],C[:,0,1],C[:,1,1]
    avg=(a+d)/2;gap=np.hypot((a-d)/2,b)
    low=np.sqrt(np.maximum(0.,avg-gap));high=np.sqrt(np.maximum(0.,avg+gap))
    zero=high==0.
    safe=lambda t:np.maximum(t,np.finfo(float).tiny)
    def top(t):return orientation((a-d)/(2*safe(t))-c+f,b/safe(t)-2*e)
    for j in range(42):
        t=(low+high)/2;dir=top(t);more=quadratic(G,dir)>=t*t
        low=np.where(more,t,low);high=np.where(more,high,t)
    t=(low+high)/2;lead=top(t)
    gdir=orientation(a-d,2*b);perp=gdir[:,::-1]*np.array([-1.,1.])
    # When the top pencil eigenvalue is double, its arbitrary eigenvector
    # need not attain the scalar subgradient zero. Recover both balancing
    # directions in the G eigenbasis and keep the best true one.
    q=np.sqrt(np.clip(np.divide(t*t-avg+gap,2*gap,out=np.ones_like(avg),where=gap>0),0.,1.))
    s=np.sqrt(np.maximum(0.,1.-q*q))
    vv=np.stack((lead,q[:,None]*gdir+s[:,None]*perp,q[:,None]*gdir-s[:,None]*perp))
    cost=np.stack([np.sqrt(np.maximum(0.,quadratic(G,v)))-quadratic(C,v) for v in vv])
    ids=np.arange(len(G));pick=cost.argmax(axis=0);v=vv[pick,ids]
    dual=.5*(t+quadratic(G,lead)/safe(t))-quadratic(C,lead)
    dual[zero]=-quadratic(C,lead)[zero]
    return cost[pick,ids],dual,v,t


def cut_bank(hull,z,reference,weight,targets,target0,time_weight,coeff,eps):
    """Return true affine rows in all physical controls; the first time controls enter every row."""
    moving=time_weight@coeff;initial=coeff[0]
    y=hull.apply(z,weight,targets,moving);y0=hull.apply(reference,weight,target0,initial)
    Ts,Tl=[x[:,1:3] for x in (reference,z)];now0,now=[x[:,1:3] for x in (y0,y)]
    rows=[];values=[];stats=[]
    for first,kappa in ((True,np.sqrt(1.+eps)),(False,1./np.sqrt(1.-eps))):
        short,long,refshort=(now0,now,Ts) if first else (now,now0,Tl)
        L=np.linalg.inv(np.linalg.cholesky(refshort@refshort.swapaxes(1,2)))
        U=L@refshort;A=L@short;B=(L@long)/kappa
        prod=A@U.swapaxes(1,2);C=.5*(prod+prod.swapaxes(1,2))
        lower,upper,v,tau=extreme(B,C)
        ids=hull.old.top(upper,56);dir=np.einsum('pji,pj->pi',L[ids],v[ids])
        nshort=np.einsum('pi,pia->pa',dir,refshort[ids])
        nlong=np.einsum('pi,pia->pa',dir,long[ids]);ln=np.linalg.norm(nlong,axis=1)
        nlong=np.divide(nlong,ln[:,None],out=np.zeros_like(nlong),where=ln[:,None]>0)
        def projected(x,tar,n):
            dd=hull.columns(x[ids],weight[ids],tar)[:,:,1:3]
            j=np.einsum('pi,pkia,pa->pk',dir,dd,n)
            base=np.einsum('pi,pia,pa->p',dir,x[ids,1:3],n)
            return j,base
        j0,v0=projected(reference,target0,nshort if first else nlong)
        jt,vt=projected(z,targets,nlong if first else nshort)
        if first:j0,v0,jt,vt=-j0,-v0,jt/kappa,vt/kappa
        else:j0,v0,jt,vt=j0/kappa,v0/kappa,-jt,-vt
        A=jt[:,None,:]*time_weight[None,:,None];A[:,0]+=j0
        # hull.solve uses a common additive Gram price above .50. The exact
        # zero of the new speed inequality therefore has row ordinate .50.
        rows.append(csr_matrix((2*A).reshape(len(ids),-1)))
        values.extend(.50+2*(v0+vt))
        stats.append(dict(violation_lower=float(lower.max()),violation_upper=float(upper.max()),
                          largest_primal_dual_gap=float(np.max(upper-lower)),
                          minimum_true_tau=float(tau.min())))
    return (vstack(rows),np.array(values),np.zeros(len(values),dtype=int)),stats


def audit():
    k=np.arange(1,341,dtype=float)
    B=np.stack((np.c_[1.3*np.sin(1.23*k),np.cos(2.18*k),0*k],
                np.c_[.7*np.cos(.871*k),1.4*np.sin(.29*k),0*k]),axis=1)
    C=np.stack((np.c_[.6+1.2*np.sin(k),.8*np.cos(.28*k)],
                np.c_[.8*np.cos(.28*k),.9*np.sin(.88*k)]),axis=1)
    G=B@B.swapaxes(1,2);mask=(k.astype(int)%5)==0
    C[mask]=G[mask]/2+.6*np.eye(2);B[0]=0
    lower,upper,_,_=extreme(B,C)
    check=np.full(len(k),-np.inf)
    for th in np.pi*np.arange(2048)/2048:
        v=np.array([np.cos(th),np.sin(th)]);true=np.linalg.norm(v@B,axis=1)-v@C@v
        check=np.maximum(check,true)
    if max(abs(upper-lower))>1.e-9 or max(check-lower)>1.e-10:
        raise ArithmeticError('the scalar and angular covector checks disagree')
    return float(max(abs(upper-lower))),float(max(check-lower))


if __name__=='__main__':
    print('PAIRED VARIABLE METRICS, ALL MATERIAL DIRECTIONS',audit())
