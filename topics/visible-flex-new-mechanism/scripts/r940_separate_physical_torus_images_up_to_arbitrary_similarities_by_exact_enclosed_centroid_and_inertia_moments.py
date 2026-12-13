"""Compute exact residues of three enclosed moments and a similarity invariant of the physical spline."""
from fractions import Fraction as F
from math import lcm,prod
import numpy as np
from recovered_geometric_volume import primes
import exact_quintic_volume as quadrature


def moments(net,den,prime=65521,*,diagonal=False):
    """Return oriented volume, three first moments, and either the trace or three diagonal raw second moments."""
    if not 25<prime<2**29 or den%prime==0:raise ValueError('unsupported moment modulus or coordinate denominator')
    a=np.asarray(net)
    if a.ndim!=3 or a.shape[-1]!=3 or a.dtype.kind not in 'iu':raise ValueError('expected a physical integer torus net')
    if max(a.shape[0]*a.shape[1]*prime,6*prime**2)>=2**63:raise OverflowError('physical moment accumulator')
    old=(quadrature.PRIME,quadrature.DEGREE)
    quadrature.PRIME=prime;quadrature.DEGREE=24
    try:
        weights=quadrature.quadrature()
        b0=[quadrature.basis(i,0) for i in range(25)]
        b1=[quadrature.basis(i,1) for i in range(25)]
        a=(a%prime).astype(np.int64)
        total=[0]*(7 if diagonal else 5)
        for i,wi in enumerate(weights):
            base=quadrature.combine(a,b0[i],0);dx=quadrature.combine(a,b1[i],0)
            for j,wj in enumerate(weights):
                x=quadrature.combine(base,b0[j],1)
                du=quadrature.combine(dx,b0[j],1);dv=quadrature.combine(base,b1[j],1)
                cross=np.cross(du,dv)%prime
                det=(x*cross).sum(axis=2)%prime
                v0=int(det.sum(dtype=np.int64))
                m=((x*det[:,:,None])%prime).sum(axis=(0,1),dtype=np.int64)
                if diagonal:
                    squared=x*x%prime
                    second=((squared*det[:,:,None])%prime).sum(axis=(0,1),dtype=np.int64)
                    values=[v0,*map(int,m),*map(int,second)]
                else:
                    squared=(x*x).sum(axis=2)%prime
                    trace=int(((squared*det)%prime).sum(dtype=np.int64))
                    values=[v0,*map(int,m),trace]
                for k,v in enumerate(values):
                    total[k]=(total[k]+wi*wj*v)%prime
        degrees=(3,4,4,4,5,5,5) if diagonal else (3,4,4,4,5)
        return [v*pow(k*(den%prime)**k,-1,prime)%prime for v,k in zip(total,degrees)]
    finally:
        quadrature.PRIME,quadrature.DEGREE=old


def compare(first,second,den1,den2,prime=65521):
    m0,m1=moments(first,den1,prime),moments(second,den2,prime)
    def centered(m):return (m[0]*m[-1]-sum(x*x for x in m[1:4]))%prime
    w0,w1=centered(m0),centered(m1)
    cross=(pow(w1,3,prime)*pow(m0[0],8,prime)-pow(w0,3,prime)*pow(m1[0],8,prime))%prime
    return dict(prime=prime,first=m0,second=m1,centered=[w0,w1],invariant_cross_residue=cross,
                excludes_every_similarity=bool(cross))

def validate():
    a=np.array([2,1,-1,-2,-1,1],dtype=np.int64)
    b=np.array([0,2,2,0,-2,-2],dtype=np.int64)
    radial=9+np.array([3,1,-2,-3,-1,2],dtype=np.int64)
    x=np.stack([a[:,None]*radial,b[:,None]*radial,np.broadcast_to(b,(6,6))],axis=2)
    diagonal=np.array([-1,1,1],dtype=np.int64);shift=np.array([5,-3,2],dtype=np.int64)
    p=65521
    before=moments(x,1,p);after=moments(2*x*diagonal+shift,1,p)
    v=before[0];original=[int(d)*m for d,m in zip(diagonal,before[1:4])]
    first=[-8*(2*m+int(c)*v)%p for m,c in zip(original,shift)]
    trace=-8*(4*before[-1]+4*sum(int(c)*m for c,m in zip(shift,original))+int(shift@shift)*v)%p
    if before!=[14947,0,0,54246,45312] or after!=[-8*v%p,*first,trace]:raise ArithmeticError('physical moment similarity calibration failed')

