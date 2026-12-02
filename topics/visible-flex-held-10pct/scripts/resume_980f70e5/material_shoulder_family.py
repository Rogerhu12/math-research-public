"""Combine the fixed material metric, full two-jet joins, two pole disks and four identifiable curvature peaks."""
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from cartesian_band_domain import read,sha,up,low,sqrt_up


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('shoulder','cap','shoulder-metric','cap-metric','shoulder-geometry','cap-geometry',
                'padded','fixed-shoulder','physical','phase','out'):
        p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();SM=read(a.shoulder_metric);CM=read(a.cap_metric);SG=read(a.shoulder_geometry);CG=read(a.cap_geometry)
    S=sha(a.shoulder);C=sha(a.cap);pad=read(a.padded.with_suffix('.json'));fixed=read(a.fixed_shoulder);phy=read(a.physical);phase=read(a.phase)
    assert SM['tensor']==S==pad['unmodified_tensor'] and CM['shoulder']==CG['shoulder']
    # The cap was originally certified against another material shoulder with identical complete terminal data.
    # The full new Cartesian rim and atlas match this exact cap below.
    assert CM['cap']==C==CG['cap'] and CG['certificate']==CM['base_certificate']
    assert SG['data_sha256']==pad['arrays']==sha(a.padded) and SG['success'] and SG['failed_boxes']==0 and SG['excluded_center_width']==0
    assert SM['complete_spans']>0 and SM['full_physical_Gram_upper']<1e-6 and CM['whole_continuous_cap_metric']<1e-6 and CG['positive'] and SM['physical']==sha(a.physical)
    assert SM['fixed_metric']==CM['metric']
    with np.load(a.shoulder) as z,np.load(a.padded) as padded, np.load(a.cap) as cap:
        for key in z.files:
            if key not in ('core_coefficients','core_frequencies'):assert np.array_equal(z[key],padded[key])
        n=len(z['core_coefficients'])
        assert np.array_equal(z['core_frequencies'],padded['core_frequencies'][:n]) and np.array_equal(z['core_coefficients'],padded['core_coefficients'][:n]) and not np.any(padded['core_coefficients'][n:])
        assert np.array_equal(z['jets'][:,:,-1],cap['terminal_shoulder']) and z['radius_jets'][1,0,-1]==cap['rs'] and z['radius_jets'][2,0,-1]==0
        assert SM['complete_spans']==len(z['knots'])-1
        assert np.array_equal(z['odd'],cap['odd']) and np.array_equal(z['even'],cap['even'])
        assert sgstart(SG,z) and F(z['chart_warp'].item())==F(.45299999999999996)
        cf=list(map(F,z['core_coefficients']));freq=z['core_frequencies'];disk=F(cap['knots'][0]);pole=F(cap['pole'].item())
    assert phase['tensor']==fixed['tensor']==SM['original'] and phase['global_metric']==SM['fixed_metric']==fixed['metric']
    eps=max(F(SM['full_physical_Gram_upper']),F(CM['whole_continuous_cap_metric']))
    r=F(fixed['physical_radius_upper']);w=F(fixed['material_chart_warp_magnitude_upper'])
    hp=max(map(lambda v:abs(F(v)),phy['profile']['coordinate_derivative_interval']))
    det=(1+eps)**2*hp**2*r**2*(1+w)**2
    k0=F(SG['thresholds']['curvature']);margin=F(SG['bounds']['curvature_psd_det_lower'])
    shoulderK=k0-margin/(2*k0*det)
    K=max(shoulderK,F(CG['shape_bounds']['K']))
    R=max(F(SG['bounds']['radius_upper']),F(CG['shape_bounds']['radius']))
    support=min(F(SG['bounds']['support_lower']),F(CG['shape_bounds']['support']))
    assert F(SG['bounds']['area_lower'])>0 and F(CG['shape_bounds']['area'])>0
    # The upper and lower polar graphs use material horizontal coordinates on two exact plane disks.
    rm=F(1,10**36);rb=rm/32;ks=[F(i,10**6) for i in range(3326397,3326401)]
    assert K<ks[0] and rm<disk and 4*rb<rm/4 and pole>0
    height=ks[0]*rb**2/8;db=ks[-1]*rb
    D=2*(R+height);sp=(support-height-R*db)/sqrt_up(1+db**2);reach=min(sp,1/ks[-1])
    hx=1+sum(cf);hy=1+sum(x*(-1)**(int(k)//2) for k,x in zip(freq,cf))
    G=hx-hy
    assert 10*G>D and 10*reach>D and pole>height
    # The positive chart support gives a degree-one radial projection of this compact C2 sphere.
    # The R200 positive-support normal-layer lemma certifies the global reach. Its hypotheses
    # are exactly the displayed positive support and the complete absolute principal-curvature bound.
    out=dict(sources={name:sha(getattr(a,name)) for name in ('shoulder','cap','shoulder_metric','cap_metric','shoulder_geometry','cap_geometry','padded','fixed_shoulder','physical','phase')},
             fixed_metric=SM['fixed_metric'],exact_shared_rim_two_jets=True,exact_flat_pole_radius=str(disk),
             unmarked_shoulder_principal_upper=up(shoulderK),unmarked_cap_principal_upper=up(F(CG['shape_bounds']['K'])),
             unmarked_support_lower=low(support),unmarked_radius_upper=up(R),all_time_marked_metric_upper=up(eps+db*db),all_time_fixed_locally_marked_metric_upper=up(eps),
             material_axis_gap_exact=str(G),diameter_upper=up(D),marked_support_lower=low(sp),principal_curvature_upper=up(ks[-1]),
             reach_lower=low(reach),reach_over_D_lower=low(reach/D),material_displacement_over_D_lower=low(G/D),
             marker_curvatures=[str(k) for k in ks],material_marker_positions=[['north',str(rm/4),'0'],['north','0',str(rm/4)],['north',str(-rm/4),'0'],['south','0','0']],
             support_radius_squared=[str(rb*rb*ks[0]/k) for k in ks],bump_height=str(height),hausdorff_quotient_upper=up(2*height),
             strictly_positive_euclidean_quotient=True,phases='All alpha in [0,pi/2] by conjugating the fixed physical material rotation and compensating the spatial rotation on the planar patches.',
             scope='One marked continuously closed C2 fixed-metric finite family, including all-time metric, reach and displacement inequalities. Asymptotic geometric refinement is separate.')
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out['all_time_marked_metric_upper'],out['reach_over_D_lower'],out['material_displacement_over_D_lower'],out['hausdorff_quotient_upper'])


def sgstart(result,tensor):
    return result['covered_radial_min']==float(tensor['knots'][0])==0 and result['covered_radial_max']==tensor['knots'][-1]


if __name__=='__main__':main()
