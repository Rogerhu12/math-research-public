"""Verify the physical seam chart and bound affine combinations of both actual boundary two-jets."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path
import numpy as np


def read(path):return json.loads(path.read_bytes())
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def up(x):return math.nextafter(float(x),math.inf)
def down(x):return math.nextafter(float(x),-math.inf)


def sqrt_up(x):
    assert x>=0
    d=1<<160
    n=math.isqrt((x*d*d).numerator//(x*d*d).denominator)
    return Q(n+int(n*n<x*d*d),d)


def sqrt_low(x):
    y=sqrt_up(x)
    return y if y*y==x else y-Q(1,1<<160)


def atlas_check(tensor,physical,fixed):
    parameters=read(fixed)['physical_cut'];R,W=Q(parameters['radius']),Q(parameters['backgroundSlope'])
    E=1+W*W
    with np.load(tensor) as z: stored=list(map(Q,z['radius_jets'][:,0,-1]))
    profile=read(physical)['profile'];rs=Q(profile['exact_terminal_atlas_rs']);rss=Q(profile['exact_terminal_atlas_rss'])
    assert stored[1]==rs<0 and stored[2]==rss==0
    # Reproduce the exact intervals evaluated by v1's number(E), iv.sqrt and iv.neg.
    if Q(float(E))==E:el=eh=float(E)
    else:el,eh=down(E),up(E)
    sl,sh=-up(math.sqrt(eh)),-down(math.sqrt(el))
    assert Q(sl)<=1/rs<=Q(sh) and Q(el)<=1/(rs*rs)<=Q(eh)
    return R,E,rs,dict(physical_sha=sha(physical),fixed_target_sha=sha(fixed),rs_hex=float(rs).hex(),rs_exact=str(rs),rss=str(rss),
        s_r_exact=str(1/rs),s_r_squared_exact=str(1/(rs*rs)),v1_sr_hex=[sl.hex(),sh.hex()],v1_squared_hex=[el.hex(),eh.hex()],both_contained=True)


def shoulder_second(tensor,rs,E,R):
    with np.load(tensor) as t:jets=t['jets'][:,:,-1];odd=t['odd'];even=t['even']
    m=len(odd);jz=2*m
    bounds=[]
    for i,j in ((2,0),(1,1),(0,2)):
        # Fourier coefficients of x+iy in the fixed Cartesian frame; |c+|+|c-|=max(|xk|,|yk|).
        xy=sum(max(abs(Q(x)),abs(Q(y)))*int(k)**j for x,y,k in zip(jets[i,:m],jets[i,m:jz],odd,strict=True))
        z=(abs(Q(jets[i,jz])) if j==0 else Q(0))+sum(abs(Q(v))*int(k)**j for v,k in zip(jets[i,jz+1:],even,strict=True))
        bounds.append((xy**2+z**2)/rs**(2*i)/(E**i*R**(2*j)))
    return sqrt_up(bounds[0]+2*bounds[1]+bounds[2])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','cap','shoulder-dir','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--physical-sha256',required=True,help='Published physical metric transfer receipt for the supplied tensor')
    a=p.parse_args(); s=a.shoulder_dir
    reg=read(a.registration);cap=read(a.cap);rim=read(s/'rim.json');phys=read(s/'physical.json');tensor=s/'tensor.npz'
    assert sha(a.cap)==reg['cap'] and sha(tensor)==reg['tensor']==rim['tensor']
    assert phys['physical_metric_transfer_paid'] and sha(s/'physical.json')==a.physical_sha256
    assert read(s/'geometry.json')['data_sha256']==reg['tensor']
    R,E,rs,atlas=atlas_check(tensor,s/'physical.json',s/'fixed-target.json')
    e=max(Q(cap['metric_upper']),Q(phys['full_physical_metric_upper'])); d={k:Q(v) for k,v in reg['full_cartesian_sup_upper'].items()}
    dj=sqrt_up(d['r']**2/E+d['theta']**2/R**2)
    eps=e+dj**2/4
    dh=sqrt_up(d['rr']**2/E**2+2*d['rtheta']**2/(E*R**2)+d['thetatheta']**2/R**4)
    m=sqrt_low(1-eps); assert m>0 and dj<m
    # In material unit coordinates, |projection_Tlambda n_c| <= ||Jlambda-Jc||/sigma_min(Jlambda).
    # Relative orientation stays positive along the nondegenerate segment, and chord <= sqrt(2) sin(angle).
    dn=sqrt_up(Q(2))*dj/m
    hs=shoulder_second(tensor,rs,E,R)
    # B_lambda(v,v) uses the same second-coordinate derivative as the endpoint, tested against its own normal.
    K=(Q(cap['K_upper'])*(1+Q(cap['metric_upper']))+dh+(hs+dh)*dn)/(1-eps)
    rsphere=sqrt_up(Q(rim['horizontal_radius_upper'])**2+Q(rim['absolute_z_upper'])**2)
    support=Q(rim['support_lower'])-rsphere*dn-d['X']
    threshold=Q(1,10**6)
    # A sufficient common operator-norm slack on actual derivative errors about the interpolated first jet.
    # eps+2 sqrt(1+eps) b+b²<=threshold. Rationalize the root difference for a certified lower value.
    extra=(threshold-eps)/(sqrt_up(1+threshold)+sqrt_up(1+eps))
    assert 0<extra and K<Q('3.35') and support>Q(1)/Q('3.35')
    rec=dict(registration=sha(a.registration),cap=reg['cap'],tensor=reg['tensor'],source=sha(Path(__file__)),atlas=atlas,
        normalized_first_jet_difference_upper=up(dj),endpoint_metric_max_upper=up(e),interpolated_metric_error_upper=up(eps),
        normalized_second_jet_difference_upper=up(dh),normalized_shoulder_second_Frobenius_upper=up(hs),
        normal_difference_from_each_endpoint_upper=up(dn),principal_curvature_upper=up(K),support_lower=down(support),
        origin_radius_upper=up(rsphere+d['X']),extra_first_derivative_margin_lower=down(extra),
        scope='All positions, first and second jets obtained by a constant convex combination of the two real seam traces at each angle. A collar with varying weight or actual interior and a global embedding require separate estimates.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(rec,indent=2,allow_nan=False)+'\n');print(json.dumps(rec))


if __name__=='__main__':main()
