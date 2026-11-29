"""R857 position transport under all original finite R851 spatial coefficients.

Design-only coefficients change the trial metric and leave this position unchanged.
This source encloses the actual zero-field positions plus the full finite
radius/height change. It does not promote a C0 enclosure to a metric, regularity
or radius-of-reach certificate.
"""
from fractions import Fraction as Q
from functools import lru_cache
import math
import numpy as np

from r857_literal_shoulder_axis_and_bottom_pairs import literal,split,two_axis_polynomials
from r857_complete_finite_shoulder_position_bounds import (
    R,rng,down,up,root,square,nonnegative,rational,restriction_tables,
    trigonometric,finite_shoulder,disk,bounds3,axis_lower_to_opposite,active_diameter_upper)


def clamp01(x):
    return R(np.clip(x.lo,0,1),np.clip(x.hi,0,1))


def cube(x):
    return x*x*x


def power(x,n):
    y=rng(1.)
    while n:
        if n%2:y=y*x
        n//=2
        if n:x=square(x)
    return y


def step(t,a,b):
    x=clamp01((t-a)/R(b-a))
    # The quintic increases on the whole closed interval. End values avoid
    # polynomial interval dependency across either constant extension.
    def value(point):
        u=R(point)
        return cube(u)*(10+u*(-15+6*u))
    return R(np.maximum(0,value(x.lo).lo),np.minimum(1,value(x.hi).hi))


@lru_cache(maxsize=32768)
def phase_bin(t,bits):
    width=1<<bits
    d=max(Q(1)-t,literal(1e-12))
    v=(literal(1.-.82)/d)**width
    i=v.numerator.bit_length()-v.denominator.bit_length()
    below = v.numerator < (v.denominator<<i) if i>=0 else (v.numerator<<(-i)) < v.denominator
    if below:i-=1
    return i


@lru_cache(maxsize=1024)
def unit_at_dyadic(j,bits):
    """Enclose exp(2*pi*i*j/2**bits) by algebraic angle bisection."""
    n=1<<bits
    if bits==0:return R(1.),R(0.)
    if bits==1:return R(1.-2*(j%2)),R(0.)
    if bits==2:return R((1.,0.,-1.,0.)[j%4]),R((0.,1.,0.,-1.)[j%4])
    c,s=unit_at_dyadic(1,bits-1)
    h=root(nonnegative((1+c)/R(2.)))
    v=root(nonnegative((1-c)/R(2.)))
    j%=n
    p=rng(1.);q=rng(0.)
    while j:
        if j%2:p,q=p*h-q*v,p*v+q*h
        j//=2
        if j:h,v=square(h)-square(v),2*h*v
    return R(np.maximum(-1,p.lo),np.minimum(1,p.hi)),R(np.maximum(-1,q.lo),np.minimum(1,q.hi))


def phase_range(lo,hi,bits=7):
    # One extra bin on each side covers the two literal constants ln(2) and pi.
    # The floor bounds |log2((1-.82)/max(1-t,1e-12))|<40 and each constant
    # has relative error <1e-14. This is a bound for the continuous formula,
    # not for arbitrary platform errors in evaluating a source transcendental.
    a=phase_bin(lo,bits)-1;b=phase_bin(hi,bits)+2
    if a>b:raise ValueError("nonmonotone dyadic source phase")
    ia=(a+b)//2;n=1<<bits
    alpha=R(rational(Q(a,n)).lo,rational(Q(b,n)).hi)
    if b-a>=n:return alpha,R(-1.,1.),R(-1.,1.)
    c,s=unit_at_dyadic(ia%n,bits)
    # 2*pi < 44/7, also allowing the source's nearest pi literal.
    eps=rational(Q(44*max(b-ia,ia-a),7*n))
    def expand(x):return R(max(-1.,float((x-eps).lo)),min(1.,float((x+eps).hi)))
    return alpha,expand(c),expand(s)


