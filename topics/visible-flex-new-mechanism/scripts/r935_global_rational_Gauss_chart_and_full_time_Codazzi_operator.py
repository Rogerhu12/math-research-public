"""Algebraic fixed-determinant chart and its Codazzi derivative on a frozen material.

Arrays carry trailing 2-by-2 matrices in an orthonormal frame. The first
index of a spatial jet enumerates meridian and angular covariant derivatives,
each divided by the round isothermal factor sech(s). Thus all returned
Codazzi vectors are components per round area, including on polar bands.
No optimization or data acquisition runs on import.
"""
from math import comb

import numpy as np

import r935_solve_both_polar_Hopf_moments_in_the_actual_ring_isothermal_chart as hp


I2=np.eye(2)


def adj(a):
    return np.swapaxes(a,-1,-2)


def tr(a):
    return np.trace(a,axis1=-2,axis2=-1)


def pair(a,b):
    return np.sum(a*b,axis=(-2,-1))


def times(a,b):
    return a[...,None,None]*b


def sym(a):
    return a+adj(a)


def trace_free(a):
    return a-times(tr(a)/2,I2)


def det2(a):
    return a[...,0,0]*a[...,1,1]-a[...,0,1]*a[...,1,0]


def mv(a,v):
    return np.einsum("...ij,...j->...i",a,v,optimize=False)


def form_matrix(aa,ab,bb,tangent):
    # Columns of dX in the moving orthonormal frame are (a,0),(b,h).
    a,b,h=tangent
    m11=aa/a**2
    m12=(ab-a*b*m11)/(a*h)
    m22=(bb-b*b*m11-2*b*h*m12)/h**2
    return np.stack((np.stack((m11,m12),-1),np.stack((m12,m22),-1)),-2)


def ambient_gradient(L,Q,x):
    # Tangential projection of the Euclidean derivative of the intrinsic
    # lift is exactly the covariant derivative. The Cartesian lift is
    # smooth at a regular pole even when components of Q wind there.
    lift=Q@L@adj(Q)
    scale=np.cosh(x)[:,None,None,None]
    return np.stack([adj(Q)@v@Q*scale for v in (hp.dx(lift,x),hp.dq(lift))])


class Reference:
    def __init__(self,d,A,x):
        self.x=x
        self.A=A
        apply=lambda v:np.einsum("ij,...j->...i",A,v,optimize=False)
        T,V=apply(d["T"]),apply(d["V"])
        normal=np.cross(T,V)
        self.n=normal/np.linalg.norm(normal,axis=-1)[...,None]
        a=np.linalg.norm(T,axis=-1)
        e1=T/a[...,None]
        e2=np.cross(self.n,e1)
        self.Q=np.stack((e1,e2),axis=-1)
        b,h=np.sum(V*e1,axis=-1),np.sum(V*e2,axis=-1)
        self.tangent=(a,b,h)
        self.X=(T,V)
        co=np.cosh(x)[:,None]
        self.frames=np.stack((np.stack((a*co,np.zeros_like(a)),axis=-1),
                              np.stack((b*co,h*co),axis=-1)))
        e,f,g=d["E"],d["F"],d["G"]
        q=d["W"]*d["q0"]
        half=(2*(e*g-f*f)*d["H"]-(g-e)*q.real-2*f*q.imag)/(e+g)
        ntrans=np.einsum("ij,...j->...i",np.linalg.inv(A).T,d["N"],optimize=False)
        div=np.linalg.norm(ntrans,axis=-1)
        self.B=form_matrix((half+q.real)/div,-q.imag/div,(half-q.real)/div,self.tangent)
        self.dB=ambient_gradient(self.B,self.Q,x)
        self.base_codazzi=mv(self.dB[0],self.frames[1])-mv(self.dB[1],self.frames[0])

    def from_angular(self,wx,wp):
        dot=lambda u,v:np.sum(u*v,axis=-1)
        T,V=self.X
        a=dot(self.n,np.cross(wx,T))
        b=dot(self.n,np.cross(wx,V))
        c=dot(self.n,np.cross(wp,T))
        h=dot(self.n,np.cross(wp,V))
        L=form_matrix(a,(b+c)/2,h,self.tangent)
        torsion=np.max(abs(b-c)*np.cosh(self.x)[:,None]**2)
        return L,ambient_gradient(L,self.Q,self.x),float(torsion)

    def ambient_generator(self,C):
        H=adj(self.Q)@C@self.Q
        normal=mv(adj(self.Q),mv(C,self.n))
        # In the covariant derivative of C restricted to the tangent
        # planes, the two normal components of D_i e_a give these
        # positive terms since II_ia = <D_i e_a,n>.
        d=[]
        for v in self.frames:
            b=mv(self.B,v)
            d.append(sym(b[...,None]*normal[...,None,:]))
        return H,np.stack(d)

    def physical_angular(self,delta):
        omega=[]
        rho=1./np.cosh(self.x)[:,None,None]
        for col in self.frames:
            omega.append(-np.cross(self.n,mv(self.Q,mv(delta,col)))*rho)
        return tuple(omega)


