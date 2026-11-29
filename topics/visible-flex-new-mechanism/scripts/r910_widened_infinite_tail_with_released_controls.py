"""Whole deep-collar Gram and curvature bounds for a released R910 widened outgoing wing."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb,factorial
from r879_registered_full_arclength_material import TC

C=Q(1,512)
RB=Q.from_float(1.02)+Q(3,10)
BINARY_RIM=Q.from_float(float(RB))
SIGMA=Q.from_float(1.02)/Q.from_float(.22)
SPAN=1-TC
SPEED=SIGMA*C/SPAN
RMIN=RB-SIGMA*C
# These are the actual constants in the binary polynomial Cartesian field.
K=Q.from_float(float(C/SPAN))
RCOEFF=Q.from_float(float(SIGMA))
ZCOEFF=Q.from_float(float(SIGMA/10))


def max_abs_on_cell(poly,l,r):
    n=len(poly)-1
    power=[(r-l)**j*sum((poly[k]*comb(k,j)*l**(k-j) for k in range(j,n+1)),Q(0))
           for j in range(n+1)]
    controls=[sum((power[j]*Q(comb(i,j),comb(n,j)) for j in range(i+1)),Q(0))
              for i in range(n+1)]
    return max(map(abs,controls))


@lru_cache(maxsize=64)
def envelope(j,cell,count):
    # V_j=(1-S5(x))*(t-t_e)^j/j!, x=(t-t_e)/(1-t_e).
    p=[Q(0)]*j+[Q(z)*SPAN**j/factorial(j) for z in (1,0,0,-10,15,-6)]
    lo,hi=Q(cell,count),Q(cell+1,count)
    answer=[]
    for _ in range(3):
        answer.append(max_abs_on_cell(p,lo,hi))
        p=[i*v/SPAN for i,v in enumerate(p) if i]
    return answer


def full_tail(names,values,count=16):
    if type(count) is not int or count<1:raise ValueError('a nonempty complete tail partition is required')
    coeff=[[Q(0)]*3 for _ in range(3)]
    for (side,which,j,axis,n,sine),value in zip(names,values,strict=True):
        if side!='outer' or which!='trace':continue
        if j not in range(3) or axis not in range(3) or n not in range(3) or sine not in (0,1):
            raise ValueError('unknown release basis')
        freq=n+int(axis!=2)
        for k in range(3):
            coeff[j][k]+=abs(Q.from_float(float(value)))*freq**k
    alpha=RCOEFF*K/SPEED
    dr=(abs(BINARY_RIM-RB)+abs(RCOEFF*K-SPEED)*SPAN)/RMIN
    rows=[]
    for i in range(count):
        rem=SPAN*(1-Q(i,count))
        max_d=C*(1-Q(i,count))
        vertical=5*abs(ZCOEFF)*K**5*rem**4/SPEED
        radial_lo=alpha**2/(1+64*max_d**6)
        radial_hi=alpha**2+vertical**2
        if dr>=1:raise ArithmeticError('binary circumference base lower bound lost')
        e0=max(1-radial_lo,radial_hi-1,1-(1-dr)**2,(1+dr)**2-1,Q(0))
        if e0>=1:raise ArithmeticError('binary unreleased tangent lower bound lost')
        weights=[envelope(j,i,count) for j in range(3)]
        def summ(dt,dp):
            return sum((weights[j][dt]*coeff[j][dp] for j in range(3)),Q(0))/(SPEED**dt*RMIN**dp)
        dt=summ(1,0);dp=summ(0,1);shift=dt+dp
        eta=e0+(2+e0)*shift+shift**2
        small=1-e0-shift
        # The actual normal component of a Cartesian second derivative is
        # bounded by its norm. The denominator controls the observed first form.
        second=20*abs(ZCOEFF)*K**5*rem**3/SPEED**2+(2*alpha+1+dr)/RMIN
        second+=summ(2,0)+2*summ(1,1)+summ(0,2)
        curvature=second/small**2 if small>0 else None
        rows.append(dict(material_t=[str(TC+SPAN*Q(i,count)),str(TC+SPAN*Q(i+1,count))],
                    base_relative_gram_upper=str(e0),radial_and_angular_perturbations=[str(dt),str(dp)],
                    normalized_gram_operator_upper=str(eta),minimum_tangent_singular_lower=str(max(0,small)),
                    maximum_absolute_principal_curvature_upper=None if curvature is None else str(curvature)))
    cc=[r['maximum_absolute_principal_curvature_upper'] for r in rows]
    return dict(all_original_tail_labels=True,cells=rows,angle_and_phase='all periodic labels and all rigid active phase rotations',
                canonical_binary_cartesian_coefficients=True,observed_grid_roundoff_included=False,
                target='original true deep speed and R910 widened radius at all infinite cells',
                eta_upper=str(max(Q(r['normalized_gram_operator_upper']) for r in rows)),
                curvature_upper=None if any(z is None for z in cc) else str(max(map(Q,cc))),
                active_static_contacts_and_other_active_regions_still_required=True)
