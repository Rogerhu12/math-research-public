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


def outer_product(v,u):
    dot=lambda a,b:np.einsum("...i,...i->...",a,b)
    return np.stack((dot(v,v),dot(v,u),dot(u,u)),axis=1)


def oracle(raw,linear,z,nmax,level,quadratic=None,negative=None):
    """Price whole marked tensors, retaining true supports of a convex upper function."""
    best=0.
    cuts=[]
    for grid,(p,jac) in enumerate(zip(raw,linear,strict=True)):
        affine=p+(jac@z if z is not None else 0.)
        pos=affine
        use_q=quadratic is not None and z is not None
        if use_q:
            V,U=quadratic[grid]
            v,u=V@z,U@z
            pos=affine+outer_product(v,u)
        # Q(z) is a Gram matrix, so the negative signed spectral norm of the
        # actual R0+Jz+Q(z) is bounded by the negative signed norm of R0+Jz.
        # The positive signed quadratic Rayleigh forms are convex in z.
        pn,jn=(p,jac) if negative is None else negative[grid]
        neg=affine if negative is None else pn+(jn@z if z is not None else 0.)
        for sign,value in ((-1.,neg),(1.,pos)):
            e,f,g=value.T
            arr=sign*(e+g)/2+np.hypot((e-g)/2,f)
            best=max(best,float(arr.max()))
            indices=np.flatnonzero(arr>level)
            if not len(indices):continue
            at=indices[np.argsort(-arr[indices],kind="stable")[:nmax]]
            wt=ray(value[at],sign)
            for i,w in zip(at,wt,strict=True):
                row=w@(jn[i] if sign<0 else jac[i])
                intercept=float(w@(pn[i] if sign<0 else p[i]))
                label=(grid,int(i),*map(float,w))
                if use_q and sign>0:
                    grad=(2*w[0]*(v[i]@V[i])+w[1]*(v[i]@U[i]+u[i]@V[i])+
                          2*w[2]*(u[i]@U[i]))
                    row=row+grad
                    # A homogeneous quadratic has gradient dot z = 2q(z).
                    intercept-=.5*float(grad@z)
                    label+=tuple(map(float,z))
                cuts.append((label,row,intercept))
    return best,cuts


def minimize(raw,linear,curv,slack,rounds=24,batch=4,quadratic=None,negative=None):
    n=linear[0].shape[-1]
    best,cuts=oracle(raw,linear,None,batch,-np.inf,quadratic,negative)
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
        full,cuts=oracle(raw,linear,z,batch,level+1e-7,quadratic,negative)
        # Each update is accepted only after pricing every ray of every 2x2
        # real tensor at every original material sample, including both signs.
        trace.append(dict(round=iteration+1,rows=len(retained),full=full,restricted=level,
                          l1=float(np.sum(abs(z))),slack_gap=full-level))
        if full<best:best,selected=full,z.copy()
        if full<=level+1.e-7:break
    return selected,trace


def negative_tangent(raw,linear,quadratic,anchor):
    """R0+Jz+DQ(anchor)z-Q(anchor) lies below the exact material tensor.

    The difference is the positive semidefinite Gram matrix Q(z-anchor).
    This gives a convex upper bound for the negative spectral branch which
    touches the nonlinear tensor at the actual nonzero anchor.
    """
    if not np.isfinite(anchor).all():raise ValueError("Nonfinite displacement anchor")
    out=[]
    for p,J,(V,U) in zip(raw,linear,quadratic,strict=True):
        v,u=V@anchor,U@anchor
        dot=lambda a,B:np.einsum("pi,pij->pj",a,B,optimize=True)
        derivative=np.stack((2*dot(v,V),dot(v,U)+dot(u,V),2*dot(u,U)),axis=1)
        out.append((p-outer_product(v,u),J+derivative))
    return out


