"""Gauge-fixed scalar world changes and a common spatial metric scale."""
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog
from scipy.special import logsumexp
from scipy.sparse import coo_matrix


def all_pair_costs(eigen_logs,chunk=32):
    """D[t,s] = maximum over material labels of high[t,p] - low[s,p]."""
    n,m=eigen_logs.shape[:2]
    D=np.full((n,n),-np.inf);labels=np.zeros((n,n),int)
    for j in range(0,m,chunk):
        e=eigen_logs[:,j:j+chunk]
        diff=e[:,None,:,1]-e[None,:,:,0]
        ids=diff.argmax(axis=2);v=np.take_along_axis(diff,ids[:,:,None],axis=2)[:,:,0]
        win=v>D
        labels[win]=j+ids[win];D[win]=v[win]
    return D,labels


def admissible_terminal(A,B,weights,threshold):
    """Component of positive terminal scales containing one for a fixed witness."""
    w=weights/weights.sum()
    x=A-w@A;y=B-w@B
    a=np.sum(w*np.sum(x*x,axis=1))-threshold**2
    b=np.linalg.svd(x.T@(w[:,None]*y),compute_uv=False).sum()
    c=np.sum(w*np.sum(y*y,axis=1))
    if a-2*b+c<0 or c<=0:raise ValueError('baseline macro witness or spread')
    disc=b*b-a*c
    if disc<=0:return 0.,np.inf
    lo=(b-np.sqrt(disc))/c;hi=(b+np.sqrt(disc))/c
    return (0.,lo) if lo>=1 else (max(0.,hi),np.inf)


def maximal_cycle(D,labels,log_eigen,limits,z,tolerance):
    """Find a lower certificate, a directed cycle feasible for no smaller z."""
    n=len(D)
    source,end=np.indices((n,n))[::-1]
    source=source.ravel().tolist();end=end.ravel().tolist()
    cost=(-D).ravel().tolist();count=[1]*len(cost)
    for j,(lo,hi) in enumerate(limits):
        if j and np.isfinite(lo):
            source.append(j);end.append(0);cost.append(-float(lo));count.append(0)
        if j and np.isfinite(hi):
            source.append(0);end.append(j);cost.append(float(hi));count.append(0)
    source=np.array(source);end=np.array(end);cost=np.array(cost);count=np.array(count)
    wd=cost+2*(z-tolerance)*count;dist=np.zeros(n);pred=np.full(n,-1,int)
    for _ in range(n):
        candidate=dist[source]+wd
        nxt=dist.copy();np.minimum.at(nxt,end,candidate)
        moved=nxt<dist
        if not moved.any():return None
        hit=(candidate==nxt[end])&moved[end]
        edge=np.where(hit)[0]
        pred[end[edge]]=edge
        dist=nxt
    u=int(np.flatnonzero(moved)[0])
    for _ in range(n):
        if pred[u]<0:return None
        u=source[pred[u]]
    cycle=[];start=u
    while True:
        e=int(pred[u])
        if e<0 or len(cycle)>n:return None
        cycle.append(e);u=source[e]
        if u==start:break
    cycle.reverse()
    numerator=Fraction(0);k=0;data=[]
    for i in cycle:
        t,s=int(end[i]),int(source[i])
        if count[i]:
            j=int(labels[t,s]);h=float(log_eigen[t,j,1]);l=float(log_eigen[s,j,0])
            numerator+=Fraction.from_float(h)-Fraction.from_float(l);k+=1
            data.append([s,t,j,h,l])
        else:
            numerator-=Fraction.from_float(float(cost[i]));data.append([s,t,None,float(cost[i])])
    if not k:return None
    price=numerator/(2*k)
    return dict(lower=float(price),numerator=str(price.numerator),denominator=str(price.denominator),edges=data)


def solve(e,limits):
    D,labels=all_pair_costs(e)
    n=len(D);t,s=np.indices((n,n));t=t.ravel();s=s.ravel();rows=np.arange(n*n)
    A=coo_matrix((np.r_[np.ones(len(rows)),-np.ones(len(rows)),-2*np.ones(len(rows))],
        (np.tile(rows,3),np.r_[t,s,np.full(len(rows),n)])),shape=(len(rows),n+1)).tocsr()
    bounds=[(None if not np.isfinite(lo) else float(lo),None if not np.isfinite(hi) else float(hi))
            for lo,hi in limits]+[(0,None)]
    bounds[0]=(0,0)
    res=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=-D.ravel(),bounds=bounds,method='highs',
        options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    if not res.success:raise ArithmeticError(res.message)
    z=float(res.x[-1]);a=res.x[:-1]
    certificate=None
    for gap in (1e-7,1e-6,1e-5):
        certificate=maximal_cycle(D,labels,e,limits,z,gap)
        if certificate is not None:break
    upper=float(np.max(D+a[:,None]-a[None,:])/2)
    if certificate is None or upper-certificate['lower']>2e-5:
        raise ArithmeticError(('cycle lower/upper',certificate and certificate['lower'],upper))
    # The secondary problem selects a small control among all near-minimizers.
    # It cannot change the certified primary optimum.
    from scipy.sparse import eye,hstack,vstack
    # Give each successive piece bounded variation. Absolute differences form
    # a one-dimensional total-variation LP, without a new physics constraint.
    E=eye(n,format='csr');diff=E[1:]-E[:-1];V=eye(n-1)
    mats=vstack([hstack([A[:,:n],coo_matrix((n*n,n-1))]),
                 hstack([diff,-V]),hstack([-diff,-V])]).tocsr()
    result=linprog(np.r_[np.zeros(n),np.ones(n-1)],
        A_ub=mats,b_ub=np.r_[2*(upper+1e-6)-D.ravel(),np.zeros(2*(n-1))],
        bounds=bounds[:-1]+[(0,None)]*(n-1),method='highs')
    if result.success:a=result.x[:n]
    return a,dict(optimum=z,primal_upper=upper,exact_binary_cycle=certificate,
        chosen_upper=float(np.max(D+a[:,None]-a[None,:])/2),max_control=float(abs(a).max()))


def clock(knots,values,h):
    h=np.asarray(h);j=np.clip(np.searchsorted(knots,h,side='right')-1,0,len(knots)-2)
    z=(h-knots[j])/(knots[j+1]-knots[j]);b=z**3*(10+z*(-15+6*z))
    return values[j]+b*(values[j+1]-values[j])


def density(e,a,k=8192.):
    h=e+a[:,None,None]
    return .5*(logsumexp(k*h,axis=(0,2))-logsumexp(-k*h,axis=(0,2)))/k


class PeriodicDensity:
    def __init__(self,x):
        self.n,self.m=x.shape
        self.c=np.fft.fftn(x,norm='forward')
        self.k=2j*np.pi*np.fft.fftfreq(self.n)*self.n
        self.l=2j*np.pi*np.fft.fftfreq(self.m)*self.m

    def evaluate(self,x):
        x=np.asarray(x)
        ans=[]
        for ix in range(0,len(x),250):
            u=x[ix:ix+250]
            E=np.exp(u[:,0,None]*self.k);F=np.exp(u[:,1,None]*self.l)
            ans.append(np.sum((E@self.c)*F,axis=1).real)
        return np.concatenate(ans)
