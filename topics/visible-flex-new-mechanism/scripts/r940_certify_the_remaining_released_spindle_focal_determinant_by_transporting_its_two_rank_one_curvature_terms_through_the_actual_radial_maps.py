"""Enclose the actual focal determinants with the rank-one terms of the horizontal shape operator kept symbolic."""
import json,time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r939_certify_the_unresolved_initial_spindle_cells_between_four_released_shoulders_using_centered_differences_of_all_fifteen_actual_sections as middle
import r939_enclose_the_full_spindle_support_polygon_and_the_signed_radial_curvature_pencils_on_the_remaining_initial_geometry as sharp
p,phys,centered,transform,I,one=middle.p,middle.phys,middle.centered,middle.transform,middle.I,middle.one
effective_weights=middle.effective_weights
intersection=centered.intersection
dot,vector,scale=transform.dot,transform.vector,transform.scale

def horizontal(state,budget,width):
    X,P,N,II=state;r=(X[:,0].sq()+X[:,1].sq()).sqrt();z=X[:,2]
    # In the complete belt the horizontal radius is bounded away from zero.
    ur=vector(X[:,0]/r,X[:,1]/r,0);ut=vector(-ur[:,1],ur[:,0],0)
    inverse=I(1)/(budget.sq()-z.sq()).sqrt()
    qz=z*inverse*inverse.sq();qzz=inverse*inverse.sq()+3*z.sq()*inverse*inverse.sq().sq()
    v,d,dd=scale(r*inverse,width)
    def first(T):
        return inverse*dot(ur,T)+r*qz*T[:,2]
    def D(T):
        delta=d*first(T)
        return vector(v*T[:,0]+delta*X[:,0],v*T[:,1]+delta*X[:,1],T[:,2])
    def H(T,U):
        lT=first(T);lU=first(U)
        l2=inverse*dot(ut,T)*dot(ut,U)/r+qz*(dot(ur,T)*U[:,2]+dot(ur,U)*T[:,2])+r*qzz*T[:,2]*U[:,2]
        ds=dd*lT*lU+d*l2
        return vector(ds*X[:,0]+d*(lT*U[:,0]+lU*T[:,0]),ds*X[:,1]+d*(lT*U[:,1]+lU*T[:,1]),0)
    Y=vector(v*X[:,0],v*X[:,1],z)
    dst=transform.change(X,P,N,II,Y,D,H)
    return dst,dot(dst[2],D(N))


def radial(state,start,width,slope):
    X,P,N,II=state;r=magnitude(X);e=X/r[:,None]
    z=(r-start)/width
    t=I(np.clip(z.l,0,1),np.clip(z.h,0,1));t2=t.sq()
    delta=I(1)-slope
    above=z.l>=1;below=z.h<=0
    # The quintic smoothstep has primitive 5t^4/2 - 3t^5 + t^6 on [0,1].
    p=t2.sq()*(I(5)/2-3*t+t2)
    f=start+width*(t-delta*p)
    fp=I(1)-delta*t*t2*(I(10)-15*t+6*t2)
    fpp=-delta*30*t2*(I(1)-t).sq()/width
    far=start+width*(I(1)+slope)/2+slope*(r-start-width)
    l=(z.l<=0)&(~below);h=(z.h>=1)&(~above)
    f=where(l,union(f,r),f);fp=where(l,union(fp,I(1)),fp);fpp=where(l,union(fpp,I(0)),fpp)
    f=where(h,union(f,far),f);fp=where(h,union(fp,slope),fp);fpp=where(h,union(fpp,I(0)),fpp)
    f=where(below,r,where(above,far,f));fp=where(below,1,where(above,slope,fp));fpp=where(below|above,0,fpp)
    b=f/r;bp=(fp-b)/r;bpp=(fpp-2*bp)/r
    # On the inner domain use exact scalar identity coefficients, including at the seam.
    b=where(below,1,b);bp=where(below,0,bp);bpp=where(below,0,bpp)
    def D(T):
        return T*b[:,None]+X*(bp*dot(e,T))[:,None]
    def H(T,U):
        a=dot(e,T);c=dot(e,U)
        radial2=bpp*a*c+bp*(dot(T,U)-a*c)/r
        return X*radial2[:,None]+(T*c[:,None]+U*a[:,None])*bp[:,None]
    return change(X,P,N,II,X*b[:,None],D,H)



