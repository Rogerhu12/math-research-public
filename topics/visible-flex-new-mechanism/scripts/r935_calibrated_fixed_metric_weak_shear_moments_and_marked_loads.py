"""Directed local measurements on a fixed recovered g, using Gauss calibration and weak Codazzi shears.

No input archive is chosen on import. All functions use the one globally frozen
provider; integration is over six disjoint-interior cubed-sphere faces and time.
Finite weak moments and their actual Jacobian are independent of derivatives of Kg.
"""
from fractions import Fraction as Q
from math import prod
from flint import arb
from r935_directed_whole_atlas_Levi_Civita_and_regular_polar_meridian import (
    Jet, Undecided, a, positive, cross, det, inv, mm, tr, vdot, harmonics, bernstein_time)


def eye():
    return [[arb(int(i==j)) for j in range(2)] for i in range(2)]


def val(B):
    return [[q.v for q in row] for row in B]


def mul(A,B):
    return [[sum(v*w for v,w in zip(row,col,strict=True)) for col in tr(B)] for row in A]


def plus(A,B):
    return [[v+w for v,w in zip(row,other,strict=True)] for row,other in zip(A,B,strict=True)]


def sc(u,A):
    return [[u*x for x in row] for row in A]


def trace(A):
    return A[0][0]+A[1][1]


def pair(A,B):
    return sum(x*y for v,w in zip(A,B,strict=True) for x,y in zip(v,w,strict=True))


def sqrt_upper(s):
    return s.max(arb(0)).upper().sqrt().upper()


def cube(axis,sgn,u,v):
    if axis not in range(3) or sgn not in (-1,1):
        raise ValueError('cubed-sphere face identity')
    r=(1+u*u+v*v).sqrt()
    n=[None]*3
    n[axis]=sgn/r
    n[(axis+1)%3]=u/r
    n[(axis+2)%3]=sgn*v/r
    return n


def primitives(X,ambient):
    E=[[q.derivative(i) for i in range(2)] for q in X]
    S=mm(tr(E),E)
    normal=[z/det(S).sqrt() for z in cross(*tr(E))]
    B=[[vdot(normal,[q.derivative(j) for q in col]) for j in range(2)] for col in tr(E)]
    Si=inv(S)
    G=mm(mm(Si,mm(mm(tr(E),ambient),E)),Si)
    positive(G[0][0].v,'true recovered positive inverse')
    g=inv(G)
    k=[[[sum(G[l][b]*(g[j][b].derivative(i)+g[i][b].derivative(j)-g[i][j].derivative(b))
                 for b in range(2))/2 for j in range(2)] for i in range(2)] for l in range(2)]
    curv=[k[l][1][1].derivative(0)-k[l][0][1].derivative(1)
          +sum(k[l][0][b]*k[b][1][1]-k[l][1][b]*k[b][0][1] for b in range(2)) for l in range(2)]
    R=vdot(g[0],curv).v
    return val(E),val(S),val(Si),val(B),val(G),val(g),k,R


def calibrated(S,Si,B,R):
    A=mul(Si,B)
    h=det(A)
    w=positive(trace(mul(A,A)),'rank-zero or unresolved reference second form')
    d=(R-det(B))/positive(det(S),'material area')
    D=positive(w*w+4*h*d,'unresolved Gauss-calibration discriminant')
    lam=2*d/(w+D.sqrt())
    J=plus(sc(trace(A),S),sc(-1,B))
    return plus(B,sc(lam,J)),dict(defect_before=d,discriminant=D,cofactor_step=lam)


def physical_cayley(E,Si,B,L):
    M=mul(Si,mul(tr(E),mul(L,E)))
    tracehalf=trace(M)/2
    M=plus(M,sc(-tracehalf,eye()))
    q=det(M)/4
    den=positive(1+q,'Cayley positive sheet')
    T=sc(1/den,plus(M,sc(1-q,eye())))
    return mul(tr(T),mul(B,T))


def timed_poly(k,t):
    if type(k)!=int or k<0:
        raise ValueError('nonnegative time degree')
    x=2*t-1
    u,v=arb(1),x
    if not k: return u
    for j in range(1,k):
        u,v=v,((2*j+1)*x*v-j*u)/(j+1)
    return v