def tangent_fixture():
    rng=np.random.default_rng(8333)
    lengths=(15,11);n=3
    raw=[rng.normal(size=(m,3)) for m in lengths]
    jac=[rng.normal(size=(m,3,n)) for m in lengths]
    Q=[(rng.normal(size=(m,3,n)),rng.normal(size=(m,3,n))) for m in lengths]
    anchor=np.array([.25,-.09375,.1875]);neg=negative_tangent(raw,jac,Q,anchor)
    gap=0.;touch=0.;over=0.
    for z in (anchor,np.zeros(n),np.array([.1171875,.375,-.5]),np.array([-.75,.25,.5])):
        exact=0.
        for p,J,(V,U),(pn,jn) in zip(raw,jac,Q,neg,strict=True):
            real=p+J@z+outer_product(V@z,U@z)
            lower=pn+jn@z
            identity=outer_product(V@(z-anchor),U@(z-anchor))
            gap=max(gap,float(np.max(abs(real-lower-identity))))
            if np.array_equal(z,anchor):touch=max(touch,float(np.max(abs(real-lower))))
            exact=max(exact,float(spectrum(real)[0].max()))
        envelope,_=oracle(raw,jac,z,1,np.inf,Q,neg)
        over=max(over,exact-envelope)
        if np.array_equal(z,anchor):touch=max(touch,abs(envelope-exact))
    if max(gap,touch,over)>1e-12:raise ArithmeticError(("Nonzero material tangent is inconsistent",gap,touch,over))
    return dict(site_counts=lengths,displacement_dimension=n,true_matrix_identity_error=gap,
                nonzero_anchor_contact_error=touch,exact_above_convex_envelope=over)


def velocities(model,d):
    R,A=model["ops"]
    c=d.reshape(R[0].shape[1],A[0].shape[-1])
    dv=np.einsum("tk,uck->tuc",R[1]@c,A[0],optimize=True)
    du=np.einsum("tk,uck->tuc",R[0]@c,A[1],optimize=True)
    return dv,du


def variation(model,jets,d,precomputed=None):
    dv,du=velocities(model,d) if precomputed is None else precomputed
    v,u=jets[1:3]
    E,G=model["g"].T
    def dot(a,b):return np.einsum("...i,...i->...",a,b)
    return np.stack((2*dot(v,dv)/E[:,None],
                     (dot(v,du)+dot(dv,u))/np.sqrt(E*G)[:,None],
                     2*dot(u,du)/G[:,None]),axis=-1).reshape(-1,3)


def physical_options(fixed,curvature,models,jets,obs,seeds,rows,spans,methods,shape_pairs=(),recorded=None):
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
    use_major="majorant" in methods and recorded is None
    radial=[[] for _ in models];angular=[[] for _ in models]
    for seed_name,seed in seeds:
        if seed is None:continue
        for block in np.unique(group):
            d=np.zeros_like(seed).reshape(nrow,-1)
            d[group==block]=seed.reshape(nrow,-1)[group==block]
            d=d.ravel()
            velocity=[velocities(m,d) for m in models]
            q=[variation(m,j,d,v)/o["gram"] for m,j,o,v in zip(models,jets,obs,velocity,strict=True)]
            size=max(float(spectrum(v)[0].max()) for v in q)
            if size<1e-15:continue
            vectors.append(d/size)
            names.append([seed_name,int(block),float(size)])
            for i,(arr,delta) in enumerate(zip(variations,q,strict=True)):
                arr.append(delta/size)
                if use_major:
                    E,G=models[i]["g"].T;scale=obs[i]["gram"]
                    v,u=velocity[i]
                    radial[i].append((v/(size*np.sqrt(E*scale)[:,None,None])).reshape(-1,3))
                    angular[i].append((u/(size*np.sqrt(G*scale)[:,None,None])).reshape(-1,3))
    if not vectors:return [(method,None,dict(columns=names,exchange=[])) for method in methods]
    basis=np.stack(vectors,axis=1)
    if recorded is not None:
        if (len(methods)!=1 or methods[0] not in ("affine","majorant") or names!=recorded["columns"] or
            recorded["choice"].endswith("-majorant")!=(methods[0]=="majorant")):
            raise ArithmeticError("The normalized physical columns differ from the original accepted solver")
        z=np.array(recorded["coordinates"],dtype=np.float64)
        if z.shape!=(len(names),) or not np.isfinite(z).all():
            raise ValueError("The recorded physical coordinate vector is incomplete")
        return [(methods[0],basis@z,dict(columns=names,coordinates=z.tolist(),replayed_without_exchange=True))]
    jac=[np.stack(k,axis=2) for k in variations]
    groups=[(curvature.loads(m,j),curvature.RESERVE) for m,j in zip(models,jets,strict=True)]
    groups.extend((curvature.loads(m,j),reserve) for m,j,reserve in shape_pairs)
    cut=np.concatenate([a[0] for a,_ in groups])@basis
    slack=np.maximum(0.,np.concatenate([reserve-a[1] for a,reserve in groups]))
    quadratic=[(np.stack(v,axis=2),np.stack(u,axis=2)) for v,u in zip(radial,angular,strict=True)] if use_major else None
    result=[]
    for method in methods:
        if method not in ("affine","majorant"):raise ValueError("Unknown signed material cone")
        best,trace=minimize(raw,jac,cut,slack,quadratic=quadratic if method=="majorant" else None)
        out=dict(columns=names,exchange=trace)
        if best is None:
            result.append((method,None,out));continue
        d=basis@best
        discrepancy=0.
        whole=0.
        by_sign=[]
        for k,(m,j,o,v) in enumerate(zip(models,jets,obs,jac,strict=True)):
            dv,du=velocities(m,d)
            linear=variation(m,j,d,(dv,du))/o["gram"]
            discrepancy=max(discrepancy,float(np.max(abs(linear-v@best))))
            E,G=m["g"].T
            vv=(dv/np.sqrt(E*o["gram"])[:,None,None]).reshape(-1,3)
            uu=(du/np.sqrt(G*o["gram"])[:,None,None]).reshape(-1,3)
            q=outer_product(vv,uu)
            signed=spectrum(raw[k]+linear+q)[0].max(axis=1)
            tangent_negative=float(spectrum(raw[k]+linear)[0][0].max())
            by_sign.append([float(signed[0]),float(signed[1]),tangent_negative])
            whole=max(whole,float(signed.max()))
            if method=="majorant":
                V,U=quadratic[k]
                discrepancy=max(discrepancy,float(np.max(abs(vv-V@best))),float(np.max(abs(uu-U@best))))
        if discrepancy>3e-11:raise ArithmeticError(("Actual physical variation changed",discrepancy))
        out.update(same_position_derivative=discrepancy,unit_nonlinear_peak=whole,coordinates=list(map(float,best)),
                   actual_negative_positive_and_negative_tangent=by_sign)
        if method=="majorant":
            envelope,_=oracle(raw,jac,best,1,np.inf,quadratic)
            if whole>envelope+3e-11 or envelope>=1:
                raise ArithmeticError(("The upper Gram cone missed the literal physical quadratic",whole,envelope))
            out["unit_convex_upper"]=envelope
        result.append((method,d,out))
    return result


