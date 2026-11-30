#!/usr/bin/env python3
"""Directed bounds for the exact continuous, half-turn q20 collar family (R132)."""
import argparse
from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path
from cut_mean_interval import I, D, angle_table, means
from resume import SCRIPTS, digest, read, verified

def absmax(a):
    return F(max(abs(a.l),abs(a.h)),D)
def lower(v):
    return F(v.l,D)
def box(a,b):
    return I(I(a).l,I(b).h)
def pair(a):
    return [float(lower(a)),float(F(a.h,D))]
def exlower(x):
    return sum(F(x)**n/factorial(n) for n in range(120))

def certify(archive):
    _,H=verified(archive);dat=read(archive/'q20-H.json');c=dat['cut'];freq=dat['modes']
    cfg=read(archive/'q20-actual-coupled/effective-tail-config.json')
    assert cfg['capMode']=='cut-preserving' and cfg['orientation']==1
    rvals=[F(3,10),F(cfg['rCut']),F(c['radius'])]
    wvals=[F(2,25),F(cfg['wCut']),F(c['backgroundSlope'])]
    r=box(min(rvals),max(rvals));w=box(min(wvals),max(wvals))
    E=1+w*w;sq=E.sqrt()
    zs=I(F('5925978151124211/72057594037927936'))
    slopes=list(map(I,dat['Hs']));angles=angle_table();out={}
    for name,H0 in [('worker',H),('signed_prefix',[-v for v in dat['H']])]:
        h=list(map(I,H0));a=[sq*s/w for s in slopes]
        P=[-m*x/(r*w) for m,x in zip(freq,h)];Pt=[m*x for m,x in zip(freq,P)]
        p=sum(map(absmax,P));pt=sum(map(absmax,Pt));ko=sum(map(absmax,a))
        dev=sum(absmax(x+E*y) for x,y in zip(a,Pt));up_theta=sum(absmax(m*w*x) for m,x in zip(freq,a))
        coeff=sum(x*x+E*y*y+2*x*z for x,y,z in zip(a,P,Pt))/4
        assert lower(coeff)>F('-.032') and F(coeff.h,D)<F('-.0318')
        assert p<F('.236') and pt<F('.579') and ko<F('.431') and dev<F('.153') and up_theta<F('.086')
        # Uniform continuous turning mean for c/w-1=+-1/20, any amplitude t in [0,1].
        lim=F(1,20);K=lim+ko;T=2*K+K*K+absmax(E)*p*p
        ab=absmax(w*w)*T;S=1-absmax(w*w)*p*p;sm=lower(I(1-ab).sqrt());sp=absmax(I(1+ab).sqrt())
        fc=ab*(2+sp)/(2*sm*(1+sm)**2);gc=absmax(w*w)*(p*p+T/(1+sm))/(S*sm)
        rem=T*fc+(1+K)*pt*gc
        upper_minus=-lim+lim*lim/2+rem;lower_plus=lim+lim*lim/2+lower(coeff)-rem
        assert upper_minus<F('-.04') and lower_plus>F('.01') and rem<F('.009')
        Amin=1-lim-dev;Dmin=1-ab;Emax=absmax(E);Dmax=1+ab
        assert Amin>F('.797') and Dmin>F('.991')
        om=(1-absmax(w*w)*(1+K)*pt/S)/absmax(I(Dmax).sqrt())
        omega_upper=(1+absmax(w*w)*(1+K)*pt/S)/lower(I(Dmin).sqrt())
        curve_radius=lower(r)*lower(I(S).sqrt())/omega_upper
        assert om>F('.98') and omega_upper<F('1.011') and curve_radius>F('.29')
        # Principal-curvature bounds in the original physical orthonormal frame.
        angular_lo=lower(w)*Amin/(absmax(r)*absmax(I(Emax*Dmax).sqrt()))
        angular_hi=absmax(w)*(1+lim+dev)/(lower(r)*lower(I(lower(E)*Dmin).sqrt()))
        mix=(up_theta+absmax(w)*p)/(lower(r)*lower(I(Dmin).sqrt()))
        Kg=-7*w*w/(r*r*E*E)
        Kg_export=w*I(c['backgroundSecond'])/(r*E*E)
        kglo=min(lower(Kg),lower(Kg_export));kghi=max(F(Kg.h,D),F(Kg_export.h,D))
        assert F('-.492')<kglo<=kghi<F('-.491') and mix**2< -kghi
        krr=-kglo/angular_lo
        curvature=max(krr+mix,angular_hi+mix)
        assert curvature<F('2.75')
        # e^(1/8)<8/7 by comparison with the geometric series, all modes nonnegative.
        weight=[F(8,7)**m for m in freq]
        cP=sum(z*absmax(x) for z,x in zip(weight,P));cPt=sum(z*absmax(x) for z,x in zip(weight,Pt))
        shifts=[I(F('5.9e-13')),I(F('6.2e-13'))]
        cK=absmax(sq*zs/w-1)+F('6.2e-13')/lower(w)+sum(z*absmax(x) for z,x in zip(weight,a))
        cT=2*cK+cK*cK+Emax*cP*cP;cU=absmax(w*w)*cT;cS=1-absmax(w*w)*cP*cP
        cD=lower(I(1-cU).sqrt())
        B=(1+(1+absmax(w*w)*(1+cK)*cPt/cS)/cD)/lower(w*w)
        err=2*B/(exlower(48)-1)
        assert cU<F('.02') and cS>F('.999') and B<316 and err<F('1e-18')
        m384=means(h,slopes,freq,zs,r,w,angles,shifts)
        mcont=[box(lower(x)-err,F(x.h,D)+err) for x in m384]
        assert F(mcont[0].h,D)<F('-1.7e-13') and lower(mcont[1])>F('2.0e-13')
        midpoint=absmax(sum(h[i] for i,m in enumerate(freq) if m%4==2))
        midpoint_lo=abs(lower(sum(h[i] for i,m in enumerate(freq) if m%4==2))) if all(I(x).l==I(x).h for x in H0) else None
        assert midpoint_lo is not None and midpoint_lo>F('.002465') and midpoint_lo==midpoint
        b=F('.29');distance=midpoint_lo*b/absmax(I(midpoint_lo**2+b*b).sqrt())
        assert distance>F('.00246')
        out[name]=dict(Kosc=float(ko),P=float(p),Pt=float(pt),Aosc=float(dev),radial_theta=float(up_theta),quadratic_coeff=pair(coeff),
            remainder=float(rem),minus_upper=float(upper_minus),plus_lower=float(lower_plus),A_min=float(Amin),D_min=float(Dmin),omega_min=float(om),omega_max=float(omega_upper),horizontal_radius_min=float(curve_radius),
            principal_angular_lower=float(angular_lo),principal_angular_upper=float(angular_hi),mixed_abs=float(mix),meridian_abs=float(krr),curvature_operator_upper=float(curvature),
            K_range=[float(kglo),float(kghi)],strip_P=float(cP),strip_Pt=float(cPt),strip_K=float(cK),strip_D_distance_to_1=float(cU),
            strip_S_abs_lower=float(cS),strip_normalized_turning_abs_upper=float(B),quadrature_error_upper=float(err),
            continuous_normalized_mean_endpoint_boxes=[pair(v) for v in mcont],material_displacement_per_t_lower=float(midpoint_lo),unmarked_cut_hausdorff_per_t_lower=float(distance))
    return dict(scope='Q20 continuous circle and a common one-sided physical collar at all amplitudes. Exact rational/directed assertions; displayed numbers rounded.',
                original_trace_sha256=digest(archive/'q20-H.json'),full_worker_summary_sha256=digest(archive/'q20-actual-coupled/summary.json'),
                radius_range=pair(r),slope_range=pair(w),exact_hull={'radius':r.show(),'w':w.show()},
                exact_source_controls={'rCut':str(rvals[1]),'wCut':str(wvals[1]),'capMode':cfg['capMode']},rows=out)

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--archive',type=Path,required=True)
    print(json.dumps(certify(a.parse_args().archive.resolve()),indent=2))