class Chart:
    def __init__(self,B,dB,frames):
        self.B,self.dB,self.frames=B,dB,frames
        self.J=times(tr(B),I2)-B
        self.dJ=times(tr(dB),I2)-dB
        self.q=pair(B,B)
        self.dq=2*pair(B,dB)
        if np.min(self.q)<=0.:
            raise ValueError("the candidate reference has a rank-zero nodal shape operator")

    def horizontal(self,L,dL):
        # Project the whole jet onto cof(B)^perp, then apply the explicit
        # trace-free minimum-norm inverse of M*B+BM=E.
        a=pair(self.J,L)/self.q
        da=(pair(self.dJ,L)+pair(self.J,dL)-a*self.dq)/self.q
        E=L-times(a,self.J)
        dE=dL-times(da,self.J)-times(a,self.dJ)
        M=times(1./self.q,trace_free(self.B@E))
        dM=times(1./self.q,trace_free(self.dB@E+self.B@dE)-times(self.dq,M))
        return M,dM

    def codazzi(self,S):
        return mv(S[0],self.frames[1])-mv(S[1],self.frames[0])

    def at(self,M,dM):
        det=-tr(M@M)/2
        ddet=-tr(M@dM)
        D=1+det/4
        if np.min(D)<=1.e-9:
            raise ArithmeticError("real Cayley denominator is nonpositive or unresolved at a node")
        N=times(1-det/4,I2)+M
        T=times(1./D,N)
        dT=times(1./D,dM-times(ddet/4,I2+T))
        B=T.swapaxes(-1,-2)@self.B@T
        dB=sym(adj(dT)@self.B@T)+adj(T)@self.dB@T
        delta=B-self.B
        # Use d^nabla B_ref=0 for the analytic induced material. Also
        # report the independently differentiated absolute B residual.
        C=self.codazzi(dB-self.dB)
        return dict(M=M,dM=dM,D=D,ddet=ddet,T=T,dT=dT,B=B,delta=delta,C=C,
                    absolute_discrete_C=self.codazzi(dB),determinant_defect=det2(B)-det2(self.B))

    def variation(self,state,m,dm):
        M,dM,D,d,T,dT=(state[k] for k in ("M","dM","D","ddet","T","dT"))
        delta=-tr(M@m)
        ddelta=-tr(m@dM+M@dm)
        t=times(1./D,m-times(delta/4,I2+T))
        dt=times(1./D,dm-times(ddelta/4,I2+T)-times(d/4,t)-times(delta/4,dT))
        dB=sym(adj(dt)@self.B@T)+sym(adj(dT)@self.B@t)+sym(adj(t)@self.dB@T)
        return self.codazzi(dB),sym(adj(t)@self.B@T)

    def local_jacobian(self,state):
        # Independent symmetric L, nabla_s L, nabla_phi L with Frobenius
        # orthonormal slots (11,22,sqrt(2)*12). This gives the actual
        # two-row Frechet derivative, with the same array for its adjoint.
        H=np.array([[[1.,0.],[0.,0.]],[[0.,0.],[0.,1.]],
                    [[0.,1/np.sqrt(2.)],[1/np.sqrt(2.),0.]]])
        cols=[]
        for j in range(3):
            for h in H:
                v=np.zeros_like(self.B)
                dv=np.zeros_like(self.dB)
                if j==0:
                    v+=h
                else:
                    dv[j-1]+=h
                cols.append(self.variation(state,*self.horizontal(v,dv))[0])
        return np.stack(cols,axis=-1)


