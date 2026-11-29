"""The complete analytic shoulder and the exact rotational realization of the deep cap.

All data are on the fixed binary_source_lift material in R858. Potential turning
points and rotation obstructions are reported separately from the marked
nonaxisymmetric inner Goursat evolution. Only the connected component actually
attached to the deep exterior is developed.
"""
from fractions import Fraction as F
from r871_enneper_interval_equations import DEN,I,val,union
from r874_original_shoulder_coefficients import TEN,J,jet,bpoly,exp_i,original_ten
from r874_certified_first_parabolic_circle import raw


def clip(x,y):
    return x.meet(y)


def exterior_coefficients(ten,kernel,a,b):
    """Right-end reversed controls; literal endpoint jets, with the same polynomial."""
    t0,L,alpha,hs,ds,anti,amp=kernel
    if not 0<=a<=b<=t0:
        raise ValueError("outside the analytic central meridian")
    t=J.var(union(a,b))
    # e is the distance to the exterior polynomial knot in its argument.
    z=1-t/t0
    near=z*(1-z)
    h=bpoly(hs[::-1],z)+(near*near*near)*amp
    prim=z*z*z*z*(F(1,4)+z*(F(-3,5)+z*(F(1,2)-z/7)))
    rc=[val(0)]
    for c in hs[::-1]:
        rc.append(rc[-1]+c*F(t0,6))
    e=bpoly(rc,z)+prim*t0*amp
    x=e/L
    D=bpoly(ds[::-1],x)
    w=t*(1-t)
    # 1-smooth(1-z)=smooth(z) including all radial derivatives.
    envelope=64*alpha*w*w*w*z*z*z*(10+z*(-15+6*z))
    T=2*t-1
    ch=[jet(1),T]
    for _ in range(3):
        ch.append(2*T*ch[-1]-ch[-2])
    lv=[envelope*sum(c*p for c,p in zip(group,ch)) for group in (ten[:5],ten[5:])]
    m=h*lv[0].exp()
    rad=D*lv[1].exp()
    B=lv[1]
    # Factoring h out of the quotient preserves the very small, strictly
    # positive endpoint gap 1-U. rd is the derivative in *inward*-reversed
    # argument, so ds[k+1]-ds[k] stays in increasing physical arclength.
    rd=bpoly([5*(ds[i+1]-ds[i])/L for i in reversed(range(5))],x)
    db=J([k*B.c[k] for k in range(1,5)]+[val(0)])
    U=(rd+D*db/h)*(B-lv[0]).exp()
    ut=U.c[1]
    A=ut/m.c[0]
    at=(2*U.c[2]-A*m.c[1])/m.c[0]
    return m.c[0],rad.c[0],U.c[0],A,ut,at,2*U.c[2],m.c[1]


def endpoint(kernel,ten,t):
    row=list(exterior_coefficients(ten,kernel,t,t))
    t0,L,alpha,hs,ds,anti,amp=kernel
    if t==t0:
        c=F(1,512)
        sim=F.from_float(1.02)/F.from_float(.22)
        norm=val(1+(c**4/2)**2).sqrt()
        m=norm*(sim*c/(1-t0))
        U=1/norm
        A=val((c**4/2)*(2*c**3)/sim)/norm.sq().sq()
        for i,y in enumerate((m,val(F.from_float(1.02)-sim*c),U,A,m*A)):
            row[i]=clip(row[i],y)
    return row


