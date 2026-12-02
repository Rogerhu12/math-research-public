"""Compare the fitted connection with the true Levi-Civita connection of its one recovered inverse metric.

The Galerkin coefficients, G and the Cayley family are unchanged. Spatial
readings are on the actual finite cylinder. No polar cap or continuum error
bound is inferred by this module.
"""
import numpy as np

import r935_global_rational_Gauss_chart_and_full_time_Codazzi_operator as chart
from r935_positive_common_metric_recovery_by_one_global_elliptic_operator import Scalars
from r935_optimize_the_archived_full_connection_on_one_common_affine_material import AMB


EPS=np.array([[0.,1.],[-1.,0.]])
mv=chart.mv
adj=chart.adj


def outer(u,v):
    return u[..., :,None]*v[...,None,:]


def fnorm(a):
    return np.sqrt(np.sum(a*a,axis=(-2,-1)))


def scalar_two_jet(ref,p,degree,coeff):
    """Exact scalar harmonic derivatives in the round isothermal coordinates.

    (d_x^2+d_phi^2)Y_lm=-l(l+1)sech(x)^2 Y_lm. Each degree is
    differentiated before contraction. The source material's connection in
    these coordinates is recovered once from its real tangent derivatives.
    """
    basis=Scalars(ref.x,p,degree)
    shape=(len(ref.x),len(p),6)
    f=np.zeros(shape)
    first=np.zeros((2,)+shape)
    second=np.zeros((2,2)+shape)
    part=iter(basis.parts)
    u=basis.u[:,None]
    for m in range(degree+1):
        ell=np.arange(m,degree+1)
        for _ in range(1 if m==0 else 2):
            sl,v,minus_theta,a,b=next(part)
            cs=coeff[sl].reshape(-1,6)
            radial=v@cs
            rx=(u*minus_theta)@cs
            rxx=((m*m-u*u*ell*(ell+1))*v)@cs
            f+=radial[:,None]*a[None,:,None]
            first[0]+=rx[:,None]*a[None,:,None]
            first[1]+=radial[:,None]*b[None,:,None]
            second[0,0]+=rxx[:,None]*a[None,:,None]
            second[0,1]+=rx[:,None]*b[None,:,None]
            second[1,1]-=m*m*radial[:,None]*a[None,:,None]
    second[1,0]=second[0,1]
    # Rows of v are the two coordinate columns written in the g0 frame.
    V=np.stack(tuple(ref.frames),axis=-2)
    v=V/np.cosh(ref.x)[:,None,None,None]
    inverse=np.linalg.inv(v)
    grad=np.einsum("...ia,a...k->i...k",inverse,first,optimize=False)
    Xx,Xp=ref.X
    xp=chart.hp.dq(Xx)
    px=chart.hp.dx(Xp,ref.x)
    mixed=(xp+px)/2
    spatial=((chart.hp.dx(Xx,ref.x),mixed),(mixed,chart.hp.dq(Xp)))
    for a in range(2):
        for b in range(2):
            tang=mv(adj(ref.Q),spatial[a][b])
            second[a,b]-=np.einsum("...i,i...k->...k",tang,grad,optimize=False)
    hess=np.einsum("...ia,...jb,ab...k->ij...k",inverse,inverse,second,optimize=False)
    mixing=np.linalg.norm(xp-px,axis=-1)*np.cosh(ref.x)[:,None]**2
    return f,grad,hess,mixing


def inverse_jets(ref,p,degree,coeff):
    f,df,hf,mixing=scalar_two_jet(ref,p,degree,coeff)
    B=ref.B
    dB=chart.normalized_to_frame(ref.dB,ref.frames)
    shape=B.shape
    G=np.zeros(shape)+np.eye(2)
    U=np.zeros((2,)+shape)
    V=np.zeros((2,2)+shape)
    for k,C in enumerate(AMB):
        H=adj(ref.Q)@C@ref.Q
        n=mv(adj(ref.Q),mv(C,ref.n))
        c=np.sum(ref.n*mv(C,ref.n),axis=-1)
        dh=[chart.sym(outer(B[..., :,i],n)) for i in range(2)]
        G+=chart.times(f[...,k],H)
        for i in range(2):
            U[i]+=chart.times(df[i,...,k],H)+chart.times(f[...,k],dh[i])
        for a in range(2):
            dn=c[...,None]*B[..., :,a]-mv(H,B[..., :,a])
            for i in range(2):
                # The first term differentiates b_i tensorially, including
                # the input index. The remaining term differentiates Q^TCn.
                hh=chart.sym(outer(dB[a][..., :,i],n)+outer(B[..., :,i],dn))
                V[a,i]+=(chart.times(hf[a,i,...,k],H)+chart.times(df[i,...,k],dh[a])
                         +chart.times(df[a,...,k],dh[i])+chart.times(f[...,k],hh))
    return G,U,V,mixing