def measurements(provider,axis,sgn,ub,vb,t,degree,tests,radius,mask,alpha=None,extra=None):
    """Return coordinate densities for integration, including a finite Hessian majorant.

    A test triple is (time_degree,harmonic_index,Cartesian_coordinate).
    mask is a time-only nonnegative, frozen function; radius is a fixed
    Euclidean parameter-ball radius for the finite contraction test.
    """
    u,v=Jet.variable(ub,0),Jet.variable(vb,1)
    n=cube(axis,sgn,u,v)
    d=[[q.derivative(i) for i in range(2)] for q in n]
    rd=mm(tr(d),d)
    ri=inv(rd)
    jr=det(rd).sqrt().v
    X,ambient,Z=provider(sgn,u,v,n)
    E,S,Si,B,G,g,k,R=primitives(X,ambient)
    B,cal=calibrated(S,Si,B,R)
    b=physical_cayley(E,Si,B,val(bernstein_time(Z,t)))
    jg=positive(det(g),'true solder area').sqrt()
    gs=mm(ri,tr(d))
    coords=tr(gs)
    dirs=coords+[[v+w for v,w in zip(coords[i],coords[j])] for i,j in ((0,1),(1,2),(2,0))]
    U=[]
    for vx,vy in dirs:
        x,y=vx.v,vy.v
        U.append([[-jr*x*y,jr*x*x],[-jr*y*y,jr*y*x]])
    A=[]
    Y=harmonics(n,degree)
    for kt,h,coord in tests:
        if h not in range(len(Y)) or coord not in range(3):
            raise ValueError('invalid test harmonic or tangent gradient')
        V=[q*Y[h]*timed_poly(kt,t) for q in coords[coord]]
        J=[[V[j].derivative(i).v+sum(k[j][i][l].v*V[l].v for l in range(2)) for j in range(2)] for i in range(2)]
        mix=(J[1][1]-J[0][0])/(2*jg)
        A.append([[J[1][0]/jg,mix],[mix,-J[0][1]/jg]])
    Ev=[plus(mul(tr(j),b),mul(b,j)) for j in U]
    score=[[pair(e,q) for q in A] for e in Ev]
    extra_rows=[[] for _ in U] if extra is None else extra(n,t,U,b,g,G)
    if len(extra_rows)!=6 or len({len(q) for q in extra_rows})!=1:
        raise ValueError("the same number of load controls is required for every generator")
    ctrl=[list(Qi)+list(ex) for Qi,ex in zip(score,extra_rows,strict=True)]
    eta=a(mask(t))
    # The nonnegative mask is part of the mathematical input. Supplied
    # interval extensions may protrude slightly below 0 at an endpoint.
    if eta<0:
        raise ValueError('negative time mask')
    vnorm=[]
    for j,row in zip(U,ctrl):
        op=sqrt_upper(trace(mul(G,mul(tr(j),mul(g,j)))))
        vnorm.append(eta.abs_upper()*op*sqrt_upper(sum(q**2 for q in row)))
    size=positive(a(radius),'a positive finite correction radius is required')
    f,d1,d2=arb(1),arb(0),arb(0)
    for w in vnorm:
        A0=1+size*w
        f,d1,d2=f*A0,d1*A0+f*w,d2*A0+2*d1*w
    bnorm=sqrt_upper(trace(mul(G,mul(b,mul(G,b)))))
    anorm=sqrt_upper(sum(trace(mul(g,mul(Ai,mul(g,Ai)))) for Ai in A))
    B1=2*bnorm*f*d1
    B2=2*bnorm*(d1*d1+f*d2)
    gram=[[jg*eta*sum(row[i]*row[j] for row in score) for j in range(len(A))] for i in range(len(A))]
    jac=[[jg*eta*sum(score[h][i]*ctrl[h][j] for h in range(6)) for j in range(len(ctrl[0]))] for i in range(len(A))]
    initial=[jg*pair(b,q) for q in A]
    finite=None
    updated=None
    trial_dirs=None
    if alpha is not None:
        if len(alpha)!=len(ctrl[0]):
            raise ValueError('coefficient/test count mismatch')
        T=eye()
        dT=[sc(0,eye()) for _ in alpha]
        for uu,row in zip(U,ctrl):
            beta=eta*sum(z*a(c) for z,c in zip(row,alpha,strict=True))
            factor=plus(eye(),sc(beta,uu))
            dT=[plus(mul(v,factor),mul(T,sc(eta*z,uu))) for v,z in zip(dT,row,strict=True)]
            T=mul(T,factor)
        updated=mul(tr(T),mul(b,T))
        half=[mul(tr(v),mul(b,T)) for v in dT]
        trial_dirs=[plus(q,tr(q)) for q in half]
        finite=[jg*pair(updated,q) for q in A]
    return dict(moment=initial,gram=gram,jacobian=jac,trial=finite,trial_b=updated,trial_derivative_controls=trial_dirs,
                hessian=jg*anorm*B2,
                b_first=B1,b_second=B2,calibration=cal,determinant=det(b),
                b=b,g=g,G=G,christoffel=[val(q) for q in k],derivative_controls=[sc(eta,[[sum(ctrl[h][j]*Ev[h][k][l] for h in range(6))
                for l in range(2)] for k in range(2)]) for j in range(len(ctrl[0]))])