def convolution(a,b,op):
    """Bernstein coefficients of a bilinear product, including matrices."""
    m,n=len(a)-1,len(b)-1
    out=[]
    for k in range(m+n+1):
        value=None
        for i in range(max(0,k-n),min(k,m)+1):
            j=k-i
            part=(comb(m,i)*comb(n,j)/comb(m+n,k))*op(a[i],b[j])
            value=part if value is None else value+part
        out.append(value)
    return np.stack(out)


def raise_degree(a,new):
    n=len(a)-1
    if n>new:
        raise ValueError("cannot elevate Bernstein coefficients to lower degree")
    if n==new:
        return a
    return convolution(a,np.ones(new-n+1),lambda u,v:u*v)


def bval(a,t):
    n=len(a)-1
    w=np.array([comb(n,i)*(1.-t)**(n-i)*t**i for i in range(n+1)])
    return np.tensordot(w,a,axes=(0,0))


def bisect_bernstein(a):
    row=a
    left=[a[0]]
    right=[a[-1]]
    for _ in range(1,len(a)):
        row=(row[:-1]+row[1:])/2
        left.append(row[0])
        right.append(row[-1])
    return np.stack(left),np.stack(right[::-1])


def all_time_polynomials(chart,M,dM,common_connection=False):
    """Return D and D^3 times the true Codazzi residual.

    M has shape (degree+1, space...,2,2). dM has derivative slot first,
    then the Bernstein index. Spatial normalization matches Chart.codazzi.
    The absolute residual differs from the corresponding independent
    discrete formula exactly by the reference Codazzi diagnostic.
    """
    degree=len(M)-1
    if dM.shape[:2]!=(2,degree+1):
        raise ValueError("Bernstein spatial derivative axes disagree")
    mat=lambda a,b:a@b
    trace_prod=lambda a,b:tr(a@b)
    scalar=lambda a,b:a*b
    det=-convolution(M,M,trace_prod)/2
    D=1+det/4
    N=times(1-det/4,I2)+raise_degree(M,2*degree)
    dd=np.stack([-convolution(M,m,trace_prod)/4 for m in dM])
    dN=np.stack([raise_degree(m,2*degree)-times(v,I2) for m,v in zip(dM,dd,strict=True)])
    P=convolution(adj(N)@chart.B,N,mat)
    D2=convolution(D,D,scalar)
    delta=P-times(D2,chart.B)
    spatial=[]
    for i in range(2):
        B_i=chart.dB[i]
        gradient=sym(convolution(adj(dN[i])@chart.B,N,mat))+convolution(adj(N)@B_i,N,mat)
        spatial.append(gradient-times(D2,B_i)-times(2*convolution(D,dd[i],scalar),chart.B))
    cod=chart.codazzi(np.stack(spatial))
    full=convolution(D,cod,lambda a,b:a[...,None]*b)
    d0=convolution(dd[0],delta,times)
    d1=convolution(dd[1],delta,times)
    full-=2*(mv(d0,chart.frames[1])-mv(d1,chart.frames[0]))
    if common_connection:
        return D,full,convolution(D,P,times)
    return D,full


def envelope(D,C,depth):
    """Real-time convex-hull enclosure at the supplied material points.

    The arithmetic is binary floating point. For a formal certificate the
    same products, de Casteljau averages and bounds require outward balls.
    """
    def collect(d,c,k):
        if k==0:
            floor=np.min(d,axis=0)
            raw=np.max(np.linalg.norm(c,axis=-1),axis=0)
            upper=np.divide(raw,floor**3,out=np.full_like(raw,np.inf),where=floor>0)
            return floor,upper
        da,db=bisect_bernstein(d)
        ca,cb=bisect_bernstein(c)
        la,ua=collect(da,ca,k-1)
        lb,ub=collect(db,cb,k-1)
        return np.minimum(la,lb),np.maximum(ua,ub)
    return collect(D,C,depth)


def time_coefficients(degree):
    """Physical first derivative and endpoint are retained in the time fit."""
    if degree<3:
        raise ValueError("a nontrivial held-endpoint time fit needs degree at least three")
    z,w=np.polynomial.legendre.leggauss(2*degree+7)
    t=(z+1)/2
    W=np.sqrt(w)
    V=np.stack([comb(degree,i)*t**i*(1-t)**(degree-i) for i in range(degree+1)],axis=1)
    ref=np.stack([hp.time_functions(ti) for ti in t])
    coeff=np.zeros((degree+1,4))
    coeff[1,0]=1./degree
    coeff[-1]=hp.time_functions(1.)
    rhs=ref-V[:,1:2]*coeff[1]-V[:,-1:]*coeff[-1]
    coeff[2:-1]=np.linalg.lstsq(V[:,2:-1]*W[:,None],rhs*W[:,None],rcond=1.e-14)[0]
    probe=np.linspace(0.,1.,257)
    lost=np.max(abs(np.stack([bval(coeff,t)-hp.time_functions(t) for t in probe])),axis=0)
    return coeff,lost


