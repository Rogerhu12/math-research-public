"""True two-mark Riesz directions coupled to measured signed full-grid eigenvalue walls."""
import numpy as np
import run138_spectral_exchange as original_exchange
import run138_continuous_ray as ray
import run140_registered_pair_response as pair
import run140_signed_active_walls as signed
import run140_parabolic_full_grid as curve


def upper_hull(D, q, walls, cols, riesz, kernel):
    terms=[];grad=[];bias=[]
    for w in walls:
        if w["sign"]!=1:continue
        angles=([(1.,0.),(0.,1.),(2**-.5,2**-.5)] if w["repeated"] else [w["angle"]])
        for c,s in angles:
            terms.append([w["i"],w["group"],float(c),float(s)])
            grad.append(signed.gradient(D,w,(c,s),cols))
            bias.append(float(ray.contract(q[w["i"]],c,s)/w["cap"]))
    if not grad:return {"number_of_observed_upper_supports":0}
    G=np.array(grad); R=riesz.inverse_rows(G)
    gram=pair.symmetric(G.reshape(len(G),-1)@R.reshape(len(R),-1).T)
    scale=float(np.max(np.abs(gram),initial=0.))
    if scale:
        weights,info=kernel.pairwise_simplex(gram/scale,np.zeros(len(G)),1.,max_iterations=18000)
    else:
        weights=np.full(len(G),1./len(G));info={}
    # Directly compute the dual residual from the same physical covector; do not
    # turn cancellation in lambda^T K lambda into a global zero certificate.
    r=np.einsum("i,ijk->jk",weights,G)
    inv=riesz.inverse_rows(r[None])[0]
    contraction=float(np.sum(r*inv))
    return dict(number_of_observed_upper_supports=len(G),
        measured_affine_intercept=float(weights@np.array(bias)),
        measured_dual_residual_squared=contraction,
        measured_dual_residual=np.sqrt(max(0.,contraction)),
        max_abs_primal_covector_component=float(np.max(np.abs(r))),
        signed_support_weights=[[terms[i],float(v),bias[i]] for i,v in enumerate(weights) if v>0],
        simplex=info, interpretation="For radius rho, the measured intercept minus rho times the dual residual is the finite support bound; a floating near-zero is not an exact stationary certificate.")


def true_pair_path(point,rows,P,W,cols):
    x=point.ravel()
    y=np.einsum("ijk,jk->i",rows,P[:,cols])
    z=np.zeros(6) if W is None else np.einsum("ijk,jk->i",rows,W[:,cols])
    J=np.repeat([1-pair.EPSILON,-1-pair.EPSILON],3)
    bil=lambda a,b:float(a@(J*b))
    return [bil(x,x),2*bil(x,y),bil(y,y)+2*bil(x,z),2*bil(y,z),bil(z,z)]


