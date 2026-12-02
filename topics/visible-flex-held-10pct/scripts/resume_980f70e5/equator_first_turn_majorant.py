"""Exact rational majorants for the complete first accelerating meridian piece of the signed equator."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def exp_upper(x):
    term=Q(1);total=term
    for j in range(1,97):
        term=term*x/j;total+=term
    return total+(term*x/97)/(1-x/98)


def upper_decimal(x,n=14):
    den=10**n
    return str(Q(-((-x.numerator*den)//x.denominator),den))


def lower_decimal(x,n=14):
    den=10**n
    return str(Q(x.numerator*den//x.denominator,den))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("definition","fixed","out"):p.add_argument("--"+arg,type=Path,required=True)
    a=p.parse_args();d=json.loads(a.definition.read_bytes());meta=json.loads(a.fixed.read_bytes())
    modes=d.get("frequencies",d.get("core_frequencies"))
    c=list(map(lambda s:Q(float.fromhex(s)),d.get("frozen_coefficients",d.get("core_coefficients_hex"))))
    assert modes==list(range(2,65,2)) and len(c)==len(modes)
    assert 2*sum(z for m,z in zip(modes,c) if m%4==2)==Q(379928727087035074680815062251,1267650600228229401496703205376)
    sigma=Q(3,20);speed=Q(69,20);T=Q(4,125);B=Q(23,100)
    beat=Q(float(.1));cap=Q(meta["turn_caps"][0]);peak=Q(meta["frozen_peak"])
    ell=beat*peak/(cap*(1-beat));acc=cap/ell
    assert 0<ell<T and acc<62
    real=sum(abs((1-m*m)*z) for m,z in zip(modes,c))
    wt=[abs((1-m*m)*z)*exp_upper(sigma*m) for m,z in zip(modes,c)]
    xi=sum(wt);dr=sum(m*x for m,x in zip(modes,wt));rho_phi=dr/(1-xi)
    rmax=1+acc*T**3/6;rpmax=31*T*T;qslope=Q(308,5);qmax=qslope*T
    assert xi<1 and rmax*acc<qslope
    advection=max(1+2*B/(1-B),(qmax+B*B)/(1-B)**2)
    assert advection<speed
    strip=sigma-speed*T;assert strip>0
    source=rho_phi+(1+xi)**2*rmax*rpmax
    aa=source*qslope/(2*(1-B));bb=source*B**2/(1-B)+rpmax*(1+B)
    E=aa*T*T+bb*T
    assert E<B
    # k*exp(-sigma*k) <= 1/(e*sigma); e>27/10 follows already from its fourth partial sum.
    v=(aa*T**3/3+bb*T*T/2)/(Q(27,10)*strip)+(1+real)**2*rmax*31/(1-B)*(qslope*T**4/4+B**2*T**3/3)+31*(1+B)*T**3/3
    assert v<1 and real<1
    L=(1+real)*max(qmax,E*E)/(1-v);N=(1+v)/(1-real)
    K=max(L,N)+E
    hmin=1-sum(map(abs,c));gmax=1+sum(abs(z)*(1+m) for m,z in zip(modes,c))
    tilt=T*L;Tdiff=T*E;horizontal=T*tilt;rad=gmax+horizontal
    polar=hmin-horizontal-gmax*Tdiff
    jac=polar*(1-tilt**2/2)-rad*tilt*Tdiff
    support=hmin-T-gmax*T*(L+E)
    assert K<Q(333,100) and min(polar,jac,support)>0
    report=dict(source=sha(Path(__file__)),definition=sha(a.definition),fixed=sha(a.fixed),
        signed_curve=d.get("source_npz",d.get("source_trial")),meridian_first_piece_exact=str(ell),
        support_density_real_fluctuation_upper=upper_decimal(real),support_density_strip_fluctuation_upper=upper_decimal(xi),
        logarithmic_density_derivative_upper=upper_decimal(rho_phi),strip_start=str(sigma),strip_at_least=str(strip),
        advection_column_norm_upper=upper_decimal(advection),tentative_Wiener_radius=str(B),
        majorant_quadratic=upper_decimal(aa),majorant_linear=upper_decimal(bb),
        actual_Wiener_norm_upper=upper_decimal(E),real_v_upper=upper_decimal(v),
        L_abs_upper=upper_decimal(L),N_abs_upper=upper_decimal(N),absolute_principal_curvature_upper=upper_decimal(K),
        projected_angle_numerator_lower=lower_decimal(polar),height_and_angle_jacobian_lower=lower_decimal(jac),
        radial_support_lower=lower_decimal(support),symmetric_signed_equatorial_collar=True)
    a.out.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))

if __name__=="__main__":
    main()