def bernstein_seed(ref,wx,wp,degree):
    if wx.shape!=wp.shape or wx.shape[0]!=4 or wx.shape[1:-1]!=ref.B.shape[:-2]:
        raise ValueError("archived angular fields disagree with the actual transformed material")
    coeff,lost=time_coefficients(degree)
    fields=[ref.from_angular(a,b) for a,b in zip(wx,wp,strict=True)]
    archived_delta=np.stack([a for a,_,_ in fields])
    L=np.tensordot(coeff,archived_delta,axes=(1,0))
    dL=np.stack([np.tensordot(coeff,np.stack([d[i] for _,d,_ in fields]),axes=(1,0)) for i in range(2)])
    C=Chart(ref.B,ref.dB,ref.frames)
    converted=[C.horizontal(a,dL[:,j]) for j,a in enumerate(L)]
    return dict(M=np.stack([m for m,_ in converted]),dM=np.stack([d for _,d in converted],axis=1),
                basis=coeff,archived_delta=archived_delta,temporal_fit_max=lost,original_torsion=[a for _,_,a in fields])


def actual_source(old,cfg,ring,secant,hopf,affine,path):
    """Consume the real affine checkpoint and identity-checked old geometry.

    Rebuild only the coordinate map and initial analytic immersion needed
    at arbitrary material labels. No eigenmode, Hopf trace, common shape,
    or prior curvature field is recomputed.
    """
    import hashlib
    from r935_optimize_the_archived_full_connection_on_one_common_affine_material import affine as shape
    hit=hashlib.sha256(path.read_bytes()).hexdigest()
    found=[r for r in affine["levels"] if r.get("field_checkpoint",{}).get("sha256")==hit]
    if len(found)!=1:
        raise ValueError("new affine archive did not match one actual result row")
    last=found[0]
    origin=affine["initial"]
    src=[(l,r) for l in hopf["levels"] for r in l["loads"]
         if r.get("field_checkpoint",{}).get("sha256")==origin["source_field_sha256"]]
    if len(src)!=1 or hopf["fixed_parameters"]!=affine["frozen_parameters"]:
        raise ValueError("the archived common affine design is not on the recorded base ring")
    root=next(r for r in reversed(secant["targets"]) if r["readings"])
    if root["shape"]["fixed_parameters"]!=hopf["fixed_parameters"] or root["frozen_affine_material"]!=hopf["affine_material"]:
        raise ValueError("the static and released continuation disagree")
    if secant["eps"]!=ring["eps"] or secant["ray"]!=ring["ray"] or secant["center_columns"]!=ring["center_columns"]:
        raise ValueError("actual archived continuous inputs disagree")
    with np.load(path,allow_pickle=False) as v:
        wx,wp,x,p,A,K,y=(v[k] for k in ("wx","wp","x","phi","A","K","common_shape"))
    if np.max(abs(A-np.array(last["after"]["initial_affine_A"])))>2.e-14 or np.max(abs(K-shape(y)[0]))>2.e-14:
        raise ValueError("checkpoint and receipt have distinct transformed metrics")
    n,m,R,nx,na=src[0][0]["grid"]
    if wx.shape!=(4,nx,na,3) or wx.shape!=wp.shape or len(x)!=nx or len(p)!=na:
        raise ValueError("the new frame checkpoint lacks the real material grid")
    geo=hp.RingGeometry(old,cfg,ring,root)
    U=hp.UniformRing(geo,n,m,R)
    blank=np.zeros((n,m))
    U.native_seed=[blank]*4
    d=U.geometry(x,p)
    return U,d,Reference(d,A,x),x,p,wx,wp,dict(incoming_level=last["level"],official_state_sha256=hit,
        actual_A=A.tolist(),actual_K=K.tolist(),initial_diameter_upper=last["after"]["true_initial_diameter_upper"])