def integrate(provider,cells,degree,tests,radius,mask,alpha=None,extra=None):
    """Integrate a caller-specified verified partition by interval sums.

    cells is a disjoint-interior full partition from partition(), or its
    repeated split() below. No caller-provided arbitrary list is promoted
    to a full-domain proof without verify_partition.
    """
    verify_partition(cells)
    n=len(tests)
    if not n:
        raise ValueError('a finite root test needs at least one actual equation')
    m=[arb(0) for _ in tests]
    H=[[arb(0) for _ in tests] for _ in tests]
    trial=[arb(0) for _ in tests] if alpha is not None else None
    L=arb(0)
    J=None
    for axis,sgn,path in cells:
        box=boxat(path)
        U=[a(l).union(a(h)) for l,h in box]
        r=measurements(provider,axis,sgn,*U,degree,tests,radius,mask,alpha,extra)
        if J is None: J=[[arb(0) for _ in row] for row in r['jacobian']]
        if any(len(x)!=len(y) for x,y in zip(J,r['jacobian'],strict=True)):
            raise ValueError('load controls must have global coefficient identities')
        vol=a(prod(h-l for l,h in box))
        for i in range(n):
            m[i]+=vol*r['moment'][i]
            if trial is not None: trial[i]+=vol*r['trial'][i]
            for j in range(n): H[i][j]+=vol*r['gram'][i][j]
            for j in range(len(J[i])): J[i][j]+=vol*r['jacobian'][i][j]
        L+=vol*r['hessian']
    return dict(moment=m,gram=H,jacobian=J,hessian_upper=L.upper(),trial=trial,validated_radius=Q(radius))


def partition():
    return [(i,s,'') for i in range(3) for s in (-1,1)]


def split(cell):
    i,s,p=cell
    return [(i,s,p+'0'),(i,s,p+'1')]


def boxat(path):
    q=Q
    b=[(q(-1),q(1)),(q(-1),q(1)),(q(0),q(1))]
    for d,c in enumerate(path):
        i=d%3
        l,h=b[i]
        z=(l+h)/2
        b[i]=(l,z) if c=='0' else (z,h)
    return b


def verify_partition(cells):
    roots=partition()
    groups={(i,s):[] for i,s,_ in roots}
    for i,s,p in cells:
        if not isinstance(p,str) or any(c not in '01' for c in p) or (i,s) not in groups:
            raise ValueError('invalid space-time cell')
        groups[i,s].append(p)
    for keys in groups.values():
        keys.sort()
        if any(b.startswith(a) for a,b in zip(keys,keys[1:])) or sum(Q(1,2**len(p)) for p in keys)!=1:
            raise ValueError('incomplete or overlapping cubed-sphere time partition')


def finite_root_test(report,mu,radius):
    if Q(radius)>report['validated_radius']:
        raise ValueError('finite contraction exceeds the Hessian ball')
    A=report['gram']
    m=report['moment']
    mu,r=a(mu),a(radius)
    positive(mu,'a positive common Gram bound is required')
    positive(r,'positive contraction radius')
    L=report['hessian_upper']
    # Symmetric anchored pivots, with a claimed lower eigenvalue subtracted.
    mat=[[A[i][j]-int(i==j)*mu for j in range(len(A))] for i in range(len(A))]
    for j in range(len(mat)):
        pivot=mat[j][j]
        if not pivot>0:
            return dict(proved=False,reason='Gram lower bound unresolved',pivot=j)
        for i in range(j+1,len(A)):
            for k in range(j+1,len(A)):
                mat[i][k]-=mat[i][j]*mat[j][k]/pivot
    residual=sqrt_upper(sum(u**2 for u in m))
    return dict(proved=bool(L*r<mu and residual+L*r*r/2<=mu*r),residual_upper=residual,
                jacobian_lower=mu,L_upper=L,ball_radius=r)

def ident(n):
    return [[arb(int(i==j)) for j in range(n)] for i in range(n)]


def path_generators(record,rate,trial=False):
    """Coordinate tangent of a prescribed labelled path in one oriented cube chart.

    In the local orthonormal tangent frame its connection spin is explicit.
    It need not be parallel. Its spin and solder are identical throughout
    every alpha correction because g is frozen.
    """
    g,k=record['g'],record['christoffel']
    speed1=positive(g[0][0],'first tangent speed').sqrt()
    h=positive(det(g)/g[0][0],'second tangent speed').sqrt()
    e=((1/speed1,arb(0)),(-g[0][1]/(g[0][0]*h),1/h))
    def inner(x,tensor,y):
        return sum(x[i]*tensor[i][j]*y[j] for i in range(2) for j in range(2))
    tau=[inner(v,g,rate) for v in e]
    spin=sum(rate[i]*k[j][i][0]*g[j][l]*e[1][l] for i in range(2) for j in range(2) for l in range(2))/speed1
    def form(b,spin,tau):
        f=[inner(rate,b,v) for v in e]
        return [[arb(0),-spin,-f[0],tau[0]],[spin,arb(0),-f[1],tau[1]],
                [f[0],f[1],arb(0),arb(0)],[arb(0)]*4]
    b=record['trial_b' if trial else 'b']
    fields=record['trial_derivative_controls' if trial else 'derivative_controls']
    if b is None or fields is None:
        raise ValueError('rerun the local arithmetic at the selected shear coefficients')
    return form(b,spin,tau),[form(db,arb(0),[arb(0),arb(0)]) for db in fields]