def bounded_displacement(state,components,budget,width,gram,square,dots):
    X,P,N,II=state
    C,Cb,Cbb,Cz,Czb,Czz=components
    R=(X[:,0].sq()+X[:,1].sq()).sqrt();er=transform.vector(X[:,0]/R,X[:,1]/R,0);et=transform.vector(-er[:,1],er[:,0],0)
    rho=square.sqrt();n=X/rho[:,None]
    t=(budget-rho)/width;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
    gate=t.sq()*t*(10+t*(-15+6*t));gate=I(np.maximum(0,gate.l),np.minimum(1,gate.h))
    gp=-30*t.sq()*(one-t).sq()/width;gpp=60*t*(one-t)*(one-2*t)/width.sq()
    def entries(V):
        return V[:,2],transform.dot(et,V)/R,transform.dot(er,V),transform.dot(n,V)
    def DC(V,parts):
        z,a,_,_=parts;return Cz*z[:,None]+Cb*a[:,None]
    def D(V):
        ps=entries(V)
        return V+gate[:,None]*DC(V,ps)+(gp*ps[3])[:,None]*C
    def H(V,W):
        pv,pw=entries(V),entries(W);z,a,ur,sv=pv;w,b,wr,sw=pw
        h=Czz*(z*w)[:,None]+Czb*(z*b+a*w)[:,None]+Cbb*(a*b)[:,None]-Cb*((ur*b+wr*a)/R)[:,None]
        vR=(transform.dot(V,W)-sv*sw)/rho
        return gate[:,None]*h+gp[:,None]*(sv[:,None]*DC(W,pw)+sw[:,None]*DC(V,pv))+(gpp*sv*sw+gp*vR)[:,None]*C
    # Separate the identity from dPhi. Cofactors of I+d are the sum of identity, its first variation, and cof(d).
    def E(V):
        w=entries(V)
        return gate[:,None]*DC(V,w)+(gp*w[3])[:,None]*C
    point_count=len(X.l)
    axes=[I(np.broadcast_to(v,(point_count,3))) for v in np.eye(3)]
    d0,d1,d2=[E(v) for v in axes]
    tr=d0[:,0]+d1[:,1]+d2[:,2]
    crosses=[transform.cross(d1,d2),transform.cross(d2,d0),transform.cross(d0,d1)]
    second=sum((v[:,None]*u for v,u in zip((N[:,0],N[:,1],N[:,2]),crosses)),I(0))
    transposed=transform.vector(transform.dot(N,d0),transform.dot(N,d1),transform.dot(N,d2))
    diff=tr[:,None]*N-transposed+second
    l2=one+2*transform.dot(N,diff)+diff[:,0].sq()+diff[:,1].sq()+diff[:,2].sq()
    # The exact complete BallField audit of these same 140 triples gives
    # ||D(Phi-Id)|| < .042473; hence all singular values lie in [1-L,1+L].
    # This lower bound is independent of the interval width of the input normal.
    L=p.bound(Q(42473,1000000));slo=(one-L).sq();shi=(one+L).sq()
    l2=intersection(l2,I(slo.sq().l,shi.sq().h))
    length=l2.sqrt()
    det=one+tr+crosses[0][:,0]+crosses[1][:,1]+crosses[2][:,2]+transform.dot(d0,crosses[0])
    det=intersection(det,I((slo*(one-L)).l,(shi*(one+L)).h))
    NN=(N+diff)/length[:,None];gamma=det/length
    dz=[E(v) for v in P];PP=[a+b for a,b in zip(P,dz)];G=[];K=[]
    for i,(j,k) in enumerate(((0,0),(0,1),(1,1))):
        G.append(gram[i]+transform.dot(P[j],dz[k])+transform.dot(P[k],dz[j])+transform.dot(dz[j],dz[k]))
        K.append(gamma*II[i]-transform.dot(NN,H(P[j],P[k])))
    offset=gate[:,None]*C;Y=X+offset
    before=square.sqrt();square=square+2*transform.dot(X,offset)+sum((offset[:,i].sq() for i in range(3)),I(0))
    shift=p.bound(Q(725,1000000));rlo=before-shift;rhi=before+shift
    square=intersection(square,I(np.maximum(0,rlo.l),rhi.h).sq())
    mixed=[d+transform.dot(v,offset)+transform.dot(delta,Y) for v,delta,d in zip(P,dz,dots[:2])]
    mixed.append((dots[2]+transform.dot(N,offset)+transform.dot(diff,Y))/length)
    return (Y,PP,NN,K),G,square,mixed,gamma


