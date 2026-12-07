"""The two actual undeformed images cannot share a material metric within two parts per million."""
import json
from pathlib import Path
from flint import arb,ctx
ctx.prec=160
q=arb
def model(k,r):
    # Hyperbolic disk area divided by pi.
    return 4*(k.sqrt()*r/2).sinh()**2/k
def bounds(x):
    return [float(x.lower()),float(x.upper())]
def main():
    C=q(368)/100;src=q(42)/100;end=q(149)/100;be=q(2);h=q(394)/100;R=q(2);ell=q(1)/100000
    r=q(45)/1000;depth=q(902)/10000;eps=q(2)/1000000;L=((1+eps)/(1-eps)).sqrt();l=L*r
    source_k=q(9979)/10000;detect=q(948)/1000
    assert depth-2*r>ell
    min_k=r.cos()/(2-r.cos())
    assert min_k>source_k
    srcA=model(source_k,r)
    termA=L**2*model(detect,l)
    flatA=L**2*(l**2+model(q(1),l))/2
    assert srcA>termA and srcA>flatA
    angular=(2*detect/(1+detect)).acos()+l
    near=(C*C+src**2).sqrt()+2*(depth*(1-1/R)+ell/(2*R))
    far=(C*C+(end-2*angular)**2).sqrt()
    same=R*be+ell-be+2*angular
    assert same<C/L and far>L*near and h>L*near and end-2*angular>0
    r0=q(993639)/1000000
    assert r<q.pi()*r0
    rec=dict(epsilon=bounds(eps),bilipschitz=bounds(L),source_radius=bounds(r),source_depth=bounds(depth),
       source_min_negative_curvature=bounds(min_k),source_area_over_pi_lower=bounds(srcA),
       transformed_negative_area_upper=bounds(termA),transformed_half_flat_area_upper=bounds(flatA),
       area_factor_excess=bounds(srcA/termA-1),landmark_azimuth_radius=bounds(angular),
       initial_marker_path_upper=bounds(near),target_same_elbow_distance_upper=bounds(same),true_terminal_distance_lower=bounds(far),
       passing_shortest_path_upper=bounds(L*near),incompatible_length_gap=bounds(far-L*near),
       scope='The fixed initial and terminal undeformed inward-elbow images. Any material homeomorphisms and any comparison metric. Changed physical shapes require new area and separation bounds.')
    out=Path('result');out.mkdir(exist_ok=True)
    (out/'intrinsic-ball-area-and-distance-obstruction.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('INWARD_ALL_MATERIAL_TWO_PPM_OBSTRUCTION',json.dumps(rec),flush=True)
if __name__=='__main__':main()
