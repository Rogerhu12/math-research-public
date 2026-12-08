"""One-translation minimax for a finite bank of complex torus characters with arbitrary angular widths."""
from itertools import combinations
from math import gcd
import numpy as np
from scipy.optimize import linprog


def bezout(a,b):
    if b==0:return abs(a),np.array([1 if a>=0 else -1,0],int)
    g,v=bezout(b,a%b)
    return g,np.array([v[1],v[0]-(a//b)*v[1]],int)


def intersection(k,l,u,v):
    """All |det(k,l)| preimages of two prescribed unit-circle character values in additive turns."""
    g,e=bezout(int(k[0]),int(k[1]));h=np.array([-k[1],k[0]])//g
    d=int(l@h)
    if not d:return np.empty((0,2))
    x=(u+np.arange(g))/g;y=(v-(l@e)*x[:,None]+np.arange(abs(d)))/d
    return ((x[:,None,None]*e+y[:,:,None]*h)%1).reshape(-1,2)


def values(k,p,q,s,beta):
    b=np.atleast_2d(beta)
    return abs(np.exp(2j*np.pi*(b@k.T))*p-q)/s


def test(k,p,q,s,r,warm=None):
    """Floating realization of the finite vertex test; final physical residual is always evaluated."""
    a,b=abs(p),abs(q);tol=2e-12*max(1.,r)
    if np.max(abs(a-b)/s)>r+tol:return None
    def first(candidates):
        candidates=np.asarray(candidates)
        if candidates.size==0:return None
        candidates=candidates.reshape(-1,2)
        residual=values(k,p,q,s,candidates).max(1)
        ids=np.flatnonzero(residual<=r+tol)
        return candidates[ids[np.argmin(residual[ids])]] if len(ids) else None
    old=first(([0.,0.],) if warm is None else np.vstack([warm,[0.,0.]]))
    if old is not None:return old
    narrow=np.flatnonzero((a*b>0)&(a+b>r*s))
    if not len(narrow):return np.zeros(2)
    phase=np.angle(q[narrow]*p[narrow].conj())/(2*np.pi)
    theta=np.arccos(np.clip((a[narrow]**2+b[narrow]**2-(r*s[narrow])**2)/(2*a[narrow]*b[narrow]),-1,1))/(2*np.pi)
    order=np.argsort(theta);ids=narrow[order];ends=np.stack([phase-theta,phase+theta],1)[order]
    independent=False
    for i,j in combinations(range(len(ids)),2):
        u,v=k[ids[i]],k[ids[j]]
        if int(u[0]*v[1]-u[1]*v[0])==0:continue
        independent=True
        cand=np.vstack([intersection(u,v,xi,xj) for xi in ends[i] for xj in ends[j]])
        take=first(cand)
        if take is not None:return take
    if independent:return None
    for i,idx in enumerate(ids):
        g,e=bezout(int(k[idx,0]),int(k[idx,1]))
        cand=(((ends[i][:,None]+np.arange(g))/g)[:,:,None]*e)%1
        take=first(cand)
        if take is not None:return take
    return None


def restricted(k,p,q,s,warm=None):
    lo=float(np.max(abs(abs(p)-abs(q))/s))
    guesses=np.zeros((1,2)) if warm is None else np.vstack([warm,np.zeros(2)])
    vv=values(k,p,q,s,guesses).max(1);arg=guesses[np.argmin(vv)];hi=float(vv.min())
    if hi<lo:lo=hi
    for _ in range(46):
        if hi-lo<3e-12*max(1.,hi):break
        r=(lo+hi)/2;y=test(k,p,q,s,r,arg)
        if y is None:lo=r
        else:hi=r;arg=y
    return lo,float(values(k,p,q,s,arg).max()),arg


def price(k,p,q,scale=None,warm=None):
    k=np.asarray(k,int);p=np.asarray(p,complex);q=np.asarray(q,complex)
    if k.ndim!=2 or k.shape[1]!=2 or np.any(np.all(k==0,axis=1)) or len(k)!=len(p) or p.shape!=q.shape:
        raise ValueError('one pair of nonzero-wave coefficient vectors')
    s=np.linalg.norm(k,axis=1) if scale is None else np.asarray(scale,float)
    if np.any(s<=0):raise ValueError('positive wave error scales required')
    # Each restricted optimum lowers the full price. Its returned translation supplies a full upper.
    pool=[int(np.argmax(abs(abs(p)-abs(q))/s))];arg=warm;lb=0.
    for _ in range(len(k)+1):
        ids=np.array(pool);l0,_,arg=restricted(k[ids],p[ids],q[ids],s[ids],arg)
        lb=max(lb,l0);r=values(k,p,q,s,arg).ravel();m=int(np.argmax(r))
        if r[m]<=lb+2e-10*max(1.,r[m]) or m in pool:
            return dict(lower=lb,upper=float(r[m]),translation=arg,working=np.array(pool),
                        active=np.flatnonzero(r>=r[m]-2e-9),errors=r)
        pool.append(m)
    raise ArithmeticError('finite constraint exchange failed')


def load(k,p,q,scale,answer):
    """A balancing branch cotangent. Smooth value differentiation additionally needs the regular active branch."""
    k=np.asarray(k);s=np.asarray(scale);ids=answer['active'];b=answer['translation']
    v=np.exp(2j*np.pi*(k@b));z=v*p-q
    if min(abs(z[ids]))<1e-12:raise ValueError('zero residual needs a directional subgradient')
    cov=z[ids]/(abs(z[ids])*s[ids]);angular=(cov.conj()*(2j*np.pi*v[ids]*p[ids])).real[:,None]*k[ids]
    A=np.vstack([np.ones(len(ids)),angular.T])
    lp=linprog(np.zeros(len(ids)),A_eq=A,b_eq=[1,0,0],bounds=(0,None),method='highs')
    if not lp.success:raise ValueError('active tolerance misses a stationary phase balance')
    gp=np.zeros(len(k),complex);gq=gp.copy()
    gp[ids]=lp.x*cov*v[ids].conj();gq[ids]=-lp.x*cov
    return gp,gq,lp.x