def radial_frame(state,start,width,slope,upper=None,gram=None,square=None,dots=None):
    """Exact positive radial differential and normal curvature transfer on any regular tangent frame."""
    X,P,N,II=state;R=square.sqrt() if square is not None else transform.magnitude(X)
    if upper is not None:R=I(R.l,np.minimum(R.h,upper.h))
    if np.any(R.l>R.h):raise ArithmeticError('Independent radius enclosures disagree')
    if np.all(R.h<=start.l):return state,gram,one
    def law(x):
        t=(x-start)/width;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
        # This is the integral of the quintic smoothstep followed by its constant value beyond the switch.
        d=(x-start-width)/width;positive=I(np.maximum(0,d.l),np.maximum(0,d.h))
        f=x-(one-slope)*width*(t.sq().sq()*(I(5)/2-3*t+t.sq())+positive)
        l=one-(one-slope)*t*t.sq()*(10+t*(-15+6*t))
        return f/x,l
    ml,ll=law(I(R.l));mr,lr=law(I(R.h))
    m=I(np.maximum(slope.l,mr.l),np.minimum(1,ml.h));l=I(np.maximum(slope.l,lr.l),np.minimum(1,ll.h))
    dead=R.h<=start.l
    m=transform.where(dead,one,m);l=transform.where(dead,one,l)
    t=(R-start)/width;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
    g0=I(t.l)*(one-I(t.l));g1=I(t.h)*(one-I(t.h));top=np.where((t.l<=.5)&(t.h>=.5),.25,np.maximum(g0.h,g1.h))
    tp=I(np.maximum(0,np.minimum(g0.l,g1.l)),top)
    dd=-30*(one-slope)*tp.sq()/width
    mp=(l-m)/R;mp=I(mp.l,np.minimum(0,mp.h))
    q=m/l;q=transform.where(dead,one,I(np.maximum(1,q.l),q.h))
    e=X/R[:,None];nu=(dots[2]/R if dots is not None else transform.dot(e,N))
    a=(one+(q.sq()-one)*nu.sq()).sqrt()
    NN=(N+e*((q-one)*nu)[:,None])/a[:,None]
    tangent=([v/R for v in dots[:2]] if dots is not None else [transform.dot(v,e) for v in P])
    PP=[m[:,None]*v+((l-m)*ell)[:,None]*e for v,ell in zip(P,tangent)]
    curv=[]
    for (i,j),K in zip(((0,0),(0,1),(1,1)),II):
        gij=gram[len(curv)]
        curv.append((m*K-nu*(q*mp*gij+(q*dd-(q+2)*mp)*tangent[i]*tangent[j]))/a)
    G=[m.sq()*g+(l.sq()-m.sq())*tangent[i]*tangent[j] for (i,j),g in zip(((0,0),(0,1),(1,1)),gram)]
    return (m[:,None]*X,PP,NN,curv),G,m/a




def determinant_margins(state,gram,alpha,H,r,theta):
    """The current stored II contains only the accumulated ambient second derivative terms."""
    h,pz,k,hp,b,rho=H
    a=(one+pz.sq()).sqrt()
    # The initial actual II in the orthonormal frame is u u^T / (a rho) - k e2 e2^T / a^3.
    slope=-b/a
    out=[]
    for sign in (-1,1):
        t=sign*r*alpha/(a*rho)
        z=-sign*r*alpha*k/(a*a.sq())
        E,F,G=[v+sign*r*bend for v,bend in zip(gram,state[3])]
        first=E+t
        off=F+t*slope
        last=G+z+t*slope.sq()
        entries=first*last-off.sq()
        direct=(E*G-F.sq())+t*(G-2*slope*F+slope.sq()*E)+z*first
        grouped=first*(G+z)+t*(slope.sq()*E-2*slope*F)-F.sq()
        # Expand about the identity tangential Gram. This retains both cancellations when t or z approaches -1.
        dE=E-one;dG=G-one
        about_identity=(one+t)*(one+z)+t*slope.sq()+dE*(one+z+t*slope.sq())+dG*(one+t)-2*F*t*slope+dE*dG-F.sq()
        out.extend((first,intersection(intersection(entries,direct),intersection(grouped,about_identity))))
    X,P,N,_=state;center=X-r*N
    A,B,C,D,fx,fy=map(I,theta)
    flow=N[:,0]*(A*center[:,0]+B*center[:,1]-fx)+N[:,1]*(B*center[:,0]+C*center[:,1]-fy)+N[:,2]*D*center[:,2]
    return out+[flow]

