"""One forced eighth and thirteenth channel give the reciprocal-square part of the signed fifth work."""
from fractions import Fraction as Q
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import dfield,dot,traced
from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import interval_mul,ser


def sum_intervals(*args):
    return sum(x[0] for x in args),sum(x[1] for x in args)


def scale(iv,factor):
    return tuple(sorted((iv[0]*factor,iv[1]*factor)))


def intersect(a,b):
    lo,hi=max(a[0],b[0]),min(a[1],b[1])
    if lo>hi:
        raise ArithmeticError('disjoint rigorous enclosures of the same quantity: '+str((a,b)))
    return lo,hi


def square(iv):
    lo,hi=iv
    return (0 if lo<=0<=hi else min(lo*lo,hi*hi)),max(lo*lo,hi*hi)


def weighted_mean(p,k):
    """Signed dz/2 integral of (1-z^2)^k with an exact Chebyshev center and an analytic tail."""
    mass=Q(1)
    for j in range(1,k+1):
        mass*=Q(2*j,2*j+1)
    moment=mass;center=Q(0)
    for n in range(0,len(p.c),2):
        center+=p.c[n]*moment
        moment*=Q(n-2*k-1,n+2*k+3)
    err=mass*p.e
    return (center-err)/p.g.D,(center+err)/p.g.D


def coefficients(plan,emit):
    k=13;c=Q(2*(k+1),k);P=(Q(1),Q(-1),Q(0))
    V,_=plan.ground()
    W,i=plan.responses([V],1,P,2,channels=(8,))
    emit('real eighth traceless response',{})
    U,j=plan.responses([V,W],i,P,3,channels=(k,))
    inv=plan.inv[k,8]
    if inv.euler!=0:
        raise ValueError('the stated strong residual tensor is for the proved constant border')
    ell=inv.coefficient;gamma=inv.gamma
    emit('true constant-border homogeneous and forced thirteenth fields',
         dict(ell=ser(ell),gamma=ser(gamma)))
    # The total field returned here has just harmonic k in the cylindrical frame.
    g=plan.sp[j+1];ring=plan.rs[j+1];R,Ri,_,T,_=plan.G(j+1);ki=plan.Ki(j+1)
    Src=plan.rs[j];high=U[0].component(k+1,0,0);low=U[0].component(k-1,0,0)
    xi=Src.S*high+low;nu=Src.S*high-low;h=U[2].component(k,0,0)
    dh=plan.D(h,k,j+1);dxi=plan.D(xi,k-1,j+1)
    cs=ki*(dh+Ri*(k*k*xi.shrink(g)+k*nu.shrink(g)-k*k*T*h.shrink(g))
               -2*ki*(T*dxi+ring.S*dh))
    dv=dfield(V,ring)[0];dw=dfield(W,ring)[0]
    m=(2*dot(traced(dv,P),dw)).component(k,0,-4)
    beta=ring.S*ki
    moment=weighted_mean(inv.u,k)
    norm=weighted_mean(inv.u*inv.u,k+1)
    energy=scale(interval_mul(gamma,moment),k*(k+1))
    J=scale(moment,Q(k*k-1)*c/2)
    E=scale(weighted_mean(R*R*beta*(Q(1,2)-beta),k),c*c/2)
    hr=scale(weighted_mean(R*cs,k),c/2)
    hm=scale(weighted_mean(R*m*ki*ki,k),c/4)
    corr=sum_intervals(interval_mul(ell,E),hr,scale(hm,-1))
    derivative=scale(sum_intervals(interval_mul(ell,J),interval_mul(gamma,corr)),Q(27,4))
    peak=scale(interval_mul(square(ell),J),Q(27,4))
    regular=scale(interval_mul(ell,corr),Q(27,4))
    total=sum_intervals(peak,interval_mul(gamma,regular))
    result=dict(ell=ell,gamma=gamma,weighted_moment=moment,radial_norm_squared=norm,
                radial_energy=energy,J=J,E=E,Hr=hr,HM=hm,derivative=derivative,
                square_numerator=peak,regular_correction=regular,normalized_thirteenth=total)
    if norm[0]>0:
        result['rayleigh_quotient_of_true_border_response']=interval_mul(energy,(1/norm[1],1/norm[0]))
    return result


def combine(records,c,qr):
    """Re-use every stored regular integral; take both independent symmetric pairs for the one q^3 term."""
    nodes={Q(row['q']):row for row in records if 'regular_part' in row.get('details',{})}
    e=max(nodes,default=0)
    if e<=0 or set(nodes)!={-e,-e/2,Q(0),e/2,e}:
        return dict(status='incomplete original five-node regular contractions',available=[str(q) for q in nodes])
    mult=c['normalized_thirteenth'];deriv=c['derivative'];ell=c['ell'];gamma=c['gamma']
    for q,r in nodes.items():
        raw=r['details']
        if 'border_ser' in raw:
            gamma=intersect(gamma,tuple(map(Q,raw['border_ser'])))
        if q and 'response_at_equator' in raw:
            ell=intersect(ell,scale(tuple(map(Q,raw['response_at_equator'])),1/(q*q)))
        if q and 'homogeneous_coefficient' in raw:
            deriv=intersect(deriv,scale(tuple(map(Q,raw['homogeneous_coefficient'])),1/(q*q)))
    mult=intersect(mult,interval_mul(ell,deriv))
    vals={q:tuple(map(Q,r['details']['regular_part'])) for q,r in nodes.items()}
    r0=vals[Q(0)]
    def even(x):
        return sum_intervals(scale(sum_intervals(vals[x],vals[-x]),Q(1,2)),scale(r0,-1))
    def odd(x):
        return scale(sum_intervals(vals[x],scale(vals[-x],-1)),1/(2*x**3))
    a,b=even(e),even(e/2)
    r2=scale(sum_intervals(scale(b,16),scale(a,-1)),1/(3*e*e))
    r3=intersect(odd(e),odd(e/2))
    r4=scale(sum_intervals(a,scale(b,-4)),Q(4,3)/e**4)
    # Degree four and the reflection weights exclude q^1; both original physical axes inherit the same q^4 block.
    co=[interval_mul(gamma,r0),interval_mul(gamma,r2),interval_mul(gamma,r3),
        sum_intervals(interval_mul(gamma,r4),mult)]
    q2=square(qr);q3=interval_mul(qr,q2);q4=square(q2)
    common=sum_intervals(co[0],interval_mul(co[1],q2),interval_mul(co[3],q4))
    split=interval_mul(co[2],q3);axes={}
    for sign,factor in [('positive',1),('negative',-1)]:
        axes[sign]=sum_intervals(common,scale(split,factor))
    return dict(status='stored regular contractions combined with the new squared residue',
                original_signed_nodes=[str(x) for x in nodes],gamma=ser(gamma),unit_ell=ser(ell),
                unit_derivative=ser(deriv),common_thirteenth=ser(mult),regular_cubic_coefficient=ser(r3),
                normalized_coefficients=[ser(v) for v in co],common_axis_part=ser(common),
                opposite_axis_part=ser(split),axes={key:ser(x) for key,x in axes.items()})
