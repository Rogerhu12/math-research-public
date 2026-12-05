"""Certify an entire Gauss-direction wedge for each pitched cap with rational interval bounds."""
import json
import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path

import numpy as np
import r939_carry_two_substantially_different_spindle_curvatures_across_the_whole_middle_and_refit_the_true_surface_at_fixed_metric as caps


Q=Fraction
SCALE=1<<52


def lo_sqrt(value):
    if value<0:raise ValueError('negative radicand')
    return Q(isqrt(value.numerator*SCALE**2//value.denominator),SCALE)


def hi_sqrt(value):
    root=lo_sqrt(value)
    return root if root*root==value else root+Q(1,SCALE)


def outward(x):return Q(-((-x.numerator*SCALE)//x.denominator),SCALE)


def inward(x):return Q((x.numerator*SCALE)//x.denominator,SCALE)


def cos_lower(x):return 1-x*x/2+x**4/24-x**6/720


def bounds(S,a,h0,h1,p,Nh,Nx):
    if not (0<a<1 and 0<h0<=h1 and 0<=p<1):raise ValueError('cap input chart')
    cert=[];curvature=Q(0);largest=Q(0);mincos=Q(1);maxs=Q(0)
    for k in range(Nh):
        hm=h0+(h1-h0)*k/Nh;hp=h0+(h1-h0)*(k+1)/Nh
        T=Q(0);minZ=Q(1)
        for ix in range(Nx):
            x0=a*ix/Nx;x1=a*(ix+1)/Nx
            sn=outward(x1-x1**3/6+x1**5/120);d=inward(1-sn*sn)
            cos0=1-x0*x0/2+x0**4/24
            cv=cos_lower(a)/cos0
            vmax=hi_sqrt(2*(1-cv)/(1-a*a/12))
            jnum=d-p*p-hp*hp*d*(1-d)
            if jnum<=0 or 1-hp**2*sn**2<=0:raise ValueError('cap radius velocity domain')
            az=outward((vmax+p*x1/(d-p*p))/hm+p*hp*sn/lo_sqrt(jnum))
            if az>=Q(3,2):raise ValueError('normal longitude could leave its single sheet')
            nz=inward(lo_sqrt(1-hp**2*sn**2)*cos_lower(az))
            if nz<=0:raise ValueError('normal longitude too wide')
            minZ=min(minZ,nz);T=max(T,outward(hp*sn/nz))
        # For every Gauss vector in the spherical convex wedge N_z>0,
        # |N_axis|<=T N_z, and N_axis=h sin(x).
        sin2=T*T/((1+T*T)*hm**2);d=1-sin2
        if d<=0:raise ValueError('Gauss-convex extension reaches a material pole')
        test=[]
        for H in (hm**2,hp**2):
            den=d-p*p-H*d*(1-d)
            if den<=0:raise ValueError('normal wedge leaves the regular helical band')
            diff2=(H+1/H+4*p*p-2)/den
            if diff2<0:raise ArithmeticError('invalid principal difference')
            top=(hi_sqrt(4+diff2)+hi_sqrt(diff2))/(2*S)
            test.append(top);curvature=max(curvature,top)
        mincos=min(mincos,minZ);largest=max(largest,T);maxs=max(maxs,sin2)
        cert.append(dict(h=float(hm),hh=float(hp),wedge=[str(T.numerator),str(T.denominator)],
                    min_z=float(minZ),extended_d=float(d),curvature=float(max(test))))
    result=dict(abs_eta_bound=float(a),S_lower=float(S),h_box=[float(h0),float(h1)],pitch_upper=float(p),
                min_normal_vertical=float(mincos),max_wedge_slope=float(largest),max_sin_squared_extension=float(maxs),
                curvature_upper=[str(curvature.numerator),str(curvature.denominator)],
                curvature=float(curvature),radius_lower=float(1/curvature),
                passes=bool(curvature*Q(716,1000)<1),slices=cert)
    return result


def run(cfg,out):
    donor=caps.offsets.Donors(cfg);oldflat=donor.flat
    donor.flat=donor.verified
    with np.load('before/offset-world-1/new-spindle-0.npz') as f:coef=f['coef'].copy()
    pad=Q(1,10**9);S=Q.from_float(donor.cap.S)-pad
    outp=dict(checked=[],retained_cut=donor.flat)
    for index,(target,pitch,width) in enumerate(cfg['screw_plans']):
        outer=caps.cap_bound(donor,coef,target);two=[]
        for i in range(2):
            d=outer[i]
            h0=Q.from_float(d['h_lower'])-pad
            h1=Q.from_float(d['h_upper'])+pad
            a=Q.from_float(d['absolute_eta_upper'])+pad
            rec=bounds(S,a,h0,h1,Q.from_float(abs(pitch[i]))+pad,cfg['wedge_h_boxes'],cfg['wedge_x_boxes'])
            two.append(rec)
            print('HELICAL_WEDGE',index,i,json.dumps({k:v for k,v in rec.items() if k not in ('slices','curvature_upper')}),flush=True)
        outp['checked'].append(two)
        (out/'summary.json').write_text(json.dumps(outp,indent=2)+'\n')
    donor.flat=oldflat


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
