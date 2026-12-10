"""Transfer two already measured support-curve residuals to unilateral contact bounds."""
from pathlib import Path
import hashlib
import json

B = Path(__file__).resolve().parents[1]
p = json.loads((B/'parameters/H150_initial_contact_energy_4f20805d.json').read_bytes())


def read(path, sha):
    raw = (B/path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != sha:
        raise ValueError(path)
    return json.loads(raw)


q = read('results/H150_yaw_only_two_tangencies_4f20805d.json',
         'e0425b927a89bcd612b3ffe37274d89c1373491fb5667afc233c48d2692e7216')
assert p['iter'] == [34, 50] and p['kp'] == 256 and p['h'] == [v['h'] for v in q['profiles']]
area = [read(*src)['area_mm2']['q151'] for src in p['sources'][1:3]]
output = []
for v in q['profiles']:
    peaks = [z['peak_mm'] for z in v['peaks']]
    s, t = v['secants_mm_per_rad_at_0625_and_125']
    row = dict(h_mm=v['h'], peak_difference_opposite_paths_mm=[2*x for x in peaks],
               relative_peak_change=[abs(x-y)/y for x,y in zip(peaks,peaks[1:])],
               relative_start_secant_change=abs(t-s)/s)
    b = v['C']
    fine, coarse = [-b/(b*b+u*u) for u in (s,t)]
    row['slip_per_mm'] = dict(exact=-1/v['D'], secant_1p25deg=coarse, secant_0p625deg=fine,
                              relative_secant=abs(coarse/fine-1), relative_to_formula=abs(fine*v['D']+1))
    for n, key in [(34,'coarse_mismatch_mm'),(50,'max_mismatch_mm')]:
        eps = v[key]
        pressure = p['kp']*eps
        force = pressure*max(area)
        row[str(n)] = dict(measured_center_error_mm=eps, pressure_MPa=pressure,
                           force_per_pad_N=force, pad_energy_sum_J=force*eps/1000,
                           moment_about_shell_axis_Nm=2*(v['C']+max(peaks))*force/1000)
    output.append(row)
print(json.dumps(dict(kp_N_per_mm3=p['kp'], area_mm2=area, profiles=output), indent=2))