def rows(degree):
    k,j,n=tuple(degree)
    if any(type(v) is not int or v<0 for v in (k,j,n)):
        raise ValueError("invalid R851 spatial degrees")
    return ([('center',i,0) for i in range(k+1)]
            +[('wave',i,0) for i in (1,2)]
            +[('cell',i,a) for i in range(n+1) for a in range(1+k//3)])


@lru_cache(maxsize=1)
def original_taper_polynomial():
    # Reproduce exactly the eight saved-runtime coefficients of Polynomial**7.
    # Compare them with the exact binomial coefficients of its original affine
    # polynomial; the two coefficient lists can differ after convolution.
    from numpy.polynomial import Polynomial
    a=float(1/(1-.82))
    actual=(Polynomial([a,-a])**7).coef
    if len(actual)!=8 or not np.all(np.isfinite(actual)):
        raise ValueError('unexpected original R851 taper coefficients')
    scale=literal(a)**7
    difference=sum(abs(literal(c)-scale*math.comb(7,i)*(-1)**i)
                   for i,c in enumerate(actual))
    return R(a),rational(difference),tuple(float(c).hex() for c in actual)


def radial_basis(lo,hi,degree):
    t=R(np.asarray([rational(v).lo for v in lo]),np.asarray([rational(v).hi for v in hi]))
    # 64*t^3(1-t)^3 is the exact polynomial in the frozen source.
    d=R(np.maximum(0,down(1-t.hi)),np.minimum(1,up(1-t.lo)))
    cutoff=64*cube(t)*cube(d)
    a0,err,_=original_taper_polynomial()
    taper=power(a0*d,7)+R(-err.hi,err.hi)
    cutoff=cutoff*(1+step(t,.74,.82)*(taper-1))
    c0=rng(1.);c1=2*t-1
    cheb=[c0]
    for i in range(1,degree[0]+1):
        cheb.append(R(np.maximum(-1,c1.lo),np.minimum(1,c1.hi)))
        c0,c1=cheb[-1],2*(2*t-1)*cheb[-1]-c0
    a,co,si=zip(*(phase_range(l,h) for l,h in zip(lo,hi,strict=True)))
    def stack(values):
        return R(np.asarray([v.lo for v in values]),np.asarray([v.hi for v in values]))
    a,co,si=stack(a),stack(co),stack(si)
    sh=step(t,.63,.78);ans=[]
    for kind,i,p in rows(degree):
        if kind=='center':z=cheb[i]
        elif kind=='wave':z=sh*(co if i==1 else si)
        else:
            b=(a-i)/R(1.3);bc=R(np.clip(b.lo,-1,1),np.clip(b.hi,-1,1))
            z=sh*cube(nonnegative(1-square(bc)))*power(bc,p)
        ans.append(cutoff*z)
    return ans


def vectors(q,degree,design_degree):
    m=len(rows(degree));j=degree[1]+1;q=np.asarray(q,dtype=float)
    if (type(design_degree)is not int or design_degree<0 or q.shape!=(2*m*j+2*(design_degree+1),)
            or not np.isfinite(q).all()):raise ValueError("incomplete actual R851 vector")
    return q[:2*m*j].reshape(2,m,j)


def amplitudes(coeff,radial,cs):
    out=[]
    for block in coeff:
        value=rng(0.)
        for row,entry in zip(block,radial,strict=True):
            angular=rng(0.)
            for j,k in enumerate(row):
                if k:angular=angular+R(k)*cs[2*j]
            value=value+entry*angular
        out.append(.10*value)
    return out


def radial_directions(lo,cs,ss):
    g=R(.75,np.asarray([up(.75+.0075) if v<literal(.025) else .75 for v in lo]))
    third=rational(Q(1,3));p=third*square(g)
    x=cs[1]-p*cs[3];y=ss[1]+p*ss[3]
    n=root(square(x)+square(y));n=R(np.maximum(n.lo,(1-p).lo),n.hi)
    return x/n,y/n


def decode_axis(net,high_axis):
    q=lambda v:Q(int(v[0]),int(v[1]))
    t,x,z=(q(high_axis[k]) for k in ('t','rho','z'))
    checked=False
    for a,b,rc,zc in two_axis_polynomials(net,0):
        if a<=t<=b:
            u=(t-a)/(b-a)
            checked |= (split(rc,u)[0][-1]==x and split(zc,u)[0][-1]==z)
    if not checked:raise ValueError('different saved finite zero-field witness')
    return t,x,z


def general_position_budget(net,q,degree,design_degree,high_axis,remaining,*,
                            angular=32,radial_sub=2,disk_steps=48,tail_depth=16,
                            diameter_goal=2.26,leaf=3,pair_budget=2_000_000):
    """All spatial columns on the original R851 finite Enneper shoulder.

    remaining=(radius_upper,z_lower,z_upper,source) is the independently
    enclosed original static cap and designated zero-displacement deep
    collar completion or verified queried circles. No all-real binary64 source
    evaluation is inferred. New spatial coefficients are explicitly added throughout that
    collar. Every phase uses the same static mark and the same q.
    """
    coverage=remaining.get("coverage")
    if coverage not in ("continuous_completion","verified_queried_deep_circles"):
        raise ValueError("explicit domain of remaining real radii required")
    if any(type(v)is not int or v<1 for v in (angular,radial_sub,disk_steps,tail_depth,leaf,pair_budget)):
        raise ValueError('invalid finite material subdivision')
    if float(np.log(2.)).hex()!='0x1.62e42fefa39efp-1' or float(np.pi).hex()!='0x1.921fb54442d18p+1':
        raise ValueError('different source angular phase constants')
    if not math.isfinite(diameter_goal) or diameter_goal<=0:raise ValueError('invalid threshold')
    R0=up(float(remaining['radius_upper']))
    z0=down(float(remaining['z_lower']));z1=up(float(remaining['z_upper']))
    if not (remaining.get('source') and np.isfinite([R0,z0,z1]).all() and R0>0 and z0<=z1):
        raise ValueError('need an independently paid zero-field outer enclosure')
    degree=tuple(degree);coef=vectors(q,degree,design_degree)
    t,x,z=decode_axis(net,high_axis)
    support=radial_basis([t],[t],degree)
    true_r,true_z=amplitudes(coef,support,[R(1.)]*(2*degree[1]+1))
    sx=rational(x)+true_r;sz=rational(z)+true_z
    xt=R(sx.lo.item(),sx.hi.item());zt=R(sz.lo.item(),sz.hi.item())
    knots=[literal(v) for v in net['points']];tab=restriction_tables(knots,radial_sub)
    rad=radial_basis(tab[1],tab[2],degree)
    edges=[1-(1-knots[-1])*Q(1,2**n) for n in range(tail_depth+1)]+[Q(1)]
    deep=radial_basis(edges[:-1],edges[1:],degree)
    K=max(4,len(net['coefficients'])-1,2*degree[1])
    lows=[];highs=[];dR=dZlo=dZhi=0.
    with np.errstate(over='raise',invalid='raise',divide='raise'):
        for quad in range(4):
            for j in range(angular):
                cs,ss=trigonometric(K,quad,j,angular)
                dr,dz=amplitudes(coef,rad,cs)
                nx,ny=radial_directions(tab[1],cs,ss)
                X,Y,Z=finite_shoulder(net,tab,cs,ss)
                for shape in ((X+dr*nx,Y+dr*ny,Z+dz),disk(cs,ss,disk_steps)):
                    lo,hi=bounds3(shape);lows.append(lo);highs.append(hi)
                rtail,ztail=amplitudes(coef,deep,cs)
                dR=max(dR,float(np.max(np.maximum(-rtail.lo,rtail.hi))))
                dZlo=min(dZlo,float(ztail.lo.min()));dZhi=max(dZhi,float(ztail.hi.max()))
        lo=np.concatenate(lows);hi=np.concatenate(highs)
        outer=up(R0+dR);low=down(z0+dZlo);high=up(z1+dZhi)
        radius=root(square(R(lo[:,0],hi[:,0]))+square(R(lo[:,1],hi[:,1]))).hi
        dz=np.maximum(up(hi[:,2]-low),up(high-lo[:,2]))
        mixed=float((square(R(up(radius+outer)))+square(R(dz))).hi.max())
        stationary=float((square(R(up(2*outer)))+square(R(up(high-low)))).hi)
        act,count=active_diameter_upper(lo,hi,diameter_goal,leaf,pair_budget)
        D=float(root(R(max(act,mixed,stationary))).hi)
        gap2=axis_lower_to_opposite(xt,zt,lo,hi)
        radgap=nonnegative(root(square(xt))-outer)
        Zgap=nonnegative(R(np.maximum((zt-high).lo,(low-zt).lo),np.maximum((zt-high).hi,(low-zt).hi)))
        outside=float((square(radgap)+square(Zgap)).lo.item())
        gap=float(root(R(min(float(gap2),outside))).lo)
    return dict(root_collar_bound=remaining,deep_radius_domain=coverage,
                bounds_include_intermediate_deep_radii=(coverage=="continuous_completion"),degree=list(degree),complete_input_dimension=len(q),
                spatial_columns=coef.size,deep_radial_change=dR,deep_height_change=[dZlo,dZhi],
                witness_radius_interval=[float(xt.lo.item()),float(xt.hi.item())],
                witness_z_interval=[float(zt.lo.item()),float(zt.hi.item())],active_boxes=len(lo),
                diameter_tree_visits=count,whole_D_upper=D,true_quarter_dH_lower=gap,
                normalized_distance_lower=float(down(gap/D)),continuous_C2_or_reach_proved=False)
