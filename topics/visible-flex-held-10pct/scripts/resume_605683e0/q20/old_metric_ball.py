"""Area comparison on a certified positive-curvature band of the R127 q20 tail."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from old_metric_curvature import PORT, change, digest, point_integrator


TENSOR = 'e8d758d74170402e3a3f9a0031a30fd47cc7bed3fc6e67c0fa848c306bf6f315'
SINGLE = 'e6353ee50e6158b39c7915536aa1d380dc65f565cbf5b5e9e083b9fd96d30dbd'
FINAL = 'ef338ed32fdf111699f742d7e4f0514c5503cee10e0bed1de839e27aa92b49c6'


def band_source():
    s = point_integrator().split('# n>=16:')[0]
    s = change(s, 'for n in range(N):', '''proof = json.loads((a.input.parent/'single.json').read_text())
def saved(key):
    a,b = (Fraction(proof[key][ind]) for ind in ('lower_exact','upper_exact'))
    return interval(lower(iv.mpf(a.numerator)/a.denominator),upper(iv.mpf(b.numerator)/b.denominator))
r1 = saved('r1'); lam = saved('normalization')
lo_panel = 96*a.panels//128; hi_panel = 124*a.panels//128
klow = mp.inf; khigh = -mp.inf
for n in range(1):''')
    s = change(s, '    for j in range(9):', '    for j in range(2):')
    s = change(s, '            vals = [A,B,w*A,w*B]', '''            if j == 1 and panel == lo_panel:
                rlower = r1 + cell_sum[0] + lam*cell_sum[1]
            if j == 1 and panel == hi_panel:
                rupper = r1 + cell_sum[0] + lam*cell_sum[1]
                break
            if j == 1 and lo_panel <= panel < hi_panel:
                # A above is a *panel average*. Retain pointwise A through the
                # identity k_meridian = 8/(1+8 lambda B E^(3/2)/(w z')).
                assert lower(dz)>0
                r_before = r1+cell_sum[0]+lam*cell_sum[1]
                r_after = r_before+(A+lam*B)/a.panels
                radius = interval(lower(r_before),upper(r_after))
                K = (w/(radius*iv.sqrt(E)))*8/(1+8*lam*B*E*iv.sqrt(E)/(w*dz))
                klow = min(klow,lower(K)); khigh = max(khigh,upper(K))
            vals = [A,B,w*A,w*B]''')
    return s+'''def bound(z):
    return [str(Fraction.from_float(math.nextafter(float(lower(z)),-math.inf))),
            str(Fraction.from_float(math.nextafter(float(upper(z)),math.inf)))]
result = dict(radius_inner=bound(rlower),radius_outer=bound(rupper),
              K=bound(interval(klow,khigh)),band_x=['96/128','124/128'],panels=a.panels)
a.out.write_text(json.dumps(result,indent=2)+'\\n')
'''


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ['single-dir','tensor','out']:
        p.add_argument('--'+name, type=Path, required=True)
    args = p.parse_args()
    a = args.single_dir.resolve(); out = args.out.resolve(); out.mkdir(parents=True,exist_ok=True)
    assert digest(args.tensor)==TENSOR and digest(a/'certificate.json')==SINGLE
    c = json.loads((a/'constants.json').read_text()); assert c['checkpoint_sha256']==PORT
    (out/'single.json').write_bytes((a/'certificate.json').read_bytes())
    (out/'constants.json').write_bytes((a/'constants.json').read_bytes())
    generated = out/'band-integrator.py'; generated.write_text(band_source())
    assert digest(generated)=='bf8aff5b9d380157def7bb78c2f64e9efcdb8eee8a8ce3405073e202e16fe395'
    data = out/'band.json'
    subprocess.run([sys.executable,generated,'--cells','16','--panels','1024',
                    '--input',out/'constants.json','--out',data],check=True)
    d = json.loads(data.read_text())
    with np.load(args.tensor,allow_pickle=False) as arr:
        j = arr['jets'][0,:,1274]
        assert arr['odd'].size==32 and arr['even'].size==24 and j.size==89
        X = sum(map(Q,j[:32])); Z = sum(map(Q,j[64:]))
        knot = Q(arr['knots'][1274]); assert knot > Q(float(arr['lift_width']))
        assert np.all(arr['odd']%2==1) and np.all(arr['even']%2==0)
    D = Q('2.99322'); e = Q('.0105')
    assert 4*(X*X+Z*Z) > (D+2*e)**2
    g_upper = Q('11.162'); assert (D/10)**2*g_upper>1
    print({key:[float(Q(n)) for n in d[key]] for key in ['radius_inner','radius_outer','K']})
    center = Q('.17604'); radius = Q('.0054'); g_lower = Q('13.1')
    assert Q(d['radius_inner'][1]) < center - radius
    assert Q(d['radius_outer'][0]) > center + radius
    assert Q(d['K'][0]) > g_lower
    metric_error = Q('0.000002')
    # V_K(t)/(pi*t^2) = 1-K*t^2/12 + K^2*t^4/360 - ...
    b = radius*radius; distortion = 1-metric_error; b_actual = b*distortion
    vol_actual_lower = distortion*(1-g_upper*b_actual/12)
    vol_reference_upper = (1+metric_error)*(1-g_lower*b/12+g_lower**2*b*b/360)
    assert vol_actual_lower>vol_reference_upper
    d.update(radius=str(radius),center=str(center),metric_tensor_tolerance=str(metric_error),
             prefix_knot=1274,material_s=str(knot),prefix_point_x=str(X),prefix_point_z=str(Z),
             prefix_C0_upper=str(e),diameter_lower=str(D),K_reference_lower=str(g_lower),
             K_reach_upper=str(g_upper),area_gap_relative_to_pi_radius_squared=str(vol_actual_lower-vol_reference_upper),
             source_sha256=digest(generated),tensor_sha256=TENSOR,single_certificate_sha256=SINGLE,
             port_sha256=PORT)
    certificate = out/'certificate.json'
    certificate.write_text(json.dumps(d,indent=2)+'\n')
    assert digest(certificate)==FINAL
    print(float(vol_actual_lower-vol_reference_upper))


if __name__=='__main__':
    main()
