"""Build independent inner-latitude and terminal-curvature displacement columns on the actual crown."""
import numpy as np


def grouped_seeds(rms,greville,witness,repair,spans=64):
    """All columns act in the same clamped physical coefficient space as the original 64-span field."""
    nrow=len(greville)
    if spans!=64 or nrow!=63 or len(rms)%nrow:
        raise ValueError("Unexpected physical ascending-crown space")
    nchan=len(rms)//nrow
    if nchan!=50:raise ValueError("Expected the original sixteen angular modes")
    original=rms.reshape(nrow,nchan)
    groups=np.digitize(greville,[.24,.44,.60,.72,13/16,57/64,15/16])
    for block in np.unique(groups):
        part=np.zeros_like(original)
        part[groups==block]=original[groups==block]
        yield f"rms22-radial-{block}",part.ravel()
    # This is a physical position difference of the two authenticated 64-span
    # increments. The retained 32-span base cancels before applying the mask.
    yield "original-terminal-repair",repair.ravel()
    # The signed principal-curvature derivative is for the actual normal, speed,
    # acceleration and generalized principal vector at the denser guard's worst site.
    # The diagonal weights smooth high angular frequencies. In either mask the
    # resulting signed directional derivative equals a negative weighted square.
    g=witness[-1].reshape(nrow,nchan)
    mode=np.r_[0,0,np.repeat(np.arange(1,17),3)]
    weight=(1+(mode/4.)**2)**-2
    for count in (2,5):
        h=np.zeros_like(g)
        h[-count:]=-g[-count:]*weight
        size=np.linalg.norm(h)
        if size==0:continue
        h/=size
        if float(np.vdot(h,g))>=0:raise ArithmeticError("The terminal principal-curvature direction points outward")
        yield f"curvature-inward-{count}-rows",h.ravel()


def options(modules,models,jets,old,guard,guard_jets,guard_cap,rms,greville,physical_repair,recorded=None,anchored=False,extra_seeds=()):
    fixed,curvature,opt=modules
    # Build K rows from actual full physical jets. Their restricted products are
    # small even though each original covector lives in the complete coefficient space.
    gd,kv,witness=curvature.loads(guard,guard_jets)
    if witness is None:raise ArithmeticError("No active terminal principal curvature")
    raw=[fixed.forms(m,j).reshape(-1,3)/p["gram"] for m,j,p in zip(models,jets,old,strict=True)]
    variations=[[] for _ in models];columns=[];names=[]
    velocities=[[] for _ in models];use_q=anchored and recorded is None
    for name,h in (*grouped_seeds(rms,greville,witness,physical_repair),*extra_seeds):
        speed=[opt.velocities(m,h) for m in models] if use_q else [None]*len(models)
        q=[opt.variation(m,j,h,v)/p["gram"] for m,j,p,v in zip(models,jets,old,speed,strict=True)]
        size=max(float(opt.spectrum(v)[0].max()) for v in q)
        if size<1e-14:continue
        names.append([name,float(size)]);columns.append(h/size)
        for i,(a,v) in enumerate(zip(variations,q,strict=True)):
            a.append(v/size)
            if use_q:
                dv,du=speed[i];E,G=models[i]["g"].T;peak=old[i]["gram"]
                velocities[i].append(((dv/(size*np.sqrt(E*peak)[:,None,None])).reshape(-1,3),
                                      (du/(size*np.sqrt(G*peak)[:,None,None])).reshape(-1,3)))
    if not columns:return None,dict(columns=names)
    basis=np.stack(columns,axis=1)
    if recorded is not None:
        if recorded["columns"]!=names:raise ArithmeticError("Different normalized grouped physical columns")
        z=np.array(recorded["coordinates"],dtype=np.float64)
        if z.shape!=(len(names),) or not np.isfinite(z).all():raise ValueError("Bad grouped physical coordinates")
        return basis@z,dict(columns=names,coordinates=z.tolist(),exchange_replayed=0)
    cut=[gd@basis];slack=[np.maximum(0.,guard_cap-kv)]
    for m,j in zip(models,jets,strict=True):
        dg,ks,_=curvature.loads(m,j)
        cut.append(dg@basis);slack.append(np.maximum(0.,curvature.RESERVE-ks))
    matrices=[np.stack(v,axis=-1) for v in variations]
    z,trace=opt.minimize(raw,matrices,np.concatenate(cut),np.concatenate(slack))
    report=dict(columns=names,exchange=trace,dense_curvature_before=float(witness[0]),
                dense_curvature_index=[int(witness[1]),int(witness[2])],full_signed_curvature_rows=sum(map(len,slack)))
    if z is None:return None,report
    if use_q:
        Q=[(np.stack([k[0] for k in v],axis=2),np.stack([k[1] for k in v],axis=2)) for v in velocities]
        def exact(w):
            return max(float(opt.spectrum(p+J@w+opt.outer_product(V@w,U@w))[0].max())
                       for p,J,(V,U) in zip(raw,matrices,Q,strict=True))
        fractions=(1.,.75,.5,.25,.125,.0625)
        fraction=min(fractions,key=lambda a:exact(a*z))
        anchor=fraction*z
        negative=opt.negative_tangent(raw,matrices,Q,anchor)
        z,exchange=opt.minimize(raw,matrices,np.concatenate(cut),np.concatenate(slack),quadratic=Q,negative=negative)
        report.update(nonzero_anchor=anchor.tolist(),anchor_fraction=fraction,anchor_true_peak=exact(anchor),
                      quadratic_exchange=exchange)
        if z is None:return None,report
        upper=opt.oracle(raw,matrices,z,1,np.inf,Q,negative)[0]
        nonlinear=exact(z)
        report.update(convex_upper=upper,actual_nine_grid_unit_peak=nonlinear)
        if nonlinear>upper+4e-12:raise ArithmeticError("The tangent majorant fell below the true tensor")
        if upper>=1.-1e-10:return None,report
    d=basis@z
    # Contract the literal physical displacement independently on all eight true
    # models before it can enter the original nonlinear search.
    err=max(float(np.max(abs(opt.variation(m,j,d)/p["gram"]-a@z)))
            for m,j,p,a in zip(models,jets,old,matrices,strict=True))
    if err>3e-11:raise ArithmeticError(("Contracted physical variation differs",err))
    report.update(coordinates=z.tolist(),checked_discrepancy=err)
    return d,report


def fixture():
    nrow,nchan=63,50
    grid=np.linspace(0,1,nrow)
    s=np.sin(.31+np.arange(nrow*nchan)*.038)
    g=np.cos(.91+np.arange(nrow*nchan)*.051)
    p=np.cos(.09+np.arange(nrow*nchan)*.121)
    parts=list(grouped_seeds(s,grid,(0.,0,0,0.,0.,g),p))
    if not np.array_equal(sum(h for k,h in parts if k.startswith("rms22")),s):
        raise ArithmeticError("Interior block partition does not sum to the full physical seed")
    if not np.array_equal(dict(parts)["original-terminal-repair"],p):raise ArithmeticError("Changed repair vector")
    slopes=[]
    for k,h in parts:
        if not k.startswith("curvature-"):continue
        count=int(k.split("-")[2])
        if np.any(h.reshape(nrow,nchan)[:-count]):raise ArithmeticError("An inward column leaves its true support")
        slopes.append(float(g@h))
    if len(slopes)!=2 or max(slopes)>=0:raise ArithmeticError("Nonzero signed curvature fixture failed")
    return dict(seeds=len(parts),terminal_signed_slopes=slopes,partition_exact=True)