def christoffel_and_curvature(G,U,V,h):
    g=np.linalg.inv(G)
    dg=np.stack([-g@q@g for q in U])
    dd=np.empty_like(V)
    for a in range(2):
        for i in range(2):
            dd[a,i]=g@(U[a]@g@U[i]+U[i]@g@U[a]-V[a,i])@g
    K=np.empty(G.shape[:-2]+(2,2,2))
    dK=np.empty((2,)+K.shape)
    def combination(d,i,j):
        return d[i,...,j,:]+d[j,...,i,:]-np.stack([d[l,...,i,j] for l in range(2)],axis=-1)
    for i in range(2):
        for j in range(2):
            s=combination(dg,i,j)
            K[..., :,i,j]=.5*mv(G,s)
            for a in range(2):
                dK[a,..., :,i,j]=.5*(mv(U[a],s)+mv(G,combination(dd[a],i,j)))
    k1,k2=K[..., :,0,:],K[..., :,1,:]
    R=chart.times(h,EPS)+dK[0,..., :,1,:]-dK[1,..., :,0,:]+k1@k2-k2@k1
    P=-R@EPS
    det=np.linalg.det(G)
    kg=.5*det*chart.tr(g@P)
    defect=fnorm(P-chart.times(kg/det,G))
    return K,kg,defect


