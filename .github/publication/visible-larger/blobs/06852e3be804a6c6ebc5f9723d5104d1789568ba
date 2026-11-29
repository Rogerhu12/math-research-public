"""All-angle, all-phase Gram and normal-cone bounds for the actual fixed finite R991 annuli."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb,factorial,isqrt
import numpy as np
import full_polynomial_material_director as director
import positive_polynomial_longitude_profile as profile

def dy(x):return F.from_float(float(x))

def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]

def scale(a,s):return [v*s for v in a]

def times(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out

def power(a,n):
    ans=[F(1)]
    for _ in range(n):ans=times(ans,a)
    return ans

def bern_to_power(a):
    n=len(a)-1
    return [sum((v*comb(n,j)*comb(n-j,k-j)*(-1)**(k-j) for j,v in enumerate(a[:k+1])),F(0))
            for k in range(n+1)]

def power_to_bern(a):
    n=len(a)-1
    return [sum((x*F(comb(i,k),comb(n,k)) for k,x in enumerate(a[:i+1])),F(0)) for i in range(n+1)]

def shift(a,x,h):
    return [h**j*sum((a[k]*comb(k,j)*x**(k-j) for k in range(j,len(a))),F(0)) for j in range(len(a))]

def at(a,x):
    y=F(0)
    for v in reversed(a):y=y*x+v
    return y

def derivative(a):return [k*a[k] for k in range(1,len(a))] or [F(0)]

def derivs(a,h,order):
    out=[]
    for i in range(order+1):
        out.append(a);a=scale(derivative(a),1/h)
    return out

def macro_profiles():
    data=[]
    for half,height in zip(director.WIDTH[:2],(1.e-6,2.e-6)):
        w=dy(half)
        y=scale(power([0,4,-4],4),dy(height))
        data.append([(-w,w,add([dy(director.original.BASE)],y))])
    rows=[]
    for segment in profile.segments():
        lo=dy(segment.lo);h=dy(segment.span)
        left=list(map(dy,segment.left));right=list(map(dy,segment.right))
        u=[F(0),F(1)];v=[F(1),F(-1)]
        poly=[dy(director.original.BASE)]
        for i,bas in enumerate(profile.basis()):
            poly=add(poly,scale(bas,left[i]*h**i))
            poly=add(poly,scale(shift(bas,1,-1),right[i]*(-h)**i))
        rest=bern_to_power([dy(a) for a in segment.residual.c[:,0]])
        poly=add(poly,times(power(times(u,v),3),rest))
        rows.append((lo,lo+h,poly));rows.append((-lo-h,-lo,shift(poly,1,-1)))
    data.append(sorted(rows))
    return data


def six_point_lebesgue():
    total=F(0)
    for j in range(6):
        P=[F(1)]
        for k in range(6):
            if j!=k:P=times(P,[-F(k,j-k),F(5,j-k)])
        # Summing the six one-polynomial suprema is a valid Lebesgue bound.
        total+=max(abs(x) for i in range(5) for x in power_to_bern(shift(P,F(i,5),F(1,5))))
    return total


def product_bounds(a,b):
    return [sum(comb(k,j)*a[j]*b[k-j] for j in range(k+1)) for k in range(len(a))]


def uniform_root_upper(f):
    if f==0:return F(0)
    # All square-root upper bounds are integer directed, including tiny values.
    scale=2**90
    return F(isqrt((f.numerator*scale**2)//f.denominator)+1,scale)


def residual_on_profile(a,b,f,piece,lebesgue):
    derivatives=derivs(f,b-a,7)
    derivative_bounds=[max(map(abs,power_to_bern(v))) for v in derivatives]
    samples=F(0);maximum=F(0);minj=None;cells=0
    for i in range(len(piece.nodes)-1):
        l0,l1=map(dy,piece.nodes[i:i+2]);lo=max(a,l0);hi=min(b,l1)
        if lo>=hi:continue
        h=l1-l0;delta=hi-lo
        v0,v1=map(dy,piece.poly.v[i:i+2,0])
        acc0,acc1=map(dy,piece.poly.a[i:i+2,0])
        y0,y1=map(dy,piece.poly.y[i:i+2,0])
        jj=[v0,v0+h*acc0/4,5*(y1-y0)/h-2*(v0+v1)+h*(acc1-acc0)/4,
            v1-h*acc1/4,v1]
        # The actual finite inverse reads the derivative of precisely this
        # Hermite primitive. Its positive lower bound is independent of q.
        jj=[x+dy(director.P0) for x in jj]
        low=min(jj);minj=low if minj is None else min(minj,low)
        J=shift(bern_to_power(jj),(lo-l0)/h,delta/h)
        jnorm=[max(map(abs,power_to_bern(v))) for v in derivs(J,F(1),6)]
        ff=[x*delta**k for k,x in enumerate(derivative_bounds[:7])]
        fp=[x*delta**k for k,x in enumerate(derivative_bounds[1:])]
        D=product_bounds(ff,ff);D[0]+=1
        upper=product_bounds(product_bounds(jnorm,jnorm),product_bounds(D,D))
        sixth=upper[6]+D[6]+product_bounds(fp,fp)[6]
        values=[]
        for k in range(6):
            y=F(k,5);z=(lo-a+delta*y)/(b-a)
            Y=at(f,z);P=at(derivatives[1],z);den=1+Y*Y
            values.append(abs(at(J,y)**2*den**2-den-P*P))
        sample=max(values);samples=max(samples,sample);cells+=1
        maximum=max(maximum,lebesgue*sample+sixth/F(factorial(6)))
    return maximum,samples,minj,cells,derivative_bounds[:3]


@lru_cache(maxsize=6)
def certify(n):
    g=director.Director(n)
    e=director.core_enclosure(n)
    macro=macro_profiles();leb=six_point_lebesgue()
    base=dy(director.original.BASE);den=1+base*base
    residual=abs(dy(director.P0)**2*den**2-den);witness=residual
    minj=dy(director.P0);F0=abs(base);F1=F(0);F2=F(0);cells=0
    for list_of_intervals,piece in zip(macro,g.pieces):
        lo=dy(piece.nodes[0]);hi=dy(piece.nodes[-1])
        ordered=sorted((a,b) for a,b,_ in list_of_intervals)
        if ordered[0][0]!=lo or ordered[-1][1]!=hi or any(y[1]!=z[0] for y,z in zip(ordered,ordered[1:])):
            raise ArithmeticError("profile and primitive support intervals disagree")
        for a,b,f in list_of_intervals:
            v,s,m,c,d=residual_on_profile(a,b,f,piece,leb)
            if not c:raise ArithmeticError("empty certified profile interval")
            minj=min(minj,m);residual=max(residual,v);witness=max(witness,s);cells+=c
            F0=max(F0,d[0]);F1=max(F1,d[1]);F2=max(F2,d[2])
    if minj<=0:raise ArithmeticError("nonpositive material coordinate speed")
    lam=dy(g.lam);rmin=F(926,1000);rmax=F(2074,1000)
    speed_error=residual/minj**2
    pos,pt,ptt=map(dy,e["periodic_primitive_C0_C1_C2"])
    pq=pt*lam/minj
    angular=uniform_root_upper(1+speed_error)
    mixed=pq/(rmin*lam)
    qq=speed_error+2*mixed*angular+mixed*mixed
    absolute=mixed+qq
    relative=2*absolute/(1-absolute) if absolute<1 else None
    # In (r,physical longitude), both the chord and least singular value
    # of the unskewed expanded cone have uniform lower bounds.
    horizontal=1/uniform_root_upper(1+F0**2)
    chord=min(F(1),2*rmin*horizontal/F(22,7))
    sigma=min(F(1),rmin*horizontal)
    d2=2*(1+F1)+rmax*(1+2*F1+F1*F1+F2+2*F0*F1*F1)
    eta=pt/sigma;zeta=pt/chord
    single=(1+eta)/(rmin*F(19866,100000))+(ptt+d2*eta)/chord**2
    reach=(1-zeta)**2/single if zeta<1 else None
    gap=F(1,2)/uniform_root_upper(1+F(943,1000)**2)-2*pos
    union=min(reach,gap/2) if reach and gap>0 and e["core_reach_lower"] else None
    hi=lambda v:director.outward(v,True) if v is not None else None
    low=lambda v:director.outward(v,False) if v is not None else None
    return dict(common_fixed_director_intervals=n,common_real_arclength_map_and_skew_at_every_level=True,
        small_profile_cells=cells,exact_rational_six_point_Lebesgue_upper=hi(leb),
        maximum_node_polynomial_residual=hi(witness),whole_native_polynomial_residual_upper=hi(residual),
        actual_arclength_jacobian_lower=low(minj),relative_squared_spherical_speed_error_upper=hi(speed_error),
        expanded_same_finite_F0_relative_gram_upper=hi(relative),expanded_gram_below_1e_minus_6=bool(relative is not None and relative<F(1,10**6)),
        expanded_single_reach_lower=low(reach),both_expanded_annuli_reach_lower=low(union),
        both_expanded_annuli_radii=[.926,2.074],all_longitudes_all_phases=True,
        full_central_metric_and_normal_tube_verified=False,
        scope="The continuous input is the fixed dyadic-polynomial latitude and one quintic Hermite material inverse and skew. The rational bound compares that identical field and its own phase zero across both full expanded annuli. Direct floating evaluations retain their independent residuals.")
