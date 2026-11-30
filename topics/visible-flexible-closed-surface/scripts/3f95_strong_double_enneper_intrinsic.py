"""Directed intrinsic length and area defects for the literal thick-shoulder images."""
from pathlib import Path
import importlib.util
import hashlib
import argparse
import json
import numpy as np

p=Path(__file__).with_name('3f95_strong_double_enneper_mark_proof.py')
sp=importlib.util.spec_from_file_location('mark_proof',p)
M=importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)
G,I=M.G,M.I


def prove(N,Mang):
    assert N&(N-1)==0 and Mang&(Mang-1)==0
    H=M.Original(max(N,8192))
    h=G.rat(G.L)/N
    C1,S1=G.trig_table(Mang,1,True),G.trig_table(Mang,1,False)
    C2,S2=G.trig_table(Mang,2,True),G.trig_table(Mang,2,False)
    end_lengths=[I(0.),I(0.),I(0.)]
    integrated_derivative=I(np.zeros(Mang))
    peak=0.
    area_deficit=I(np.zeros(Mang))
    area_target=I(0.)
    for start in range(0,N,32):
        j=np.arange(start,min(N,start+32))
        x=(I(j,j+1)/N)[:,None]
        r,rs,zs,(pp,ps),(bb,bs)=H.coeff(x)
        e,g=H.metric(x)
        E,F,A=H.metric(x,C1,S1,C2,S2)
        Eu=-6*zs*bs*S1-6*(-2*rs*ps+bs.square()/2)*S2
        rootE=E.sqrt()
        integrand=(Eu/(2*rootE))*h
        p0=H.metric(x,I(1.),I(0.),I(1.),I(0.))[0].sqrt()
        p1=H.metric(x,I(-1.),I(0.),I(1.),I(0.))[0].sqrt()
        schur=A-F.square()/E
        assert np.min(schur.l)>0
        normal=F/rootE
        for i in range(len(j)):
            step=integrand[i]
            shell=integrated_derivative+I(np.minimum(0,step.l),np.maximum(0,step.h))
            gradients=(1+(shell-normal[i]).square()/schur[i]).sqrt()
            peak=max(peak,float(np.max(gradients.h)))
            integrated_derivative+=step
            for k,row in enumerate((p0,p1,e.sqrt())):
                end_lengths[k]+=row[i,0]*h
        # The arithmetic angular trace mean of the normalized original Gram is
        # exactly 2. Calculate its area deficit with a nonnegative numerator.
        ee=E/e;gg=A/g
        off=F/(e*g).sqrt()
        disc=(ee-gg).square()/4+off.square()
        det=(ee*gg-off.square()).sqrt()
        density=(e*g).sqrt()
        defect=density*disc/(det+(ee+gg)/2)
        for i in range(len(j)):
            area_deficit+=defect[i]*h
            area_target+=density[i,0]*h
    accum=I(0.)
    for j in range(Mang):
        accum+=area_deficit[j]
    relative_deficit=accum/Mang/area_target
    long,short,ref=end_lengths
    ratio=long/I(peak)/short
    lower=(ratio.square()-1)/(ratio.square()+1)
    # Above interval division is valid but correlates ratio twice. Both
    # endpoints below remain outward, or apply the increasing rational map.
    x=I(ratio.l)
    lower=(x.square()-1)/(x.square()+1)
    fixed=1-(short/ref).square()
    out=dict(radial=N,angular=Mang,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        long_path_lower=float(long.l),short_path_upper=float(short.h),reference_meridian_lower=float(ref.l),
        gradient_norm_upper=peak,long_intrinsic_distance_lower=float((long/I(peak)).l),
        any_fixed_target_error_lower=float(lower.l),frozen_mean_target_error_lower=float(fixed.l),
        area_deficit_lower=float(relative_deficit.l),area_deficit_upper=float(relative_deficit.h))
    assert out['frozen_mean_target_error_lower']>.12 and out['any_fixed_target_error_lower']>.09
    assert out['area_deficit_lower']>.004
    return out


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--radial',type=int,default=1024)
    ap.add_argument('--angular',type=int,default=256)
    a=ap.parse_args()
    print(json.dumps(prove(a.radial,a.angular),sort_keys=True))
