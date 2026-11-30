"""Search an actual position subspace using both Rayleigh signs on every marked material grid."""
import numpy as np
from scipy.optimize import linprog


def spectrum(v):
    a,b,c=v.T
    mid=(a+c)/2
    radius=np.hypot((a-c)/2,b)
    return np.stack((radius-mid,radius+mid)),.5*np.arctan2(b,(a-c)/2)


def ray(v,sign):
    a,b,c=v.T
    phase=.5*np.arctan2(b,(a-c)/2)+(np.pi/2 if sign<0 else 0.)
    co,si=np.cos(phase),np.sin(phase)
    return sign*np.stack((co*co,2*co*si,si*si),axis=1)


def oracle(raw,linear,z,nmax,level):
    """Return full-grid spectral norm and the most violated current eigenvectors on each grid."""
    best=0.
    cuts=[]
    for grid,(p,jac) in enumerate(zip(raw,linear,strict=True)):
        v=p+(jac@z if z is not None else 0.)
        values,_=spectrum(v)
        best=max(best,float(values.max()))
        for sign,arr in zip((-1.,1.),values,strict=True):
            indices=np.flatnonzero(arr>level)
            if not len(indices):continue
            at=indices[np.argsort(-arr[indices],kind="stable")[:nmax]]
            wt=ray(v[at],sign)
            for i,w in zip(at,wt,strict=True):
                cuts.append(((grid,int(i),*map(float,w)),w@jac[i],float(w@p[i])))
    return best,cuts


def minimize(raw,linear,curv,slack,rounds=24,batch=4):
    n=linear[0].shape[-1]
    best,cuts=oracle(raw,linear,None,batch,-np.inf)
    zero=best
    retained={}
    selected=None
    trace=[]
    for iteration in range(rounds):
        original=len(retained)
        for label,row,intercept in cuts:retained[label]=(row,intercept)
        if len(retained)==original:break
        # z=z_plus-z_minus in a normalized displacement basis. This l1 trust
        # region bounds the full-grid affine change even when rows nearly coincide.
        A=np.stack([v[0] for v in retained.values()])
        b=-np.array([v[1] for v in retained.values()])
        lhs=np.c_[A,-A,-np.ones(len(b))]
        if len(slack):
            lhs=np.r_[lhs,np.c_[curv,-curv,np.zeros(len(curv))]]
            b=np.r_[b,slack]
        lhs=np.r_[lhs,[np.r_[np.ones(2*n),0.]]]
        b=np.r_[b,1.5]
        lp=linprog(np.r_[np.zeros(2*n),1.],A_ub=lhs,b_ub=b,
                   bounds=[(0.,1.)]*(2*n)+[(0.,zero+1e-8)],
                   method="highs",options={"time_limit":10.})
        if not lp.success or lp.x is None:
            trace.append(dict(round=iteration+1,status=int(lp.status),rows=len(retained)))
            break
        z=lp.x[:n]-lp.x[n:2*n]
        level=float(lp.x[-1])
        full,cuts=oracle(raw,linear,z,batch,level+1e-7)
        # Each update is accepted only after pricing every ray of every 2x2
        # real tensor at every original material sample, including both signs.
        trace.append(dict(round=iteration+1,rows=len(retained),full=full,restricted=level,
                          l1=float(np.sum(abs(z))),slack_gap=full-level))
        if full<best:best,selected=full,z.copy()
        if full<=level+1.e-7:break
    return selected,trace


def variation(model,jets,d):
    R,A=model["ops"]
    c=d.reshape(R[0].shape[1],A[0].shape[-1])
    dv=np.einsum("tk,uck->tuc",R[1]@c,A[0],optimize=True)
    du=np.einsum("tk,uck->tuc",R[0]@c,A[1],optimize=True)
    v,u=jets[1:3]
    E,G=model["g"].T
    def dot(a,b):return np.einsum("...i,...i->...",a,b)
    return np.stack((2*dot(v,dv)/E[:,None],
                     (dot(v,du)+dot(dv,u))/np.sqrt(E*G)[:,None],
                     2*dot(u,du)/G[:,None]),axis=-1).reshape(-1,3)


