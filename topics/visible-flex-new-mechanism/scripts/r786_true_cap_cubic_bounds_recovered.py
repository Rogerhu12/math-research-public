"""True-cap absolute envelopes used by the independent cubic R786 reconstruction.

Each saved ray is the R780 original native cap normalization. Forcing is scaled
to the actual matched R793 world amplitudes; both independent cap solutions
are clamped to the bounded end by a scalar determinant recurrence.
"""
from r734_true_dyadic_tail import (I,B,L0,ONE,ZERO,HALF,MID,sym,integral_power,matrix_norm,
    monotone_trans,matrix_product)
from r772_paid_true_ray import into_interval,RATIOS,values,matvec
from r776_signed_second_order_cells import true_leaves,signed_field,TARGETS
from r776_true_cut_from_infinity import eigendata


GA = ONE/1800
RATE = ONE/1100
AJ = GA**2*2**10


def mag(x):return I(x.norm())
def greatest(*x):return I(max(v.hi for v in x))
def info(L,s):
    rho = into_interval(RATIOS[s]);R = rho*B
    return rho,R,R-rho*L,R+rho*L,L**5/1024,8*L**3


def cone(ray,n):
    c=ray.cone;ls,lu=I(*c['lam_stable']),I(*c['lam_unstable'])
    err=mag(I(*c['eigenbasis_error']))/2**(n-ray.nstar)
    a=integral_power(HALF,MID,-5)
    b=256*ray.mode**2*(ray.mode**2-1)*integral_power(MID,ONE,3)/B**2
    p=a/(ls-1+a*b);v=(16-ls)/a
    # In the eigenbasis the true stable component can be normalized to one.
    z=(mag(ls)+2*err)/(I(lu.distance_from_zero())-2*err)
    den=ONE+v*sym(z.hi)
    if den.lo<=0:raise ArithmeticError('True stable cone Z pivot unresolved.')
    F=(p+sym(z.hi))/den
    ratio=(mag(ls)+2*err)*(1+mag(v)*z)/I(den.lo)
    return (F,ONE),ratio,2*(1+a)*(1+b)


def line(ray,n):
    if n>=ray.nstar:
        p,_,_=cone(ray,n)
        return 1,p
    p=ray.line(n);i=next(i for i in (0,1) if p[i].lo==p[i].hi==1)
    return i,p


def ratio(ray,n):
    if n>=ray.nstar:return cone(ray,n)[1]
    i,p=line(ray,n);j,_=line(ray,n+1)
    x=ray.normalized_state(n)[i];y=ray.normalized_state(n+1)[j]
    return mag(y/x)


def finite_kernel(ray,n):
    if n>=ray.nstar:
        size,partial,_=eigendata(ray,n)
        # An arbitrary subsegment is a product of an anchored transfer and
        # the inverse of another; det one, with at most factor two for infinity norm.
        return size,2*partial**2
    leaves=true_leaves(ray.paid,ray.side,ray.mode,n,ray.lines[n]['depth'])
    mat=(ONE,ZERO,ZERO,ONE)
    for leaf in reversed(leaves):
        mat=matrix_product(tuple(mag(z) for z in leaf.partial),mat)
    if ray.mode in (2,3):
        data=signed_field(ray,n,leaves)
        size=I(max(t.norm() for x in data for t in x))
    else:size=ZERO
    return size,I(matrix_norm(mat))


def scales(L,s,j,size):
    rho,R,rl,rh,wl,wh=info(L,s)
    f=(rh/R)**(j*j)*size
    fp=j*j*f/rl + (R/rl)**(j*j)*32*size/(rho*L)
    m2=1+wh*wh;m=monotone_trans(m2,'sqrt')
    b=(1+m)*fp/(j*wl);d=j*m2*f/(rl*wl)+wh*fp/j
    return f,fp,b,d


def layer(rays,s,n,amps,old_sizes=None):
    L=L0/(I(2)**n);rho,R,rl,rh,wl,wh=info(L,s)
    m=monotone_trans(1+wh*wh,'sqrt');length=rho*L/2
    qlog=(10/L+2*B*monotone_trans(1024/L**2,'ln')/L**2)/rho
    low={};partial={};p={};G={}
    for j,ray in rays.items():
        if j<4 and old_sizes is not None:
            size,T=I(*old_sizes[str(j)]),None
        else:
            size,T=finite_kernel(ray,n)
        if j<4:
            low[j]=scales(L,s,j,size*mag(amps[j]))
        else:
            partial[j]=T;p[j]=line(ray,n)[1];G[j]=ratio(ray,n)
    b=sum((v[2] for v in low.values()),ZERO)
    d=sum((v[3] for v in low.values()),ZERO)
    # Keep d and mu*b separate for the 2^(13k)*gamma^(2k) forcing estimate.
    sb=sum((j*v[2] for j,v in low.items()),ZERO)
    sd=sum((j*v[3] for j,v in low.items()),ZERO)
    sbb=sum((j*j*v[2] for j,v in low.items()),ZERO)
    q=2*(qlog*(2*sd+sb)*(d+wh*wh*b/2)+m*m*sb*sbb/rl)
    jumps={}
    for j,T in partial.items():
        k=j*j;S=rh*wh*q/j
        A=rho*L*(R/rl)**k*S
        D=32*k*rho*rho*(rh/R)**k*wh*S/(rl*L**3)
        jumps[j]=8*T*greatest(A,D)
    return dict(L=L,low=low,partial=partial,p=p,G=G,jump=jumps,
                dz=length*rh*wh**2*q,den=rl*wl**2/(m*m*(1+m)),
                dc=length*(qlog*wh**3/2+wh/(2*rl)),direct=length*wh*q)