def peano_step(K,h,order):
    """Directed Dyson series for a time-varying matrix enclosed in K over the complete path panel."""
    from math import factorial
    n=len(K)
    I=ident(n)
    term=I
    step=I
    for j in range(1,order+1):
        term=sc(h/j,mul(term,K))
        step=plus(step,term)
    nrm=max(sum(v.abs_upper() for v in row).upper() for row in K)
    v=(h*nrm).upper()
    tail=(v.exp()*v**(order+1)/factorial(order+1)).upper()
    error=(-tail).union(tail)
    return [[a0+error for a0 in row] for row in step]


def path_probe(panels,order=8):
    """Each tuple is (duration, K, derivative_matrices, end_frame_change).

    The caller encloses coefficients over the entire path panel. The last
    item is None in the same frame, or a 4x4 block-diagonal transition
    (tangent-frame rotation, normal, final homogeneous coordinate). Use
    the same anchor frame for all paths at each endpoint. The fixed chart
    transition does not depend on the shear amplitudes.
    """
    if type(order)!=int or order<1: raise ValueError('positive Peano series order required')
    X=ident(4)
    derivatives=None
    for length,K,act,transition in panels:
        h=positive(a(length),'positive path-parameter panel length required')
        if derivatives is None: derivatives=[sc(0,ident(4)) for v in act]
        if len(act)!=len(derivatives): raise ValueError('path control dimension changed')
        step=peano_step(K,h,order)
        updates=[]
        for i,Q0 in enumerate(act):
            big=[list(K[j])+list(Q0[j]) for j in range(4)]+[[arb(0)]*4+list(K[j]) for j in range(4)]
            g=peano_step(big,h,order)
            steer=[r[4:] for r in g[:4]]
            updates.append(plus(mul(derivatives[i],step),mul(X,steer)))
        X=mul(X,step)
        derivatives=updates
        if transition is not None:
            X=mul(X,transition)
            derivatives=[mul(v,transition) for v in derivatives]
    if derivatives is None: raise ValueError('empty marked path')
    return dict(position=[X[i][3] for i in range(3)],
                jacobian=[[q[i][3] for q in derivatives] for i in range(3)])


def squared_chord(p,q):
    d=[x-y for x,y in zip(p['position'],q['position'],strict=True)]
    V=[[x-y for x,y in zip(a,b,strict=True)] for a,b in zip(p['jacobian'],q['jacobian'],strict=True)]
    return sum(x**2 for x in d),[2*sum(d[i]*col[i] for i in range(3)) for col in tr(V)]


def combined_root_test(report,loads,preconditioner,radius):
    """loads are (residual, jacobian_row, Hessian_upper, validated_radius).

    Each load row must represent its own true material target and path
    Hessian budget. The finite source never infers a macro mark from a
    normalized coefficient. A rational approximate left inverse improves
    the verification; only the actual combined Jacobian is tested.
    """
    if Q(radius)>report['validated_radius'] or any(Q(radius)>Q(row[3]) for row in loads):
        raise ValueError('combined correction exceeds a validated Hessian ball')
    r=positive(a(radius),'required correction radius')
    J=report['jacobian']+[row[1] for row in loads]
    m=report['moment']+[row[0] for row in loads]
    N=len(m)
    B=[[a(z) for z in row] for row in preconditioner]
    if len(B)!=N or any(len(row)!=N for row in B+J):
        raise ValueError('square coupled system required')
    err=plus(ident(N),sc(-1,mul(B,J)))
    frob=lambda mat:sqrt_upper(sum(z**2 for row in mat for z in row))
    e=frob(err);b=frob(B)
    if not (e<1 and b>0):
        return dict(proved=False,reason='coupled load/moment inverse unresolved',inverse_defect=e)
    mu=((1-e)/b).lower()
    L=sqrt_upper(report['hessian_upper']**2+sum(row[2]**2 for row in loads))
    resid=sqrt_upper(sum(z**2 for z in m))
    return dict(proved=bool(mu>0 and L*r<mu and resid+L*r*r/2<=mu*r),
                residual_upper=resid,jacobian_lower=mu,L_upper=L,inverse_defect=e)
