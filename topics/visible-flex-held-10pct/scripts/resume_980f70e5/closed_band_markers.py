"""Install explicit C3 curvature markers on the two actual fixed flat disks of an already closed band."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import numpy as np
from cartesian_band_domain import sha,read,up,low,sqrt_up


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('curvature','cap','tensor','shoulder','placement','area','domain','out'):
        p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cur=read(a.curvature);whole=cur['whole_surface'];cap=read(a.cap/'cap.json')
    cc=read(a.cap/'continuous.json');sh=read(a.shoulder);place=read(a.placement);area=read(a.area)
    dom=read(a.domain);assert cur['domain']==sha(a.domain)==area['domain']
    assert cur['certified'] and cur['rejected_boxes']==0 and cur['cap']==sha(a.cap/'cap.json')==place['cap']
    assert cap['deep']==sha(a.cap/'continuous.json') and cc['fixed_cuff_bounds']==cap['positive_fixed_cuff']
    assert whole['placement']==sha(a.placement)==area['placement'] and cur['area_certificate']==sha(a.area)
    assert whole['shoulder']==sha(a.shoulder) and cur['tensor']==sha(a.tensor)==sh['tensor']==place['tensor']
    assert cc['field']==cur['field']==cap['field']==sh['field'] and cap['metric']==sh['metric']
    radius=Q(1,10**36);cuff=Q(cap['positive_fixed_cuff'][0]);assert 0<radius<cuff
    # Center offsets are measured in the flat material Cartesian chart, relative to the true axis of each pole.
    centers=[('upper',radius/4,0),('upper',0,radius/4),('upper',-radius/4,0),('lower',0,0)]
    rstar=radius/32;ks=[Q(n,10**6) for n in range(3326397,3326401)]
    assert Q(whole['full_K_upper'])<ks[0] and all(0<x<y for x,y in zip(ks,ks[1:]))
    for i,(pole,x,y) in enumerate(centers):
        assert x*x+y*y<(cuff-rstar)**2
        for p0,x0,y0 in centers[:i]:
            if pole==p0:assert (x-x0)**2+(y-y0)**2>(2*rstar)**2
    # Each bump is b = k_j R_j^2/8 * (1-r^2/R_j^2)_+^4. Local exact values avoid absorption into O(1) pole heights.
    r2=[rstar**2*ks[0]/k for k in ks];B=ks[0]*rstar**2/8;V=ks[-1]*rstar
    D=Q(whole['diameter_upper'])+2*B;L=Q(place['aligned_origin_radius_upper'])+Q(dom['actual_position_padding_upper'])
    source_support=Q(whole['support_lower']);support=(source_support-B-L*V)/sqrt_up(1+V**2)
    pole_min=Q(place['aligned_cap_pole_height'][0]);assert pole_min>0 and support>0
    rho=min(support,1/ks[-1]);assert 10*rho>D
    with np.load(a.tensor) as z:
        freq=z['core_frequencies'];cf=z['core_coefficients'];assert np.all(freq%2==0)
        hx=1+sum(map(Q,cf));hy=1+sum(Q(x)*((-1)**(int(k)//2)) for k,x in zip(freq,cf,strict=True))
    G=hx-hy;assert G==Q(sh['analytic_core_axis_gap_exact']) and 10*G>D
    # F_0 and F_{pi/2} have different z=0 sections. Distinct peak curvatures above the entire unmarked range
    # identify the four affine-independent, spatially fixed peaks; compactness of O(3) and bounded translations
    # make the rigid-motion quotient Hausdorff distance strictly positive.
    out=dict(source=sha(Path(__file__)),curvature=sha(a.curvature),cap=sha(a.cap/'cap.json'),deep=sha(a.cap/'continuous.json'),area=sha(a.area),domain=sha(a.domain),tensor=sha(a.tensor),shoulder=sha(a.shoulder),placement=sha(a.placement),actual_fixed_disk_radius_lower=str(cuff),installation_radius=str(radius),marker_radius_squared=list(map(str,r2)),marker_principal_at_peaks=list(map(str,ks)),centers_relative_to_actual_axes=[[s,str(x),str(y)] for s,x,y in centers],peak_height_exact=str(B),slope_bound=str(V),old_flat_metric_relative_error_upper=up(V**2),first_reference_g_on_disks='The original polar Euclidean g: local relative error |db|^2. Off the four disks the original reference g is unchanged.',optional_fixed_marker_reference='I+db tensor db in each fixed material disk and the existing g elsewhere. Exact metric on the four fixed disks at every phase. This is a different fully specified fixed target.',whole_support_lower=low(support),whole_K_upper=up(ks[-1]),whole_diameter_upper=up(D),whole_reach_lower=low(rho),whole_reach_over_diameter_lower=low(rho/D),actual_equator_support_x=str(hx),actual_equator_support_y=str(hy),actual_material_gap_over_diameter_lower=low(G/D),unmarked_to_marked_Hausdorff_upper=up(B),noncongruent_endpoint_Hausdorff_upper=up(2*B),noncongruent_endpoint_Hausdorff_strictly_positive=True,scope='Whole, explicit marked C2 closed embedded phase family. No proof of global 1e-6 relative metric or of fixed-reference convergence.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');print(json.dumps({k:out[k] for k in ('whole_K_upper','whole_reach_over_diameter_lower','actual_material_gap_over_diameter_lower','noncongruent_endpoint_Hausdorff_upper','old_flat_metric_relative_error_upper')}))
if __name__=='__main__':main()