def pack(v):
    if isinstance(v,dict):return {str(k):pack(x) for k,x in v.items()}
    if isinstance(v,(tuple,list)):return [pack(x) for x in v]
    return v.bounds()


def unpack(v):
    if isinstance(v,dict):
        return {(int(k) if k.lstrip('-').isdigit() else k):unpack(x) for k,x in v.items()}
    if len(v)==2 and isinstance(v[0],str):return I(*v)
    return [unpack(x) for x in v]


def deep_start(rays):
    n=max(q.nstar for q in rays.values())
    while any(eigendata(q,n)[2].hi>GA.lo for q in rays.values()) or any(
        cone(rays[j],n)[1].hi>=RATE.lo for j in TARGETS):n+=1
    return n


def capture_deep(row):
    """|det(p,y)| <= transverse*RATE^k. j1 z,x carry their own faster weights."""
    az,ax=GA**2*2**6,GA**2*2**12
    z=row['dz']/(1-az)**2
    x=(row['direct']+row['dc']*z/row['den'])*(1+ax)/(1-ax)**3
    trans={}
    for j in TARGETS:
        # J_{N+i} <= (1+i) AJ^i J_N. The projective slope and G have
        # exactly the displayed cone bounds at every deeper cell.
        raynorm=sum((mag(t) for t in row['p'][j]),ZERO);g=row['G'][j]
        jstar=row['jump'][j]/(1-AJ/RATE)**2
        trans[j]=g*raynorm*jstar/(16-g*RATE)
    return dict(z=z,x=x,b=trans)


def inward_data(rec,nxt,cap):
    z=cap['z']+rec['dz']
    x=cap['x']+rec['direct']+rec['dc']*z/rec['den']
    b={j:rec['G'][j]*(cap['b'][j]+sum((mag(v) for v in nxt['p'][j]),ZERO)*rec['jump'][j])/16
       for j in TARGETS}
    return dict(z=z,x=x,b=b)


def size_of_P(side,rec,hi,z,x,rigid):
    rho,R,rl,rh,wl,wh=info(rec['L'],side);m=monotone_trans(1+wh*wh,'sqrt')
    l1=sum((y[2]+y[3] for y in rec['low'].values()),ZERO)
    l2=(m+2)*x/wl+z/rec['den']
    for j,H in hi.items():
        _,_,b,d=scales(rec['L'],side,j,H);l2+=b+d
    # Truncated ep/co/projected/shape from the exact R780 Cartesian frame:
    # every quadratic Cartesian coefficient has l1 norm <= 32(L1^2+L2).
    # Angular differentiation of order two Cartesian harmonics costs <=7.
    return 256*(1+m+rh+wh)*(l1*l1+l2)+8*(1+m+rh)*mag(rigid)


def load_bound(side,rec,field):
    rho,R,r,h,wl,w=info(rec['L'],side)
    a=b=c=ZERO
    for j,(f,fp,_,_) in rec['low'].items():
        U=w*(h*fp+j*j*f)/(j*j-1)
        # Cartesian l1 norms for D_r, D_phi, D_{r phi}.
        ur=w*fp
        a+=fp+ur*(1+ONE/j)
        b+=j*f+(j+1)*U*(1+ONE/j)
        c+=j*fp+(j+1)*ur*(1+ONE/j)
    A=2*a*field;Bv=2*(a+b)*field;C=2*b*field/r
    Cr=2*(c+b)*field/r+C/r
    return {j:(rho*rec['L']/2)*((j*j-1)*f*A/r+
       (fp/r+f/r**2)*(h*Cr+C+h*A+j*Bv)) for j,(f,fp,_,_) in rec['low'].items()}


def whole_layer(side,rec,cap,dom,rigid):
    high={};deeper={}
    for j in TARGETS:
        T=rec['partial'][j];b=cap['b'][j];g=rec['G'][j]
        pn=greatest(*(mag(v) for v in rec['p'][j]))
        high[j]=T*(pn*dom[j]+b)+rec['jump'][j]
        deeper[j]=g*dom[j]+16*T*b+rec['jump'][j]
    return load_bound(side,rec,size_of_P(side,rec,high,cap['z'],cap['x'],rigid)),deeper


def infinite_load(side,rec,cap,dom,rigid):
    high={}
    for j in TARGETS:
        jstar=rec['jump'][j]/(1-AJ/RATE)**2;T=rec['partial'][j];g=rec['G'][j]
        a=dom[j]+(16*T*cap['b'][j]+jstar)/(RATE-g)
        pn=greatest(*(mag(v) for v in rec['p'][j]))
        high[j]=T*(pn*a+cap['b'][j])+jstar
    # z_{N+k} <= z(1+k) az^k; x_{N+k} <= x(1+k)^2 ax^k.
    # Dividing again by W or den adds 2^(5k) or 2^(10k).
    # Replace the two polynomial-geometric factors by global constants.
    zsup=cap['z']/(1-GA**2*2**16)**2
    ax=GA**2*2**17
    xsup=cap['x']*(1+ax)/(1-ax)**3
    F=size_of_P(side,rec,high,zsup,xsup,rigid)
    return {j:v/(1-2*GA**2) for j,v in load_bound(side,rec,F).items()}