class Position:
    def __init__(self,U,d,ref,x,p,M,dM):
        from r935_optimize_the_archived_full_connection_on_one_common_affine_material import AffineU
        self.U=AffineU(U,ref.A)
        self.d=self.U.mapped(d)
        self.ref,self.x,self.p,self.M,self.dM=ref,x,p,M,dM
        self.chart=Chart(ref.B,ref.dB,ref.frames)

    def fields(self,c,t,load):
        state=self.chart.at(bval(self.M,t),np.stack([bval(v,t) for v in self.dM]))
        change=state["delta"]
        # Use the actual nonorthogonal coordinate columns. hp.transport
        # reconstructs the compatible angular connection from these three
        # second-form entries and the true metric inverse of A X.
        cols=self.ref.frames/np.cosh(self.x)[None,:,None,None]
        dot=lambda a,b:np.sum(a*b,axis=-1)
        a=dot(cols[0],mv(change,cols[0]))
        b=dot(cols[0],mv(change,cols[1]))
        c=dot(cols[1],mv(change,cols[1]))
        W=self.d["W"]
        return (a+c)/(2*W),(a-c-2j*b)/(2*W)

def complete_read(ref,seed,opt,state_out=None):
    """All-time rational numerator, physical determinant, and Jacobian checks.

    The returned enclosure covers continuous time at the supplied spatial
    nodes. The checks on a smaller spatial slice compare the analytic
    derivative with an independent symmetric difference and evaluate the
    same rational residual by Horner-free Bernstein evaluation.
    """
    M,dM=seed["M"],seed["dM"]
    n,p=ref.B.shape[:2]
    depth=int(opt.get("time_subdivisions",3))
    tile=max(1,int(opt.get("latitude_tile",4)))
    floor=np.empty((n,p))
    upper=np.empty_like(floor)
    difference=0.
    determinant=0.
    absolute=0.
    normal_projection=0.
    step_difference=0.
    # Separate time interpolation, removal of the original cofactor-normal
    # component, and nonlinear Cayley retraction. The archived second form
    # need not itself satisfy Gauss, so only the last stage is always
    # quadratic in the tangent input near zero.
    seed_times=(.23,.5,.57,1.)
    seed_names=("archived_delta_Frobenius","time_fit_change","removed_cofactor_normal",
                "Cayley_minus_tangent","Cayley_minus_archived","archived_abs_Gauss_defect")
    seed_errors=np.empty((len(seed_times),n,p,len(seed_names)))
    joint=bool(opt.get("common_connection",False))
    retain=joint and state_out is not None and opt.get("retain_time_polynomials",False)
    if retain:
        degree=len(M)-1
        for key,shape in (("D",(2*degree+1,n,p)),("C0num",(6*degree+1,n,p,2)),("DPb",(6*degree+1,n,p,2,2))):
            state_out[key]=np.empty(shape)
    if joint:
        gamma=np.empty((n,p,2,2,2))
        singular=np.empty((n,p,3))
        ranks=np.empty((n,p),dtype=int)
        remaining=np.empty((n,p))
        l2=np.empty((n,p,2))
    for lo in range(0,n,tile):
        s=slice(lo,min(lo+tile,n))
        ch=Chart(ref.B[s],ref.dB[:,s],ref.frames[:,s])
        m,dm=M[:,s],dM[:,:,s]
        if joint:
            D,C,DP=all_time_polynomials(ch,m,dm,common_connection=True)
            if retain:
                state_out["D"][:,s]=D
                state_out["C0num"][:,s]=C
                state_out["DPb"][:,s]=DP
            fitted=common_connection_projection(ch,D,C,DP,float(opt.get("connection_relative_cutoff",2.e-12)))
            gamma[s]=fitted["Gamma_difference"]
            singular[s]=fitted["singular"]
            ranks[s]=fitted["rank"]
            _,remaining[s]=envelope(D,fitted["numerator"],depth)
            l2[s,:,0]=fitted["original_squared_L2"]
            l2[s,:,1]=fitted["remaining_squared_L2"]
        else:
            D,C=all_time_polynomials(ch,m,dm)
        floor[s],upper[s]=envelope(D,C,depth)
        for it,t in enumerate(seed_times):
            b=bval(m,t)
            db=np.stack([bval(v,t) for v in dm])
            state=ch.at(b,db)
            archived=seed["archived_delta"][:,s]
            old=np.tensordot(hp.time_functions(t),archived,axes=(0,0))
            polynomial=np.tensordot(bval(seed["basis"],t),archived,axes=(0,0))
            removed=times(pair(ch.J,polynomial)/ch.q,ch.J)
            tangent_field=polynomial-removed
            errors=(old,polynomial-old,removed,state["delta"]-tangent_field,state["delta"]-old)
            seed_errors[it,s,...,:5]=np.stack([np.sqrt(pair(v,v)) for v in errors],axis=-1)
            seed_errors[it,s,...,5]=abs(det2(ch.B+old)-det2(ch.B))
            if t==.5:
                continue
            rec=bval(C,t)/bval(D,t)[...,None]**3
            difference=max(difference,float(np.max(np.linalg.norm(rec-state["C"],axis=-1))))
            determinant=max(determinant,float(np.max(abs(state["determinant_defect"]))))
            absolute=max(absolute,float(np.max(np.linalg.norm(state["absolute_discrete_C"],axis=-1))))
            if lo<=n//2<lo+tile and t==.57:
                h=np.linspace(.04,.13,p)[None,:,None,None]*np.array([[.3,.5],[.5,-.1]])
                v=np.broadcast_to(h,ch.B.shape)
                dv=np.stack((.31*v,-.22*v))
                m1,dm1=ch.horizontal(v,dv)
                tangent,bs=ch.variation(state,m1,dm1)
                normal_projection=float(np.max(abs(pair(times(tr(state["B"]),I2)-state["B"],bs))))
                ep=2.e-6
                plus=ch.at(b+ep*m1,db+ep*dm1)["C"]
                minus=ch.at(b-ep*m1,db-ep*dm1)["C"]
                step_difference=float(np.max(abs((plus-minus)/(2*ep)-tangent)))
    live=np.isfinite(upper)
    best=lambda mask:float(np.max(upper[mask])) if np.all(live[mask]) else None
    reading=dict(nodal_continuous_time_round_Codazzi=best(np.ones(n,dtype=bool)),
        core=best(abs(ref.x)<2.),ring=best((abs(ref.x)>=2.)&(abs(ref.x)<=5.8)),tips=best(abs(ref.x)>5.8),
        denominator_Bernstein_floor=float(np.min(floor)),time_bisections=depth,
        numerator_time_degree=6*(len(M)-1),time_fit_error=seed["temporal_fit_max"].tolist(),
        old_angular_torsion_coefficients=seed["original_torsion"],base_discrete_Codazzi=float(np.max(np.linalg.norm(ref.base_codazzi,axis=-1))),
        absolute_discrete_Codazzi_three_times=absolute,independent_chart_vs_Bernstein_max=difference,
        actual_determinant_error_three_times=determinant,shape_derivative_Gauss_tangency=normal_projection,
        analytic_Jac_vs_centered_difference=step_difference,minimum_reference_shape_norm=float(np.sqrt(np.min(pair(ref.B,ref.B)))),
        scope="full time, archived finite space, floating arithmetic")
    # The transformed material area density in (x,phi) is |T cross V|.
    # x and phi are uniform in the archived cylinder. The trapezoid
    # endpoint factors belong only to its two actual outer latitude rows.
    a,_,h=ref.tangent
    area=(a*h).copy()
    area[[0,-1]]*=.5
    bands={"whole":np.ones(n,dtype=bool),"core":abs(ref.x)<2.,
           "ring":(abs(ref.x)>=2.)&(abs(ref.x)<=5.8),"tips":abs(ref.x)>5.8}
    comparison=[]
    for it,t in enumerate(seed_times):
        row={"time":t}
        for name,mask in bands.items():
            if not np.any(mask):
                continue
            w=area[mask]
            values=seed_errors[it,mask]
            row[name]={"max":np.max(values,axis=(0,1)).tolist(),
                       "physical_area_rms":np.sqrt(np.sum(w[...,None]*values**2,axis=(0,1))/np.sum(w)).tolist()}
        comparison.append(row)
    reading["archived_vs_Cayley_second_form"]={"components":list(seed_names),"rows":comparison,
        "area_measure":"trapezoid on the actual archived cylinder for the fixed A-transformed metric"}
    if state_out is not None:
        state_out.update(denominator_floor=floor,Codazzi_upper=upper)
        if joint:
            state_out.update(Gamma=gamma,common_Codazzi_upper=remaining,
                             connection_rank=ranks,connection_singular_values=singular)
    if joint:
        ix=np.linalg.norm(singular,axis=-1)>0.
        svratio=np.divide(singular[...,1],singular[...,0],out=np.zeros_like(floor),where=ix)
        rd=dict(rank_histogram=np.bincount(ranks.ravel(),minlength=3).tolist(),
                singular_second_to_first_quantiles=np.quantile(svratio,[0.,.1,.5,.9,1.]).tolist(),
                third_structural_null_roundoff=float(np.max(singular[...,2])),
                equal_node_original_and_remaining_numerator_L2=np.sqrt(np.mean(l2,axis=(0,1))).tolist(),
                fitted_nodal_all_time_Codazzi=float(np.max(remaining)) if np.all(np.isfinite(remaining)) else None,
                actual_metricity=common_metricity_read(ref,gamma,float(opt.get("metricity_safe_h",.08)),opt,state_out))
        reading["shared_torsion_free_projection"]=rd
    return reading