def physical(fixed,curvature,models,jets,obs,seeds,rows,spans):
    _,d,info=physical_options(fixed,curvature,models,jets,obs,seeds,rows,spans,("affine",))[0]
    return d,info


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
    # Independently test the conservative sign and each actual quadratic tangent.
    quadr=[tuple(rng.normal(size=(len(v),3,3))*.11 for _ in range(2)) for v in raw]
    marked=np.array([.08,-.13,.17])
    _,all_cuts=oracle(raw,linear,marked,100,-np.inf,quadr)
    support_gap=0.;envelope_gap=0.;touch=0.
    for state in (marked,np.array([.31,.17,-.26]),np.array([-.13,.27,.10]),np.zeros(3)):
        full,c=oracle(raw,linear,state,1,np.inf,quadr)
        actual=0.
        for grid,(p,J) in enumerate(zip(raw,linear,strict=True)):
            V,U=quadr[grid]
            true=p+J@state+outer_product(V@state,U@state)
            actual=max(actual,float(spectrum(true)[0].max()))
        envelope_gap=max(envelope_gap,actual-full)
        for label,gradient,bval in all_cuts:
            grid,i=label[:2];w=np.array(label[2:5])
            v=raw[grid][i]+linear[grid][i]@state
            if w[0]+w[2]>0:
                V,U=quadr[grid]
                vv=V[i]@state;uu=U[i]@state
                v=v+np.array([vv@vv,vv@uu,uu@uu])
            row_value=bval+gradient@state
            support_gap=max(support_gap,float(row_value-w@v))
            if np.array_equal(state,marked):touch=max(touch,abs(float(row_value-w@v)))
    zz,tr=minimize(raw,linear,np.array([[1.,0.,0.]]),np.array([.25]),quadratic=quadr)
    major=oracle(raw,linear,zz,1,np.inf,quadr)[0] if zz is not None else np.inf
    if max(support_gap,envelope_gap,touch)>2e-13 or major>.765:
        raise ArithmeticError(("Quadratic upper or its tangents failed",support_gap,envelope_gap,touch,major))
    return dict(samples=[len(v) for v in raw],full_peak=exact,rounds=len(trace),ray_error=gap,
                rotating_sample=[float(t[0]),numerical,len(cuts)],convex_majorant=major,
                majorant_rounds=len(tr),signed_support_violation=support_gap,
                actual_above_envelope=envelope_gap,active_tangent_error=touch)