def partition(original,once,controls,max_depth=52,target=F(1,2**30),bins=64):
    ten=original_ten(original)
    kernel=(*[F(v) for v in controls["literals"]],
            *[list(map(raw,controls[k])) for k in ("h","d","anti")],raw(controls["amplitude"]))
    t0=kernel[0]
    def point(t):
        return [raw(z) for z in once("central_sided_exact_point",[TEN,str(t)],
                                    lambda:[x.pack() for x in endpoint(kernel,ten,t)])]
    def cell(a,b):
        def pay():
            try:
                m,d,u,A,ut,at,utt,mt=exterior_coefficients(ten,kernel,a,b)
                p=point(b)
                delta=union(a-b,0)
                # Endpoint Taylor forms share the same true U,A as the raw
                # full-cell enclosure. The signed gap is never inferred from
                # rounding sqrt(1+W^2) down to 1.
                u=clip(u,p[2]+delta*(p[4]+delta*utt/2))
                A=clip(A,p[3]+delta*at)
                return {"ok":True,"jets":[x.pack() for x in (m,d,u,A,ut,at,utt,mt)]}
            except ArithmeticError as exc:
                return {"ok":False,"error":str(exc)}
        return once("central_joint_interval_jet",[TEN,str(a),str(b)],pay)
    def sign(v):
        return 1 if v.lo>0 else (-1 if v.hi<0 else 0)
    def classify(a,b,lo,hi,der):
        si=sign(lo)
        if si:
            return {"sign":si}
        sd=sign(der)
        if not sd:
            return None
        pl,pr=hi()
        if sign(pl)!=0 and sign(pl)==sign(pr):
            return {"sign":sign(pl),"monotone_endpoint_proof":True}
        if b-a<=target and sign(pl)*sign(pr)==-1:
            return {"sign":0,"unique_root":True,"derivative_sign":sd,
                    "left":pl.pack(),"right":pr.pack()}
        return None
    covers=[]
    for i in range(bins-1,-1,-1):
        stack=[(t0*i/bins,t0*(i+1)/bins,0)]
        while stack:
            a,b,n=stack.pop()
            zz=cell(a,b)
            status=None
            if zz["ok"]:
                m,d,u,A,ut,at,utt,mt=map(raw,zz["jets"])
                if m.lo>0 and d.lo>0:
                    tests=[(A,lambda:(point(a)[3],point(b)[3]),at),
                           (u-1,lambda:(point(a)[2]-1,point(b)[2]-1),ut),
                           (u+1,lambda:(point(a)[2]+1,point(b)[2]+1),ut)]
                    status=[classify(a,b,box,ends,der) for box,ends,der in tests]
            if status is not None and all(v is not None for v in status):
                covers.append([str(a),str(b),status])
            elif n>=max_depth:
                covers.append([str(a),str(b),status if status is not None else [None]*3])
            else:
                mid=(a+b)/2
                stack.extend([(a,mid,n+1),(mid,b,n+1)])
    return covers


def rotating_prefix(cover,read,once,anchor):
    """Develop all adjoining *certified* true subintervals from outer to inner."""
    z0=raw(anchor)
    rows=[]
    for sa,sb,signs in cover:
        if not signs[1] or not signs[2] or signs[1]["sign"]!=-1 or signs[2]["sign"]!=1:
            return {"outer_six":rows,"first_uncovered":[sa,sb,signs],"inner_z_anchor":z0.pack()}
        def make():
            z=read("central_joint_interval_jet",[TEN,sa,sb])
            m,R,U,A,ut,At,utt,mt=map(raw,z["jets"])
            if U.hi>=DEN or U.lo<=-DEN:
                # Either slope barrier can have been certified from monotone
                # endpoint signs. Use the same endpoint proof on the sqrt input.
                def endpoint_u(t):
                    return raw(read("central_sided_exact_point",[TEN,t])[2])
                U=clip(U,union(endpoint_u(sa),endpoint_u(sb)))
            v=((1-U)*(1+U)).sqrt()
            dz=val(F(sb)-F(sa))*m*v
            k1=-A/v
            k2=v/R
            # The coefficient pairs are radial, vertical. Multiplication by
            # e_r or e_phi gives all true physical Cartesian terms over S^1.
            return {"arclength_first":[U.pack(),v.pack()],
                    "arclength_second":[A.pack(),(-U*A/v).pack()],
                    "original_t_first":[(m*U).pack(),(m*v).pack()],
                    "original_t_second":[(mt*U+m.sq()*A).pack(),(mt*v-m.sq()*U*A/v).pack()],
                    "original_t_phi_ephi":(m*U).pack(),
                    "angular_first_ephi":R.pack(),"mixed_ephi":U.pack(),
                    "angular_second_er":(-R).pack(),"radius":R.pack(),
                    "curvatures":[k1.pack(),k2.pack()],"positive_height_increment":dz.pack(),
                    "z_in_cell":union(z0-dz,z0).pack(),"z_at_inner_edge":(z0-dz).pack()}
        result=once("outer_rotational_six_and_height_increment",[TEN,sa,sb,z0.pack()],make)
        z0=raw(result["z_at_inner_edge"])
        rows.append([sa,sb,result])
    return {"outer_six":rows,"first_uncovered":None,"inner_z_anchor":z0.pack()}