def common_connection_projection(chart,D,numerator,DP,cutoff=2.e-12):
    """Best unconstrained common torsion-free correction at each material point.

    The initial b0 is kept Codazzi exactly. The physical time L2 products
    of the polynomial numerator are integrated by a degree-exact Gaussian
    rule before the two-column solve. The computed norm is diagnostic
    when the spatial input or rank is unresolved; no interval rank or
    metric compatibility is inferred. D is retained for a holdout envelope.
    """
    degree=len(numerator)-1
    t,w=np.polynomial.legendre.leggauss(degree+1)
    t=(t+1)/2
    V=np.stack([comb(degree,k)*t**k*(1-t)**(degree-k) for k in range(degree+1)],axis=1)
    V*=np.sqrt(w/2)[:,None]
    coord=lambda b:np.stack((b[...,0,0],np.sqrt(2.)*b[...,0,1],b[...,1,1]),axis=-1)
    init=coord(chart.B)
    full=coord(DP)
    z=full-(np.sum(full*init,axis=-1)/chart.q)[...,None]*init
    x,y=chart.frames
    area=x[...,0]*y[...,1]-x[...,1]*y[...,0]
    if np.any(area<=0.):
        raise ArithmeticError("the normalized material columns lost positive orientation")
    target=numerator/area[None,...,None]
    a=np.einsum("kn,n...j->...kj",V,z,optimize=True)
    b=np.einsum("kn,n...j->...kj",V,target,optimize=True)
    u,sv,vh=np.linalg.svd(a,full_matrices=False)
    # The true third singular value is zero by the exact initial row.
    # Keep its measured relative size as a diagnostic, even when the
    # first two temporal directions nearly coincide.
    good=sv>cutoff*sv[...,:1]
    good[...,2]=False
    inv=np.divide(1.,sv,out=np.zeros_like(sv),where=good)
    coef=(adj(vh)*inv[...,None,:])@(adj(u)@b)
    pin=np.einsum("...i,...ij->...j",init,coef,optimize=False)
    coef-=init[...,None]*pin[...,None,:]/chart.q[...,None,None]
    same=np.einsum("k...i,...ij->k...j",full,coef,optimize=True)*area[None,...,None]
    residual=numerator-same
    # r vectors multiply ordinary entries (a,h,c). The orthonormal
    # off-diagonal slot was sqrt(2)*h, so undo this scale exactly once.
    r=adj(coef).copy()
    r[...,1]*=np.sqrt(2.)
    G=np.zeros(chart.B.shape[:-2]+(2,2,2))
    G[...,0,0,1]=G[...,0,1,0]=-r[...,0,0]
    G[...,1,0,0]=r[...,0,2]
    G[...,1,1,0]=G[...,1,0,1]=r[...,1,2]
    G[...,0,1,1]=-r[...,1,0]
    G[...,0,0,0]=r[...,0,1]+r[...,1,2]
    G[...,1,1,1]=-r[...,0,0]-r[...,1,1]
    gauss=lambda v:np.einsum("kn,n...j->...kj",V,v,optimize=True)
    return dict(numerator=residual,Gamma_difference=G,singular=sv,rank=np.sum(good,axis=-1),
                original_squared_L2=np.sum(gauss(numerator)**2,axis=(-2,-1)),
                remaining_squared_L2=np.sum(gauss(residual)**2,axis=(-2,-1)),denominator=D)