def section_margins(z, H, trig, radius2, tensor, left, right, budget, cut, radial_min, op, theta):
    state = transform.start_state(z, H, *trig[1])
    zero=I(np.zeros(len(H[0].l)))
    state=(*state[:3],[zero,zero,zero])
    alpha=I(np.ones(len(H[0].l)))
    h, pz, _, hp, _, _ = H
    rr = h.sq() + hp.sq()
    rr = I(rr.l, np.minimum(rr.h, radius2.h))
    if np.any(rr.l > rr.h):
        raise ArithmeticError("Inconsistent support and radius enclosures")
    gauge = ((one-I(op["width"])) / (one+I(op["width"]))).sq() * (I(op["budget"]).sq()-z.sq()) - rr
    active = np.flatnonzero(gauge.l <= 0)
    size = len(h.l)
    gram = [I(np.ones(size)), I(np.zeros(size)), I(np.ones(size))]
    a = (one + pz.sq()).sqrt()
    R2 = rr + z.sq()
    dots = [hp, (h*pz+z)/a, (h-z*pz)/a]
    if len(active):
        S,gamma = horizontal(phys.take(state, active), I(op["budget"]), I(op["width"]))
        state = phys.insert(state, active, S)
        def put(x, new):
            low, high = x.l.copy(), x.h.copy()
            low[active], high[active] = new.l, new.h
            return I(low, high)
        alpha = put(alpha,gamma)
        X, T, N, _ = S
        R2 = put(R2, sum((X[:,j].sq() for j in range(3)), I(0)))
        dots = [put(v, transform.dot(col, X)) for v, col in zip(dots, [*T,N])]
        gram = [put(v, transform.dot(T[i], T[j])) for v,(i,j) in zip(gram, ((0,0),(0,1),(1,1)))]
    if tensor.lo < right and left < tensor.hi:
        if not tensor.lo <= left <= right <= tensor.hi:
            raise ArithmeticError("An ambient spline breakpoint was not split")
        X = state[0]
        if np.any((X[:,0].sq()+X[:,1].sq()).sqrt().l <= radial_min):
            raise ArithmeticError("The ambient bearing meets its cutoff")
        C = tensor.read(X, left, right)
        state, gram, R2, dots, factor = bounded_displacement(state, C, budget, cut, gram, R2, dots)
        alpha=alpha*factor
    state, gram, factor = radial_frame(state, I(op["radial_identity"]), I(op["radial_width"]),
                                   I(op["outer_slope"]), gram=gram, square=R2, dots=dots)
    return determinant_margins(state,gram,alpha*factor,H,I(356055)/I(1000000),theta)