def result(ref,p,degree,coeff,shared,state,depth,tile):
    incoming=state["inverse_metric"]
    lam,Urot=np.linalg.eigh(incoming)
    low=float(np.min(lam))
    high=float(np.max(lam))
    notes=dict(archived_min_G_eigenvalue=low,archived_max_G_eigenvalue=high,
               same_inverse_metric=True,polar_extension_certified=False,global_Gram_certified=False,
               scalar_second_derivatives="analytic spherical harmonic two-jet; delta tensors from Gauss-Weingarten",
               background_derivatives="degree-seven meridian spline derivative and Fourier longitude derivative of actual tangent columns and B")
    if not low>0.:
        notes["status"]="nonpositive at an archived node"
        return notes,{}
    G,U,V,mixing=inverse_jets(ref,p,degree,coeff)
    gamma=shared["Gamma"]
    E=state["metricity_derivative"]
    g1,g2=gamma[..., :,0,:],gamma[..., :,1,:]
    du=np.stack([U[i]+a@incoming+incoming@adj(a)-E[i] for i,a in enumerate((g1,g2))])
    discrepancy=float(np.max(fnorm(G-incoming)))
    if discrepancy>2e-10*(1+high):
        raise ArithmeticError("the explicit harmonic two-jet does not represent the retained inverse metric")
    h=shared["h"]
    K,kg,defect=christoffel_and_curvature(incoming,U,V,h)
    # Independent grid differentiation of the full physical ambient lift of K.
    # This checks the curvature obtained analytically from the harmonic second
    # jet. It is not used to define a different recovered metric.
    Q=ref.Q
    ambient=np.einsum("...ak,...kij,...bi,...cj->...abc",Q,K,Q,Q,optimize=True)
    raw=np.stack([np.einsum("...ak,...abc,...bi,...cj->...kij",Q,a,Q,Q,optimize=True)
                  for a in (chart.hp.dx(ambient,ref.x),chart.hp.dq(ambient))])
    raw*=np.cosh(ref.x)[None,:,None,None,None,None]
    kd1,kd2=chart.normalized_to_frame(raw,ref.frames)
    k1,k2=K[..., :,0,:],K[..., :,1,:]
    check_R=chart.times(h,EPS)+kd1[..., :,1,:]-kd2[..., :,0,:]+k1@k2-k2@k1
    check_Kg=.5*np.linalg.det(incoming)*chart.tr(np.linalg.inv(incoming)@(-check_R@EPS))
    second_check=abs(check_Kg-kg)
    notes.update(reconstructed_G_difference=discrepancy,
                 computed_first_jet_vs_solver=float(np.max(fnorm(du))),
                 physical_tangent_mixed_derivative_round_max=float(np.max(mixing)),
                 Levi_Civita_curvature_tensor_identity_defect=float(np.max(defect)))
    # The indicated response uses the unreplaced incoming G exactly.
    rg=(Urot*np.sqrt(lam)[...,None,:])@adj(Urot)
    ig=(Urot*(1/np.sqrt(lam))[...,None,:])@adj(Urot)
    cols=np.stack(tuple(ref.frames),axis=-2)
    J0=np.linalg.det(cols)
    metric=cols@(ig@ig)@adj(cols)
    speeds=np.linalg.eigvalsh(metric)
    mr=float(np.sqrt(np.min(speeds[...,0])))
    Mr=float(np.sqrt(np.max(speeds[...,1])))
    r=Mr/mr
    det=lam[...,0]*lam[...,1]
    fg=J0*(kg-h*det)/np.sqrt(det)
    ag=J0[...,None,None]*(ig@(shared["P"]-chart.times(h,incoming))@EPS@rg)
    baseE=np.stack([ig@e@ig for e in E])
    ee=np.einsum("...ai,i...jk->a...jk",cols,baseE,optimize=False)
    # Sup over real round unit directions is bounded by Cauchy-Schwarz.
    e_bound=np.sqrt(sum(np.linalg.norm(a,ord=2,axis=(-2,-1))**2 for a in ee))
    sh=J0.shape
    lc=np.empty(sh)
    trial=np.empty(sh)
    cl=np.empty(sh)
    cg=np.empty(sh)
    Dmin=np.full(sh,np.inf)
    sample_times=(0.,.23,.57,1.)
    exact_lc=np.empty((len(sample_times),)+sh)
    exact_fit=np.empty_like(exact_lc)
    for start in range(0,len(ref.x),tile):
        s=slice(start,min(start+tile,len(ref.x)))
        D=shared["D"][:,s]
        C0=shared["C0num"][:,s]
        DP=shared["DPb"][:,s]
        def cod(correction):
            a,b=correction[..., :,0,:],correction[..., :,1,:]
            return C0+J0[s][None,...,None]*(mv(adj(b),DP[..., :,0])-mv(adj(a),DP[..., :,1]))
        CN=cod(K[s])
        CG=cod(gamma[s])
        Dmin[s],cl[s]=chart.envelope(D,mv(rg[s],CN),depth)
        _,cg[s]=chart.envelope(D,mv(rg[s],CG),depth)
        # D^3 E_1 b_2 = E_1 (D P_b)e_2. The skew Codazzi block has
        # operator norm |G^{1/2} c_round|. Use the triangle inequality for
        # the additional top-right metricity term of the fitted connection.
        extra=J0[s][None,...,None]*mv(ig[s],mv(E[0,s],DP[..., :,1])-mv(E[1,s],DP[..., :,0]))
        _,above=chart.envelope(D,extra,depth)
        trial[s]=np.linalg.norm(ag[s],ord=2,axis=(-2,-1))+cg[s]+above
        lc[s]=np.hypot(fg[s],cl[s])
        for i,t in enumerate(sample_times):
            den=chart.bval(D,t)**3
            if np.any(den<=0.):
                raise ArithmeticError("sampled Cayley time reached a nonpositive denominator")
            c_lc=mv(rg[s],chart.bval(CN,t))/den[...,None]
            c_fit=mv(rg[s],chart.bval(CG,t))/den[...,None]
            e_fit=chart.bval(extra,t)/den[...,None]
            matrix=np.zeros(c_fit.shape[:-1]+(3,3))
            matrix[..., :2,:2]=ag[s]
            matrix[..., :2,2]=-c_fit-e_fit
            matrix[..., 2,:2]=c_fit
            exact_lc[i,s]=np.hypot(fg[s],np.linalg.norm(c_lc,axis=-1))
            exact_fit[i,s]=np.linalg.norm(matrix,ord=2,axis=(-2,-1))
    def top(v):
        q=float(np.max(v))
        return q if np.isfinite(q) else None
    zones={"whole":np.ones(len(ref.x),bool),"core":abs(ref.x)<2.,
           "ring":(abs(ref.x)>=2.)&(abs(ref.x)<=5.8),"tips":abs(ref.x)>5.8}
    read={}
    for key,mask in zones.items():
        if np.any(mask):
            read[key]=dict(LC_round_Gauss=top(abs(fg[mask])),LC_all_time_Codazzi=top(cl[mask]),
                           LC_all_time_full_curvature=top(lc[mask]),fitted_all_time_Codazzi=top(cg[mask]),
                           fitted_all_time_full_curvature_upper=top(trial[mask]),fitted_metricity_e_upper=top(e_bound[mask]),
                           LC_curvature_identity_discrete=top(defect[mask]),mixed_tangent_discrete=top(mixing[mask]),
                           independent_Kg_from_connection_difference=top(second_check[mask]),
                           LC_full_sampled=[top(a[mask]) for a in exact_lc],fitted_full_sampled=[top(a[mask]) for a in exact_fit])
    f=top(lc)
    q=15*np.pi*r*f if f is not None else None
    notes.update(status="computed on actual spatial nodes",time_samples=list(sample_times),area_J0_range=[float(J0.min()),float(J0.max())],
                 same_metric_round_solder_singular_range=[mr,Mr],minimum_nodal_time_denominator_floor=float(np.min(Dmin)),
                 by_latitude=read,nodal_only_SO3_length_budget=q,
                 nodal_only_Y0_relative_Gram_budget=(float(4*q/(1-q)**2) if q is not None and q<1 and f<.25 else None))
    fields=dict(LC_minus_background=K,LC_gaussian_curvature=kg,LC_round_Gauss=fg,
                LC_all_time_round_Codazzi_bound=cl,LC_all_time_round_full_curvature_bound=lc,
                fitted_all_time_round_Codazzi_bound=cg,fitted_all_time_round_full_curvature_bound=trial,
                fitted_metricity_e_bound=e_bound,LC_curvature_identity_defect=defect,
                LC_independent_Kg_difference=second_check,LC_full_sampled=exact_lc,fitted_full_sampled=exact_fit)
    return notes,fields