def normalized_to_frame(der,cols):
    a,b,h=cols[0,...,0],cols[1,...,0],cols[1,...,1]
    rank=der[0].ndim-a.ndim
    shape=a.shape+(1,)*rank
    one=der[0]/a.reshape(shape)
    two=(der[1]-b.reshape(shape)*one)/h.reshape(shape)
    return one,two


def common_metricity_read(ref,G,cut=.08,opt=None,state_out=None):
    """Test the differential metrizability identities for one fitted field.

    This does not assert existence of a common metric. The rank-selected
    field may fail to extend smoothly. The most direct checks avoid
    division by the fixed Gaussian determinant h anywhere.
    """
    h=det2(ref.B)
    eps=np.array([[0.,1.],[-1.,0.]])
    Q=ref.Q
    ambient=np.einsum("...ak,...kij,...bi,...cj->...abc",Q,G,Q,Q,optimize=True)
    deltas=[]
    co=np.cosh(ref.x)[:,None,None,None,None]
    for d in (hp.dx(ambient,ref.x),hp.dq(ambient)):
        deltas.append(np.einsum("...ak,...abc,...bi,...cj->...kij",Q,d*co,Q,Q,optimize=True))
    d1,d2=normalized_to_frame(np.stack(deltas),ref.frames)
    g1,g2=G[..., :,0,:],G[..., :,1,:]
    R=times(h,eps)+d1[..., :,1,:]-d2[..., :,0,:]+g1@g2-g2@g1
    P=-R@eps
    if state_out is not None:
        state_out.update(P=P,h=h)
    grad=normalized_to_frame(ambient_gradient(P,Q,ref.x),ref.frames)
    J=times(tr(ref.B),I2)-ref.B
    dh=normalized_to_frame(pair(J,ref.dB),ref.frames)
    cov=[dg+a@P+P@adj(a) for dg,a in zip(grad,(g1,g2),strict=True)]
    metricity=np.stack([times(h,dg)-times(dv,P) for dg,dv in zip(cov,dh,strict=True)])
    mn=lambda v:np.sqrt(np.sum(v*v,axis=(-2,-1)))
    quant=lambda v:np.quantile(v,[0.,.1,.5,.9,.99,1.]).tolist()
    bulk=abs(h)>cut
    symm=P-adj(P)
    doc=dict(nondivision_metricity_spatial_norm_quantiles=quant(np.sqrt(np.sum(mn(metricity)**2,axis=0))),
             torsion_free_correction_norm_quantiles=quant(np.sqrt(np.sum(G**2,axis=(-3,-2,-1)))),
             antisymmetric_forced_numerator_quantiles=quant(mn(symm)),curvature_trace_quantiles=quant(abs(tr(R))),
             minimum_abs_h_for_quotient=float(cut),safe_fraction=float(np.mean(bulk)))
    if np.any(bulk):
        V=P[bulk]/h[bulk,None,None]
        lam=np.linalg.eigvalsh((V+adj(V))/2)
        doc.update(positive_symmetric_part_fraction=float(np.mean(np.min(lam,axis=1)>0.)),
                   forced_inverse_symmetric_eigenvalue_min_quantiles=quant(lam[:,0]),
                   forced_inverse_symmetric_eigenvalue_max_quantiles=quant(lam[:,1]),
                   quotient_antisymmetry_max=float(np.max(mn(V-adj(V)))))
    crossings=(h[:-1]*h[1:]<=0.)&(h[:-1]!=h[1:])
    ix,ip=np.nonzero(crossings)
    if len(ix):
        # R vanishes at an actual parabolic point. Interpolate the ambient
        # representation to avoid subtracting inconsistent tangent frames.
        raw=Q@R@adj(Q)
        f=h[ix,ip]/(h[ix,ip]-h[ix+1,ip])
        near=raw[ix,ip]*(1-f[:,None,None])+raw[ix+1,ip]*f[:,None,None]
        doc.update(meridian_crossing_count=len(ix),interpolated_parabolic_curvature_norm_quantiles=quant(mn(near)))
    if opt and opt.get("recover_elliptic",False):
        from r935_positive_common_metric_recovery_by_one_global_elliptic_operator import solve_common_elliptic
        levels,coeff=solve_common_elliptic(ref,G,P,opt)
        doc["elliptic_inverse_metric"]=levels
        doc["elliptic_G_coefficients"]=[v.tolist() for v in coeff]
    return doc