def main(cfg, src, out):
    ctx.prec = 120
    start = time.perf_counter()
    op = cfg["support_belt"]
    meta = json.loads((src/op["metadata"]).read_text())
    doc = json.loads((src/"rational-shared-hermite-spindle-input.json").read_text())
    lo, hi = map(p.q, (meta["domain_lo"], meta["domain_hi"]))
    rel = meta["released_options"]
    release, end = map(p.q, (rel["release"], rel["end"]))
    clocks = [(p.q(meta["normalized_d"]), p.q(meta["normalized_fade"]))]
    clocks += [(p.q(d),p.q(f)) for d,f in rel["clocks"]]
    lower = lo + max(2*d+f for d,f in clocks)
    prior=json.loads((src/"fifteen-parent-summary.json").read_text())
    archive=json.loads((src/"centered-released-remaining-boxes.json").read_text())
    if (list(map(Q,prior["height_domain"]))!=[lower,Q(3,5)] or prior["remaining"]!=770446 or
        prior["failed_by_pencil"]!=[0,770446,0,0,0] or prior["patch_applications"]!=0 or prior["original_compact_fields"]!=186):
        raise ArithmeticError("Invalid remaining signed determinant coverage")
    mer = [p.Table.hermite(m) for m in doc["meridians"]]
    fr = [centered.TightFrozen(doc[f"angular_{i}"][0],op["frozen_subdivision"]) for i in (0,1)]
    with np.load(src/op["metadata"].replace(".json",".npz")) as inp:
        terms = p.profiles(inp,meta)
        w = p.controls(inp,lo,hi)
        arms = [p.bound(p.q(v)) for v in inp["release_weights"]]
        for i in range(4):
            key = f"released_arm_{i}_"
            grid = [p.q(v) for v in inp[key+"poly_grid"]]
            nodes = [[p.q(v) for v in row] for row in inp[key+"poly_nodes"]]
            fr.append(centered.TightFrozen(dict(knots=grid,jets=nodes+[nodes[0]]),op["frozen_subdivision"]))
    if (len(fr),len(terms),len(w),len(arms)) != (6,9,19,4):
        raise ArithmeticError("Expected six normalized donors, nine profiles and seven angular corrections")
    with np.load(src/"inner-physical-flow-0-quadratic.npz") as inp:
        theta = inp["theta"]
    with np.load(src/"bounded-reference-endpoint-0.npz") as inp:
        knots,n = inp["knots"],int(inp["angular"])
        controls = np.zeros((len(knots)-6,n,3))
        controls[3:-3] = inp["coeff"].reshape(-1,n,3)
        tensor = phys.Tensor(knots, controls, op["angular_basis_subdivision"])
        budget,cut,radial_min = I(float(inp["initial_radius"])),I(float(inp["initial_cut_width"])),float(inp["radial"][1])
    ka,kz = op["cartesian_angle_parts"],op["cartesian_height_parts"]
    sectors = prior["sectors"]*ka
    alltr = p.trigonometry(sectors)
    points = [arb.pi()*(2*j+1)/sectors for j in range(sectors)]
    mids = {m:(p.join([p.arf((m*t).cos()) for t in points]),p.join([p.arf((m*t).sin()) for t in points])) for m in alltr}
    du = p.arf(arb.pi()/sectors)
    du = I(-du.h,du.h)
    nr = op["support_normals"]
    rays = sharp.ray_grid(nr)
    ray_extra = p.angular_corrections(rays)
    cosine = p.arf((arb.pi()/nr).cos())
    rows, strips = [], []
    failures = np.zeros(5,dtype=int)
    wrong = np.zeros(5,dtype=int)
    small = np.full(5,np.inf)
    count = remaining = 0
    def record(l,u,failed,mins):
        rows.append(dict(z=[str(l),str(u)],failed=failed.tolist(),margins=mins,patch_applications=0))
        if not len(failed):
            if strips and strips[-1][1] == str(l):
                strips[-1][1] = str(u)
            else:
                strips.append([str(l),str(u)])
    for band,row in enumerate(archive):
        a,b = map(Q,row["z"])
        old = np.asarray(row["failed"], dtype=int)
        if not len(old):
            record(a,b,old,row["margins"])
            continue
        ids = (old[:,None]*ka+np.arange(ka)).ravel()
        tr = {m:(x[ids],y[ids]) for m,(x,y) in alltr.items()}
        mid = {m:(x[ids],y[ids]) for m,(x,y) in mids.items()}
        ex = p.angular_corrections(tr)
        for k in range(kz):
            l,u = a+(b-a)*k/kz,a+(b-a)*(k+1)/kz
            z = p.bound(l,u)
            zmid = (l+u)/2
            M = [v.span(l,u) for v in mer]
            M0 = [v.span(zmid,zmid) for v in mer]
            W = effective_weights([v.span(l,u) for v in w],arms,l,u,release,end)
            H = centered.centered_full(M,M0,fr,terms,tr,mid,W,ex,p.bound(-(u-l)/2,(u-l)/2),du)
            if min(H[0].l.min(),H[5].l.min()) <= 0:
                raise ArithmeticError("The narrower cells lost their certified common center or horizontal convexity")
            hr = p.full(M,fr,terms,rays,W,ray_extra)[0]
            radius2 = (I(float(hr.h.max()))/cosine).sq()
            mm = section_margins(z,H,tr,radius2,tensor,l,u,budget,cut,radial_min,op,theta)
            bad = ids[mm[1].l<=0]
            # The other four components have already been certified on every parent cell.
            mins = [float(v.l.min()) for v in mm]
            failures += [int(np.sum(v.l<=0)) for v in mm]
            wrong += [int(np.sum(v.h<0)) for v in mm]
            small = np.minimum(small,mins)
            count += len(ids)
            remaining += len(bad)
            record(l,u,bad,mins)
        if band%30 == 0:
            (out/"two-rank-one-released-remaining-boxes.json").write_text(json.dumps(rows,allow_nan=False))
            print("REGISTERED_RELEASED_RANK_TWO_PACKET",band,count,remaining,flush=True)
    if count != prior["remaining"]*ka*kz:
        raise ArithmeticError("Incorrect refinement coverage")
    (out/"two-rank-one-released-remaining-boxes.json").write_text(json.dumps(rows,allow_nan=False))
    report = dict(seconds=time.perf_counter()-start,height_domain=prior["height_domain"],sectors=sectors,
                  refined=count,passed=count-remaining,remaining=remaining,inherited=(prior["passed"]+prior["inherited"])*ka*kz,
                  failed_by_pencil=failures.tolist(),strictly_wrong=wrong.tolist(),smallest_lower=small.tolist(),
                  complete_circle_strips=strips,original_compact_fields=186,patch_applications=0)
    (out/"summary.json").write_text(json.dumps(report,allow_nan=False))
    print("REGISTERED_RELEASED_RANK_TWO",json.dumps(report),flush=True)


if __name__ == "__main__":
    import sys
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