def pair_directions(D, W, old, q, modes, level, cfg, backend, emit):
    point,rows,cols,where=pair.tangent_rows(D.F,W,modes)
    rie=pair.physical_riesz(D.F,cols,backend.kernel,cfg.smoothing)
    reps=rie.inverse_rows(rows)
    span,lin,quad,info=pair.six_dimensional(rows,reps,point)
    walls,summaries=signed.select(D,q,old,cfg.active)
    emit("Run140-actual-six-row-physical-response",level=level,free_modes=modes,
        address=where,actual_riesz=info,normalized_signed_grid_summaries=summaries,
        retained_walls=[{k:v for k,v in w.items() if k!="angle"} for w in walls],
        positive_wall_dual=upper_hull(D,q,walls,cols,rie,backend.kernel))
    # A genuine pair first-order direction is also allowed; zero gradient
    # is recorded and simply supplies no candidate of this particular kind.
    if len(lin) and np.linalg.norm(lin)>0.:
        p=pair.pack(D.F,cols,np.einsum("k,kij->ij",-lin,span))
        if p is not None:yield "pair-first-derivative",p,None,{}
    for cls in ("lower-kernel-upper-descent","all-retained-first-kernel-parabola"):
        chosen=[w for w in walls if cls.startswith("all") or w["sign"]<0]
        constraints=signed.equalities(D,chosen,cols)
        wgt=np.repeat([1-pair.EPSILON,-1-pair.EPSILON],3)
        pair_gradient=np.einsum("k,kij->ij",2*wgt*point.ravel(),rows)
        if np.any(pair_gradient):constraints.append(pair_gradient)
        projected,projection=pair.project_rows(rie,rows,reps,np.asarray(constraints))
        basis,plin,Q,summary=pair.six_dimensional(rows,projected,point)
        if len(basis)==0:
            emit("Run140-no-negative-represented-pair-curvature",mode=cls,projected=summary)
            continue
        energies,V=np.linalg.eigh(Q)
        emit("Run140-actual-projected-quadratic",mode=cls,eigenvalues=energies.tolist(),
             max_abs_projected_pair_first=float(np.linalg.norm(plin)),projection=projection)
        # Generate both signs after adding the upper descent vector; the two
        # tilted lines need not coincide. A parabola covers both signs itself.
        if energies[0]>=0:continue
        candidate=pair.pack(D.F,cols,np.einsum("k,kij->ij",V[:,0],basis))
        if candidate is None:continue
        if cls.startswith("lower"):
            for side in (1,-1):
                p,read=signed.lower_kernel_upper_descent(D,walls,cols,side*candidate,rie,backend.kernel)
                if p is not None and np.any(p):
                    yield cls,p,None,dict(sign=side,tilt=read)
                else:
                    emit("Run140-upper-descent-unavailable",level=level,side=side,actual=read)
        else:
            acc,read=signed.acceleration(D,walls,cols,candidate,rie,backend,cfg)
            emit("Run140-actual-parabolic-first-second-separation",level=level,actual=read)
            if acc is not None:
                yield cls,candidate,acc,{"acceleration_separation":read}
            # A straight null direction at an active positive upper wall is
            # never promoted as an escape. It is unnecessary even as a test.


def proposals(D,W,q,old,modes,level,cfg,backend,emit):
    result=[];options=[];seen=set()
    pt,rows,cols,_=pair.tangent_rows(D.F,W,modes)
    for method,P,A,direction_info in pair_directions(D,W,old,q,modes,level,cfg,backend,emit):
        if cfg.exhausted():break
        ph=original_exchange.finite_hash(P)
        ah=None if A is None else original_exchange.finite_hash(A)
        if (ph,ah) in seen:continue
        seen.add((ph,ah));idx=len(result)
        desc=dict(method=method,physical_direction_sha256=ph,physical_acceleration_sha256=ah,
            free_frequency=modes,radial_spans=D.F.nw,level=level,details=direction_info,
            signed_physical_R1122_coefficients=true_pair_path(pt,rows,P,A,cols))
        result.append((desc,P,A))
        if A is None:
            dv,du=D.delta(P)
            _,j,h=backend.legacy.quadratics(D.V,D.U,dv,du)
            returns=ray.search(D,q,j,h,old,cfg.ray_rounds,emit,idx)
        else:
            coeff=curve.coefficients(D,q,P,A,backend.legacy)
            returns=curve.search_curve(D,coeff,old,cfg.ray_rounds,emit,idx)
            del coeff
        for peak,common,alpha,peaks,sites in returns:
            options.append((max(peak/max(old),common/old[0]),idx,alpha,peaks,sites))
    offset=len(result)
    base,old_options=original_exchange.proposals(D,q,old,modes,level,cfg,backend,emit)
    result.extend((entry,P,None) for entry,P in base)
    options.extend((val,offset+idx,a,g,s) for val,idx,a,g,s in old_options)
    options.sort(key=lambda row:(row[0],abs(row[2]),row[1]))
    return result,options