def physical(fixed,curvature,models,jets,obs,seeds,rows,spans):
    """Split the actual weighted directions into disjoint physical radial blocks.

    Every returned vector is an element of the original (unreparameterized)
    Cartesian position coefficient space. The Gram metric and geometry consumers
    are unchanged. Seeds are the individually computed complete RMS directions.
    """
    raw=[fixed.forms(m,j).reshape(-1,3)/o["gram"]
         for m,j,o in zip(models,jets,obs,strict=True)]
    if any(abs(spectrum(p)[0].max()-1)>2e-12 for p in raw):
        raise ArithmeticError("The independent material peak lost its normalization")
    nrow=len(rows)
    # Greville abscissae of the physical quintic basis, including the three
    # omitted clamped end controls in its actual knot-vector index.
    knots=np.r_[np.zeros(6),np.arange(1,spans)/spans,np.ones(6)]
    site=np.array([knots[i+4:i+9].mean() for i in rows])
    group=np.digitize(site,[13/16,57/64,15/16])
    names=[]
    vectors=[]
    variations=[[] for _ in models]
    for seed_name,seed in seeds:
        if seed is None:continue
        for block in np.unique(group):
            d=np.zeros_like(seed).reshape(nrow,-1)
            d[group==block]=seed.reshape(nrow,-1)[group==block]
            d=d.ravel()
            q=[variation(m,j,d)/o["gram"] for m,j,o in zip(models,jets,obs,strict=True)]
            size=max(float(spectrum(v)[0].max()) for v in q)
            if size<1e-15:continue
            vectors.append(d/size)
            names.append([seed_name,int(block),float(size)])
            for arr,delta in zip(variations,q,strict=True):arr.append(delta/size)
    if not vectors:return None,dict(columns=names,exchange=[])
    basis=np.stack(vectors,axis=1)
    jac=[np.stack(k,axis=2) for k in variations]
    groups=[curvature.loads(m,j) for m,j in zip(models,jets,strict=True)]
    cut=np.concatenate([c for c,_,_ in groups])@basis
    slack=np.maximum(0.,curvature.RESERVE-np.concatenate([k for _,k,_ in groups]))
    best,trace=minimize(raw,jac,cut,slack)
    if best is None:return None,dict(columns=names,exchange=trace)
    d=basis@best
    # Check that reduced columns predict the derivative of this actual, newly
    # contracted position vector on the entire eight-grid physical domain.
    discrepancy=max(float(np.max(abs(variation(m,j,d)/o["gram"]-v@best)))
                    for m,j,o,v in zip(models,jets,obs,jac,strict=True))
    if discrepancy>3e-11:raise ArithmeticError(("Actual physical variation changed",discrepancy))
    return d,dict(columns=names,exchange=trace,same_position_derivative=discrepancy,
                  coordinates=list(map(float,best)))


def fixture():
    rng=np.random.default_rng(46068)
    raw=[]
    linear=[]
    for count in (29,43):
        p=rng.normal(size=(count,3))
        p/=spectrum(p)[0].max()
        q=np.stack((-p,.29*rng.normal(size=p.shape),.42*rng.normal(size=p.shape)),axis=2)
        raw.append(p);linear.append(q)
    z,trace=minimize(raw,linear,np.array([[1.,0.,0.]]),np.array([.25]))
    if z is None:raise ArithmeticError("The nonzero subspace fixture found no direction")
    exact,_=oracle(raw,linear,z,1,np.inf)
    if z[0]>.25000001 or exact>.750001:
        raise ArithmeticError(("A feasible full-tensor descent was lost",z,exact))
    probe=np.array([.08,-.13,.17]);gap=0.
    for p,v in zip(raw,linear,strict=True):
        a=p+v@probe
        for sign in (-1.,1.):
            w=ray(a,sign)
            k=0 if sign<0 else 1
            gap=max(gap,float(np.max(abs(np.einsum("nj,nj->n",w,a)-spectrum(a)[0][k]))))
    if gap>2e-14:raise ArithmeticError(("Rayleigh sign or mixed coefficient changed",gap))
    # M(t)=[[1-t,t],[t,0]] has a unique minimizer t=2/5 and norm=4/5.
    # Keeping the parent's eigenvectors would instead predict 0 at t=1.
    p=[np.array([[1.,0.,0.]])]
    j=[np.array([[[-1.],[1.],[0.]]])]
    t,cuts=minimize(p,j,np.empty((0,1)),np.empty(0))
    numerical=oracle(p,j,t,1,np.inf)[0] if t is not None else np.inf
    if t is None or abs(t[0]-.4)>.001 or abs(numerical-.8)>2e-7:
        raise ArithmeticError(("Freshly rotated eigenvectors were lost",t,numerical))
    return dict(samples=[len(v) for v in raw],full_peak=exact,rounds=len(trace),ray_error=gap,
                rotating_sample=[float(t[0]),numerical,len(cuts)])