def exact_enclosed_moments(net,den,old,*,diagonal=False):
    """Uniquely reconstruct all moments of a certified closed embedded physical surface."""
    q=60*(14400*den)**5*lcm(*range(1,26))**2
    widths=[F(int(net[:,:,k].max())-int(net[:,:,k].min()),den) for k in range(3)]
    absolute=[F(max(abs(int(net[:,:,k].min())),abs(int(net[:,:,k].max()))),den) for k in range(3)]
    volume=prod(widths)
    second=[v*v for v in absolute] if diagonal else [sum(v*v for v in absolute)]
    limits=[q*volume*u for u in (F(1),*absolute,*second)]
    if len(old)!=len(limits):raise ValueError('different initial moment modulus')
    values=[0]*len(limits);modulus=1;ledger=[]
    for p in primes():
        if q%p==0:continue
        residues=old if p==65521 else moments(net,den,p,diagonal=diagonal)
        ledger.append([p,residues])
        if modulus>2*max(limits):
            true=[x-modulus if x>modulus//2 else x for x in values]
            if any(abs(x)>u or (x-q*v)%p for x,v,u in zip(true,residues,limits)):
                raise ArithmeticError('an exact physical moment failed its extra prime or geometric bound')
            return [F(x,q) for x in true],widths,ledger
        inv=pow(modulus,-1,p)
        for j,(x,v) in enumerate(zip(values,residues)):values[j]+=modulus*((q*v-x)*inv%p)
        modulus*=p
    raise ArithmeticError('too few valid residue moduli')


def cube_bracket(x):
    if x<0:raise ValueError('positive physical cube root expected')
    unit=1<<55;target=x.numerator*unit**3;den=x.denominator
    lo=0;hi=1
    while hi**3*den<target:hi*=2
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**3*den<=target:lo=mid
        else:hi=mid
    if hi**3*den==target:return F(hi,unit),F(hi,unit)
    return F(lo,unit),F(hi,unit)


def separation_after_similarity(first,second,den1,den2,radius,old):
    """Bound distance to any similarity of the other surface, at each fixed native scale."""
    a,wa,la=exact_enclosed_moments(first,den1,old['first'])
    b,wb,lb=exact_enclosed_moments(second,den2,old['second'])
    def invariant(m):
        central=m[0]*m[-1]-sum(x*x for x in m[1:4])
        if central<=0 or m[0]==0:raise ArithmeticError('inconsistent physical inertia')
        return central**3/m[0]**8
    ia,ib=invariant(a),invariant(b)
    ca,cb=cube_bracket(ia)[1],cube_bracket(ib)[1]
    diff=abs(ia-ib)/(ca*ca+ca*cb+cb*cb)
    if old['excludes_every_similarity'] and not diff:raise ArithmeticError('different modular and rational invariant')
    def distance(x,y,wx,wy):
        vx,vy=abs(x[0]),abs(y[0]);dhi=sum(wx);other_high=sum(wy)
        dlo=max(2*radius,cube_bracket(vx)[0])
        area=prod(z+2*radius for z in wx)/(2*radius)
        lo=F(0);hi=radius
        for _ in range(110):
            h=(lo+hi)/2
            scale=(dlo-2*h)/other_high
            if scale<=0 or scale*radius<=h:hi=h;continue
            # Symmetric difference of the bounded domains lies in the source h-tube,
            # whose volume is 2hA on a torus. Both uniform domain measures are used.
            root=cube_bracket(min(vx,scale**3*vy))[0]
            if root>0 and F(5,3)*(dhi+2*h)**2*(2*area*h)<diff*root**5:lo=h
            else:hi=h
        return lo
    return dict(first=list(map(str,a)),second=list(map(str,b)),primes=[la,lb],
                centered_dimensionless_cubes=list(map(str,[ia,ib])),
                normalized_second_moment_difference_lower=str(diff),
                source_world_Hausdorff_lower=list(map(str,[distance(a,b,wa,wb),distance(b,a,wb,wa)])))
