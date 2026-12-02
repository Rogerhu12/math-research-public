"""Compare two different closed finite fields on one physical metric using disjoint, certified actual-error intervals."""
import argparse,json,math
from pathlib import Path
import mpmath as mp
import numpy as np
from cartesian_band_domain import read,sha
from tensor_interval_center import CoreLiftIntervals,lower,upper


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('prior','original','shoulder','cap','shoulder-bound','cap-bound','marked','out'):
        p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();prior=read(a.prior.with_suffix('.json'));s=read(a.shoulder_bound);c=read(a.cap_bound);m=read(a.marked)
    assert sha(a.prior)==prior['arrays'] and sha(a.original)==prior['original_shoulder']
    assert s['tensor']==c['shoulder']==m['sources']['shoulder']==sha(a.shoulder) and c['cap']==m['sources']['cap']==sha(a.cap)
    assert s['fixed_metric']==c['metric']==m['fixed_metric']==prior['same_global_metric']
    with np.load(a.original) as z:anchor=CoreLiftIntervals(z,1)
    with np.load(a.prior) as z:dc=z['core_direction'];assert np.array_equal(z['core0'],np.asarray(anchor.coeff,dtype=float))
    iv=mp.iv;theta=iv.pi/6;phi=anchor.phi_point(theta)
    rho=iv.mpf(1);dU=iv.mpf(0)
    for cf,v,k in zip(anchor.coeff,dc,anchor.freq):
        rho+=iv.mpf(cf)*(1-k*k)*iv.cos(k*phi)
        dU+=iv.mpf(float(v))*(1-k*k)*iv.sin(k*phi)/k
    assert lower(rho)>0
    val=(dU/rho)**2
    lo=math.nextafter(float(lower(val)),-math.inf);hi=math.nextafter(float(upper(val)),math.inf)
    # Both families have the same tiny four marked disks away from this equatorial witness.
    # Their additional metric equals db tensor db. The fixed metric dominates the flat metric there.
    b_radius=iv.mpf(1)/10**36/32
    k4=iv.mpf(3326400)/10**6
    marker=(k4*b_radius)**2
    after=max(iv.mpf(s['full_physical_Gram_upper']),iv.mpf(c['whole_cap_Gram_upper']))+marker
    after=math.nextafter(float(upper(after)),math.inf)
    assert after<lo
    out=dict(source=sha(Path(__file__)),first=sha(a.prior),second_shoulder=sha(a.shoulder),second_cap=sha(a.cap),
             before_metric=prior['same_global_metric'],after_metric=s['fixed_metric'],source_tensor=sha(a.original),
             second_shoulder_certificate=sha(a.shoulder_bound),second_cap_certificate=sha(a.cap_bound),marked=sha(a.marked),
             first_witness='s=0, material chart theta=pi/6; tangent is the original unit-speed tangent plus -e_r*delta_phi.',
             first_point_error=[lo,hi],second_maximum_over_all_points_and_times=after,
             guaranteed_absolute_decrease=math.nextafter(lo-after,-math.inf),
             guaranteed_factor_upper=math.nextafter(after/lo,math.inf),
             scope='Strict spatial geometric improvement between these two actual representations on one fixed metric. No infinite sequence or zero limit asserted.')
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(lo,after,out['guaranteed_absolute_decrease'])


if __name__=='__main__':main()
