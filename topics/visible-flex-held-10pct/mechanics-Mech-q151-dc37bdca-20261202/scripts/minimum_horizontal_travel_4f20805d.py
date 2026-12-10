"""Minimum in-plane displacement of an upright natural shell, without requiring contact.
Use the original angular tables. All comparisons that exclude single contact use rationals.
"""
import csv, json
from fractions import Fraction as F
from hashlib import sha256
from math import sqrt
from pathlib import Path


def read(file, signature, **options):
    raw = (Path('results') / file).read_bytes()
    if sha256(raw).hexdigest() != signature:
        raise ValueError(file)
    return json.loads(raw, **options)


support = read('runs/48591541087/extension-1-H150-short-axis-tangency-check-the-natural-support-against-material-jets/'
               'output/actual_H150_zero_yaw_waist_support.json',
               'bf6d2f2ade95ecf196d5b566c667beafaab2e61a1a885d2f34038d32b69273f1', parse_float=F)
tangencies = read('H150_yaw_only_two_tangencies_4f20805d.json',
                  'e0425b927a89bcd612b3ffe37274d89c1373491fb5667afc233c48d2692e7216')
scale = F(150)/support['height']
raw = Path('results/H150_yaw_only_two_tangencies_4f20805d.csv').read_bytes()
if sha256(raw).hexdigest() != '641e5e5a176cb87203a8dbed29992050a57d20f30efece9181b93a8cdcb58c71':
    raise ValueError('different travel measurements')
table = list(csv.DictReader(raw.decode().splitlines()))
harmonics = list(zip(support['n'],support['c'],strict=True))
if [n for n,c in harmonics] != list(range(2,41,2)):
    raise ValueError('expected even modes 2 to 40')
d = scale*sum(n*abs(c) for n,c in harmonics)
summary = []
for profile in tangencies['profiles']:
    q = 10 + F(str(profile['h']))/2
    b = q + scale*(1+sum((-1)**(n//2)*c for n,c in harmonics))
    a = q + scale*(1+sum(abs(c) for n,c in harmonics))
    # rho_dual^2 <= a^2-b^2. If only one constraint is active, rho <= a - sqrt(b^2-d^2).
    if not (0 < a*a-b*b < b*b and 0 < (a-2*b/3)**2 < b*b-d*d):
        raise ValueError('single contact not excluded')
    if abs(profile['C']-float(b))>1e-9 or profile['minTest']<=0 or profile['radiusTest']<=0:
        raise ValueError('different waist profile')
    points = {float(r['theta_deg']):float(r['offset_mm']) for r in table if float(r['h_mm'])==profile['h']}
    peak = profile['peaks']
    if [r['degrees'] for r in peak] != [2.5,1.25,.625]:
        raise ValueError('different angular levels')
    values = [r['peak_mm'] for r in peak]
    summary.append(dict(h_mm=profile['h'], b=float(b), a_bound=float(a),
                        feasible_radius_bound=sqrt(a*a-b*b),
                        single_contact_bound=float(a)-sqrt(b*b-d*d), two_b_over_three=float(2*b/3),
                        least_displacement_mm=[points[t] for t in (5,30,45,90)],
                        sampled_maxima_mm=values,
                        adjacent_peak_pct=[100*abs(x/y-1) for x,y in zip(values,values[1:])]))
print(json.dumps(dict(length_unit='mm', angle_unit='deg', support_derivative_bound=float(d),
    theta=[5,30,45,90], angular_steps=[2.5,1.25,.625], upright_equatorial=summary),
    allow_nan=False,separators=(',',':')))
